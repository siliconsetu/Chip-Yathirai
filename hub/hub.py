#!/usr/bin/env python3
"""Chip Yathirai activity hub: an offline quiz/game server for one hall.

Run on a mentor laptop that is the hotspot (or on the hall's local wifi):
    python3 hub.py --port 8080 --pin 4321      (content: ./content, else ../mentor/hub/content)
Students open http://<laptop-ip>:8080 on a phone or laptop.
The facilitator opens http://<laptop-ip>:8080/host and enters the PIN.

Only the Python standard library is used. Answer keys never leave the server.
"""
import argparse, csv, io, json, os, random, secrets, socket, threading, time
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

SECRET_KEYS = {"answer", "token", "errors", "key", "notes_for_host", "rule"}
TYPES = {"quiz", "spot", "hunt", "roleplay", "quizoff", "clocktree", "order"}
LOCK = threading.Lock()
HERE = os.path.dirname(os.path.abspath(__file__))


def strip(obj):
    if isinstance(obj, dict):
        return {k: strip(v) for k, v in obj.items() if k not in SECRET_KEYS}
    if isinstance(obj, list):
        return [strip(v) for v in obj]
    return obj


class Hub:
    def __init__(self, content_dir, results_dir, pin):
        self.pin, self.results_dir, self.content_dir = pin, results_dir, content_dir
        os.makedirs(results_dir, exist_ok=True)
        self.acts, self.state, self.subs, self.adjust = {}, {}, {}, {}
        self.override = {}            # aid -> {team: score}, set by the volunteer
        self._load_scoring()
        self.questions = Questions(results_dir)
        for name in sorted(os.listdir(content_dir)):
            if not name.endswith(".json"):
                continue
            with open(os.path.join(content_dir, name), encoding="utf-8") as f:
                a = json.load(f)
            problems = validate(a)
            if problems:
                raise SystemExit(f"{name}: " + "; ".join(problems))
            aid = a["id"]
            self.acts[aid] = a
            self.state[aid] = {"status": "closed", "reveal": False, "q": 0, "opened_at": None}
            self.subs[aid] = self._load(aid)
            if a["type"] == "order":
                rnd = random.Random(aid)
                for r in a["rounds"]:
                    items = r["cards"] if r.get("kind") == "order" else r["right"]
                    perm = list(range(len(items))); rnd.shuffle(perm)
                    r["_perm"] = perm  # shown position -> original index

    # ---- persistence -------------------------------------------------
    def _path(self, aid):
        return os.path.join(self.results_dir, f"{aid}.json")

    def _load(self, aid):
        try:
            with open(self._path(aid), encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError):
            return []

    def _save(self, aid):
        tmp = self._path(aid) + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.subs[aid], f, indent=1)
        os.replace(tmp, self._path(aid))

    def _scoring_path(self):
        return os.path.join(self.results_dir, "_scoring.json")

    def _load_scoring(self):
        try:
            with open(self._scoring_path(), encoding="utf-8") as f:
                d = json.load(f)
            self.adjust, self.override = d.get("adjust", {}), d.get("override", {})
        except (OSError, ValueError):
            pass

    def _save_scoring(self):
        tmp = self._scoring_path() + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"adjust": self.adjust, "override": self.override}, f, indent=1)
        os.replace(tmp, self._scoring_path())

    # ---- overall scoring ---------------------------------------------
    def team_points(self, aid):
        """Points per team for one activity, after volunteer overrides."""
        a = self.acts[aid]
        pts = {}
        if a["type"] == "clocktree":
            ladder = a.get("rank_points", [10, 8, 6, 5, 4, 3, 2, 1])
            rows = sorted(self.subs[aid], key=lambda s: (s["skew"], s["buffers"], s["t"]))
            for i, r in enumerate(rows):
                pts[r["team"] or r["name"]] = ladder[i] if i < len(ladder) else 0
        elif a["type"] == "quiz":
            # individual quiz: a team earns the average of its members' scores
            by = {}
            for s in self.subs[aid]:
                if s["team"]:
                    by.setdefault(s["team"], []).append(s["score"])
            pts = {t: round(sum(v) / len(v), 1) for t, v in by.items()}
        else:
            for s in self.subs[aid]:
                k = s["team"] or s["name"]
                pts[k] = pts.get(k, 0) + s["score"]
        for s in self.adjust.get(aid, []):
            pts[s["team"]] = pts.get(s["team"], 0) + s["score"]
        pts.update(self.override.get(aid, {}))
        return pts

    def counts(self, aid):
        """An activity feeds the public standings once its scores are public."""
        a, st = self.acts[aid], self.state[aid]
        if not a.get("counts_in_total", True):
            return False
        return a["type"] in ("quizoff", "hunt") or st["reveal"] or st["status"] == "closed"

    def standings(self, host=False):
        aids = [aid for aid in self.acts if host or self.counts(aid)]
        table = {}
        for aid in aids:
            for team, p in self.team_points(aid).items():
                row = table.setdefault(team, {"team": team, "total": 0, "by": {}})
                row["by"][aid] = p
                row["total"] = round(row["total"] + p, 1)
        if host:
            for r in table.values():
                r["ov"] = {aid: True for aid in aids if r["team"] in self.override.get(aid, {})}
        rows = sorted(table.values(), key=lambda r: (-r["total"], r["team"].lower()))
        rank, prev = 0, None
        for i, r in enumerate(rows):
            if r["total"] != prev:
                rank, prev = i + 1, r["total"]
            r["rank"] = rank
        out = {"activities": [{"id": aid, "title": self.acts[aid]["title"]} for aid in aids], "teams": len(rows)}
        out["rows"] = rows if host else [{"rank": r["rank"], "team": r["team"], "total": r["total"]} for r in rows]
        return out

    def my_team(self, team):
        st = self.standings()
        for r in st["rows"]:
            if r["team"].lower() == team.strip().lower():
                return {"team": r["team"], "total": r["total"], "rank": r["rank"], "of": st["teams"]}
        return {"team": team, "total": 0, "rank": None, "of": st["teams"]}

    def score_action(self, body):
        act = body.get("action")
        with LOCK:
            if act == "set":
                aid, team = body.get("activity"), (body.get("team") or "").strip()[:40]
                if aid not in self.acts or not team:
                    return 400, {"error": "need activity and team"}
                try:
                    self.override.setdefault(aid, {})[team] = round(float(body.get("score")), 1)
                except (TypeError, ValueError):
                    return 400, {"error": "score must be a number"}
            elif act == "clear":
                self.override.get(body.get("activity"), {}).pop((body.get("team") or "").strip(), None)
            elif act == "rename":
                src, dst = (body.get("from") or "").strip(), (body.get("to") or "").strip()[:40]
                if not src or not dst:
                    return 400, {"error": "need from and to"}
                for aid in self.acts:
                    for x in self.subs[aid]:
                        if x["team"] == src:
                            x["team"] = dst
                            if "k" in x:
                                x["k"] = x["k"].replace(src, dst, 1)
                    for x in self.adjust.get(aid, []):
                        if x["team"] == src:
                            x["team"] = dst
                    ov = self.override.get(aid, {})
                    if src in ov:
                        ov[dst] = ov.pop(src)
                    self._save(aid)
            else:
                return 400, {"error": "unknown action"}
            self._save_scoring()
        return 200, {"ok": True}

    def standings_csv(self):
        st = self.standings(host=True)
        buf = io.StringIO(); w = csv.writer(buf)
        w.writerow(["rank", "team", "total"] + [a["id"] for a in st["activities"]])
        for r in st["rows"]:
            w.writerow([r["rank"], r["team"], r["total"]] + [r["by"].get(a["id"], "") for a in st["activities"]])
        return buf.getvalue()

    # ---- public views ------------------------------------------------
    def listing(self):
        return [{"id": a["id"], "title": a["title"], "type": a["type"], "stream": a.get("stream", ""),
                 "hall": a.get("hall", ""), "status": self.state[a["id"]]["status"]} for a in self.acts.values()]

    def public(self, aid):
        a, st = self.acts[aid], self.state[aid]
        view = strip(a)
        view["status"], view["reveal"] = st["status"], st["reveal"]
        if a["type"] == "order":
            for rv, r in zip(view["rounds"], a["rounds"]):
                k = "cards" if r.get("kind") == "order" else "right"
                rv[k] = [r[k][i] for i in r["_perm"]]
                rv.pop("_perm", None)
        if a["type"] == "quizoff":
            # players only see the current question
            flat = quizoff_flat(a)
            view.pop("rounds", None)
            view["total"] = len(flat)
            view["q"] = st["q"]
            if st["status"] == "open" and st["q"] < len(flat):
                r, qq = flat[st["q"]]
                view["current"] = {"round": r["name"], "multiplier": r.get("multiplier", 1), **strip(qq)}
        return view

    # ---- scoring -----------------------------------------------------
    def submit(self, aid, body):
        a, st = self.acts[aid], self.state[aid]
        if st["status"] != "open":
            return 409, {"error": "This activity is not open."}
        who = (body.get("name") or "").strip()[:40]
        team = (body.get("team") or "").strip()[:40]
        if not who and not team:
            return 400, {"error": "Enter your name or team."}
        t = a["type"]
        now = time.time()
        with LOCK:
            subs = self.subs[aid]
            if t == "quiz":
                if any(s["name"] == who and s["team"] == team for s in subs):
                    return 409, {"error": "You have already submitted."}
                score, total = 0, 0
                ans = body.get("answers", {})
                for q in a["questions"]:
                    m = q.get("marks", 1); total += m
                    if norm(ans.get(q["id"])) == norm(q["answer"]):
                        score += m
                subs.append({"name": who, "team": team, "score": score, "total": total, "t": now})
                out = {"ok": True, "message": "Submitted."}
                if a.get("show_score_to_player", True):
                    out["score"], out["total"] = score, total
            elif t == "spot":
                item = next((i for i in a["items"] if i["id"] == body.get("item")), None)
                if not item:
                    return 400, {"error": "Unknown item."}
                key = item_key(team or who, item["id"])
                if any(s.get("k") == key for s in subs):
                    return 409, {"error": "Already submitted for this item."}
                hit, wrong, sc = spot_score(a, item, body.get("picks", []))
                if "question" in item and norm(body.get("choice")) == norm(item["question"]["answer"]):
                    sc += item["question"].get("points", 1)
                first = all(s["score"] < max_spot(a, item) for s in subs if s.get("item") == item["id"])
                if sc >= max_spot(a, item) and first:
                    sc += a.get("first_bonus", 0)
                subs.append({"name": who, "team": team, "item": item["id"], "k": key, "score": sc, "t": now,
                             "fix": (body.get("fix") or "")[:500]})
                out = {"ok": True, "found": hit, "of": len(item["errors"]), "score": sc}
            elif t == "hunt":
                key = team or who
                solved = [s for s in subs if s["k"] == key]
                n = len(solved)
                if n >= len(a["stages"]):
                    return 200, {"ok": True, "done": True, "message": "All stages solved."}
                if norm(body.get("token")) != norm(a["stages"][n]["token"]):
                    return 200, {"ok": False, "message": "Not the right token. Keep going."}
                subs.append({"name": who, "team": team, "k": key, "stage": n + 1, "score": 1, "t": now})
                n += 1
                out = {"ok": True, "solved": n, "done": n >= len(a["stages"])}
                if n < len(a["stages"]):
                    out["next_clue"] = a["stages"][n]["clue"]
            elif t == "roleplay":
                if body.get("pin") != self.pin:
                    return 403, {"error": "Only the panel can score."}
                scores = body.get("scores", {})
                total = 0
                for c in a["rubric"]:
                    v = int(scores.get(c["id"], 0)); total += max(0, min(v, c["max"]))
                subs[:] = [s for s in subs if s["team"] != team]
                subs.append({"name": who, "team": team, "score": total, "detail": scores,
                             "decision": body.get("decision", ""), "t": now})
                out = {"ok": True, "score": total}
            elif t == "quizoff":
                flat = quizoff_flat(a)
                qi = st["q"]
                if qi >= len(flat):
                    return 409, {"error": "No question is live."}
                r, q = flat[qi]
                key = item_key(team or who, qi)
                if any(s["k"] == key for s in subs):
                    return 409, {"error": "Your team has already answered."}
                correct = norm(body.get("choice")) == norm(q["answer"])
                pts = q.get("points", a.get("points", 2)) * r.get("multiplier", 1) if correct else 0
                if correct and r.get("fastest_bonus") and not any(
                        s["q"] == qi and s["correct"] for s in subs):
                    pts += r["fastest_bonus"]
                subs.append({"name": who, "team": team, "k": key, "q": qi, "correct": correct,
                             "score": pts, "t": now})
                out = {"ok": True, "message": "Answer locked in."}
            elif t == "clocktree":
                key = team or who
                adds = body.get("buffers", {})
                lat, nbuf = [], 0
                for sk in a["sinks"]:
                    d = sk["base_ps"]
                    for b in a["buffers"]:
                        c = max(0, min(int(adds.get(sk["id"], {}).get(b["id"], 0)), a.get("max_per_sink", 10)))
                        d += c * b["delay_ps"]; nbuf += c
                    lat.append(d)
                skew = max(lat) - min(lat)
                subs[:] = [x for x in subs if x["k"] != key]
                subs.append({"name": who, "team": team, "k": key, "skew": skew, "buffers": nbuf,
                             "score": 0, "t": now})
                out = {"ok": True, "skew_ps": skew, "buffers": nbuf, "latencies_ps": lat}
            elif t == "order":
                r = next((x for x in a["rounds"] if x["id"] == body.get("round")), None)
                if not r:
                    return 400, {"error": "Unknown round."}
                key = item_key(team or who, r["id"])
                if any(x["k"] == key for x in subs):
                    return 409, {"error": "Your team has already submitted this round."}
                try:
                    shown = [int(v) for v in body.get("order", [])]
                    orig = [r["_perm"][v] if v >= 0 else -1 for v in shown]
                except (ValueError, IndexError, TypeError):
                    return 400, {"error": "Bad answer."}
                if r.get("kind") == "order":
                    good = sum(1 for i, v in enumerate(orig[:len(r["answer"])]) if v == r["answer"][i])
                    pts = good * r.get("points_per_position", 1)
                else:
                    good = sum(1 for i, v in enumerate(orig[:len(r["answer"])]) if v == r["answer"][i])
                    pts = good * r.get("points_per_match", 1)
                perfect = good == len(r["answer"])
                if perfect and a.get("fastest_bonus") and not any(
                        x.get("round") == r["id"] and x.get("perfect") for x in subs):
                    pts += a["fastest_bonus"]
                subs.append({"name": who, "team": team, "k": key, "round": r["id"], "perfect": perfect,
                             "score": pts, "t": now})
                out = {"ok": True, "correct": good, "of": len(r["answer"]), "score": pts}
            self._save(aid)
        return 200, out

    def board(self, aid, host=False):
        st = self.state[aid]
        if not (host or st["reveal"] or self.acts[aid]["type"] in ("quizoff", "hunt")):
            return {"hidden": True}
        if self.acts[aid]["type"] == "clocktree" and not host and not st["reveal"]:
            return {"hidden": True}
        if self.acts[aid]["type"] == "clocktree":
            rows = sorted(self.subs[aid], key=lambda s: (s["skew"], s["buffers"], s["t"]))
            return {"rows": [{"who": r["team"] or r["name"], "score": f'{r["skew"]} ps skew, {r["buffers"]} buffers'}
                             for r in rows]}
        if self.acts[aid]["type"] != "quiz":
            pts = self.team_points(aid)
            rows = sorted(pts.items(), key=lambda kv: (-kv[1], kv[0].lower()))
            return {"rows": [{"who": k, "score": v} for k, v in rows]}
        tot = {}
        for s in self.subs[aid] + self.adjust.get(aid, []):
            k = (s["name"] or s["team"]) if self.acts[aid]["type"] == "quiz" else (s["team"] or s["name"])
            e = tot.setdefault(k, {"who": k, "score": 0, "last": 0})
            e["score"] += s["score"]; e["last"] = max(e["last"], s["t"])
        rows = sorted(tot.values(), key=lambda e: (-e["score"], e["last"]))
        return {"rows": [{"who": r["who"], "score": r["score"]} for r in rows]}

    def csv(self, aid):
        buf = io.StringIO(); w = csv.writer(buf)
        w.writerow(["name", "team", "score", "time"])
        for s in self.subs[aid]:
            w.writerow([s["name"], s["team"], s["score"], time.strftime("%H:%M:%S", time.localtime(s["t"]))])
        return buf.getvalue()

    def host_action(self, aid, body):
        st = self.state[aid]
        act = body.get("action")
        with LOCK:
            if act == "open":
                st["status"], st["opened_at"] = "open", time.time()
            elif act == "close":
                st["status"] = "closed"
            elif act == "reveal":
                st["reveal"] = not st["reveal"]
            elif act == "next":
                st["q"] = min(st["q"] + 1, len(quizoff_flat(self.acts[aid])))
            elif act == "prev":
                st["q"] = max(st["q"] - 1, 0)
            elif act == "adjust":
                who = (body.get("team") or "").strip()[:40]
                pts = int(body.get("points", 0))
                if who:
                    self.adjust.setdefault(aid, []).append({"name": "", "team": who, "score": pts, "t": time.time()})
                    self._save_scoring()
            elif act == "reset":
                self.adjust[aid] = []; self.override.pop(aid, None); self._save_scoring()
                self.subs[aid] = []; st.update(q=0, reveal=False); self._save(aid)
            else:
                return 400, {"error": "unknown action"}
        return 200, {"ok": True, "state": st}


class Questions:
    """Expectations and questions board. Always on, separate from scored activities.

    Students post from their own URL; the facilitator moderates on /qhost; /qboard
    shows the visible rows live. Saved to results/_questions.json after every change.
    """
    KINDS = ("question", "expectation")

    def __init__(self, results_dir):
        self.path = os.path.join(results_dir, "_questions.json")
        self.items, self.session, self.open = [], "Intro: expectations and questions", True
        self.last_post = {}            # client ip -> time, to stop accidental double posts
        try:
            with open(self.path, encoding="utf-8") as f:
                d = json.load(f)
            self.items = d.get("items", [])
            self.session = d.get("session", self.session)
            self.open = d.get("open", True)
        except (OSError, ValueError):
            pass

    def _save(self):
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump({"items": self.items, "session": self.session, "open": self.open}, f, indent=1)
        os.replace(tmp, self.path)

    def post(self, body, ip, host=False):
        """ip is the client address plus the browser's own device id, so students behind one NAT
        address do not block each other."""
        text = " ".join((body.get("text") or "").split())[:500]
        if not text:
            return 400, {"error": "Type your question first."}
        kind = body.get("kind") if body.get("kind") in self.KINDS else "question"
        if not host:
            if not self.open:
                return 409, {"error": "Questions are paused right now. Ask the facilitator."}
            now = time.time()
            if now - self.last_post.get(ip, 0) < 5:
                return 429, {"error": "Please wait a few seconds before sending another."}
            self.last_post[ip] = now
        with LOCK:
            if any(x["text"].lower() == text.lower() and time.time() - x["t"] < 60 for x in self.items):
                return 409, {"error": "That was just posted already."}
            item = {"n": len(self.items) + 1, "kind": kind, "text": text,
                    "name": (body.get("name") or "").strip()[:40], "team": (body.get("team") or "").strip()[:40],
                    "anon": bool(body.get("anon")), "oral": bool(host and body.get("oral")),
                    "session": (body.get("session") or self.session)[:60], "t": time.time(),
                    "status": "new", "hidden": False, "star": False, "key": secrets.token_hex(6)}
            self.items.append(item)
            self._save()
        return 200, {"ok": True, "n": item["n"], "key": item["key"], "message": "Sent. It will appear on the board."}

    def view(self, host=False, since=0):
        rows = []
        for x in self.items:
            if x["n"] <= since or (x["hidden"] and not host):
                continue
            r = {k: x[k] for k in ("n", "kind", "text", "session", "t", "status", "star", "oral")}
            r["who"] = "" if x["anon"] and not host else (x["name"] or x["team"])
            if host:
                r.update(name=x["name"], team=x["team"], anon=x["anon"], hidden=x["hidden"])
            rows.append(r)
        return {"session": self.session, "open": self.open, "count": len(self.items), "rows": rows}

    def mine(self, keys):
        """A student's own posts, looked up by the private keys their browser kept."""
        keys = set(keys[:50])
        return [{"n": x["n"], "kind": x["kind"], "text": x["text"], "status": x["status"]}
                for x in self.items if x.get("key") in keys]

    def action(self, body):
        act = body.get("action")
        with LOCK:
            if act == "session":
                self.session = (body.get("session") or "").strip()[:60] or self.session
            elif act == "intake":
                self.open = bool(body.get("open"))
            elif act in ("answered", "new", "hide", "show", "star", "unstar", "edit"):
                x = next((i for i in self.items if i["n"] == body.get("n")), None)
                if not x:
                    return 404, {"error": "no such question"}
                if act in ("answered", "new"):
                    x["status"] = act
                elif act in ("hide", "show"):
                    x["hidden"] = act == "hide"
                elif act in ("star", "unstar"):
                    x["star"] = act == "star"
                else:
                    t = " ".join((body.get("text") or "").split())[:500]
                    if t:
                        x["text"] = t
            elif act == "clear":
                self.items = []
            else:
                return 400, {"error": "unknown action"}
            self._save()
        return 200, {"ok": True}

    def csv(self):
        buf = io.StringIO(); w = csv.writer(buf)
        w.writerow(["n", "time", "session", "kind", "name", "team", "anonymous", "asked_orally", "status",
                    "hidden", "starred", "text"])
        for x in self.items:
            w.writerow([x["n"], time.strftime("%Y-%m-%d %H:%M", time.localtime(x["t"])), x["session"], x["kind"],
                        safe(x["name"]), safe(x["team"]), x["anon"], x["oral"], x["status"], x["hidden"], x["star"],
                        safe(x["text"])])
        return buf.getvalue()


def safe(v):
    """Stop spreadsheet apps from running typed text as a formula."""
    return "'" + v if v[:1] in ("=", "+", "-", "@") else v


def spot_score(a, item, picks):
    """picks: [{"cell":[r,c]} or {"x":..,"y":..} (percent of image), optional "rule"}]."""
    ppl, ppr = a.get("points_per_error", 1), a.get("points_per_rule", 0)
    used, hit, wrong, sc = set(), 0, 0, 0
    for pk in picks[:50]:
        match = None
        for i, e in enumerate(item["errors"]):
            if i in used:
                continue
            if "cell" in e and "cell" in pk and list(pk["cell"]) == list(e["cell"]):
                match = i
            elif "rect" in e and "x" in pk:
                x, y, w, h = e["rect"]
                if x <= float(pk["x"]) <= x + w and y <= float(pk["y"]) <= y + h:
                    match = i
            if match is not None:
                break
        if match is None:
            wrong += 1; sc -= a.get("penalty_per_wrong", 0); continue
        used.add(match); hit += 1; sc += ppl
        e = item["errors"][match]
        if ppr and "rule" in e and norm(pk.get("rule")) in [norm(r) for r in
                                                           (e["rule"] if isinstance(e["rule"], list) else [e["rule"]])]:
            sc += ppr
    return hit, wrong, sc


def norm(v):
    if isinstance(v, list):
        return sorted(norm(x) for x in v)
    return str(v).strip().lower() if v is not None else None


def item_key(who, item):
    return f"{who}::{item}"


def max_spot(a, item):
    m = len(item["errors"]) * a.get("points_per_error", 1)
    m += sum(a.get("points_per_rule", 0) for e in item["errors"] if "rule" in e)
    return m + (item["question"].get("points", 1) if "question" in item else 0)


def quizoff_flat(a):
    return [(r, q) for r in a["rounds"] for q in r["questions"]]


def validate(a):
    p = []
    for k in ("id", "title", "type"):
        if k not in a:
            p.append(f"missing '{k}'")
    t = a.get("type")
    if t and t not in TYPES:
        p.append(f"type must be one of {sorted(TYPES)}")
    need = {"quiz": "questions", "spot": "items", "hunt": "stages", "roleplay": "rubric", "quizoff": "rounds",
            "clocktree": "sinks", "order": "rounds"}
    if t in need and not a.get(need[t]):
        p.append(f"type '{t}' needs a non-empty '{need[t]}' list")
    if t == "quiz":
        for q in a.get("questions", []):
            if "answer" not in q or "id" not in q:
                p.append(f"question {q.get('id','?')} needs 'id' and 'answer'")
    if t == "hunt":
        for s in a.get("stages", []):
            if "token" not in s or "clue" not in s:
                p.append("each stage needs 'clue' and 'token'")
    return p


class Handler(BaseHTTPRequestHandler):
    hub = None
    behind_proxy = False          # trust X-Real-IP from nginx on the same machine
    public_url = ""               # e.g. https://mepco.intranet.siliconsetu.in/
    def log_message(self, *a):
        pass

    def client_ip(self):
        ip = self.client_address[0]
        if self.behind_proxy and ip in ("127.0.0.1", "::1"):
            ip = (self.headers.get("X-Real-IP") or ip).strip()
        return ip

    def pin_ok(self, pin):
        """Check a PIN. A wrong PIN costs the caller one second, which makes guessing a long PIN hopeless
        without locking anyone out (a whole college can share one public address behind NAT)."""
        if not pin:
            return False
        if secrets.compare_digest(str(pin).encode(), self.hub.pin.encode()):
            return True
        time.sleep(1)
        return False

    def send(self, code, data, ctype="application/json"):
        body = data if isinstance(data, bytes) else (
            data.encode() if isinstance(data, str) else json.dumps(data).encode())
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)

    def static(self, name):
        with open(os.path.join(HERE, "static", name), "rb") as f:
            self.send(200, f.read(), "text/html")

    def do_GET(self):
        u = urlparse(self.path); parts = [x for x in u.path.split("/") if x]; h = self.hub
        q = parse_qs(u.query); is_host = self.pin_ok(q.get("pin", [""])[0])
        if not parts:
            return self.static("index.html")
        if parts == ["host"]:
            return self.static("host.html")
        if parts == ["board"]:
            return self.static("board.html")
        if parts == ["scores"]:
            return self.static("scores.html")
        if parts == ["ask"]:
            return self.static("index.html")
        if parts == ["qboard"]:
            return self.static("qboard.html")
        if parts == ["qhost"]:
            return self.static("qhost.html")
        if parts == ["qrcode.js"]:
            with open(os.path.join(HERE, "static", "qrcode.js"), "rb") as f:
                return self.send(200, f.read(), "application/javascript")
        if parts[0] == "media" and len(parts) == 2 and "/" not in parts[1] and not parts[1].startswith("."):
            p = os.path.join(h.content_dir, "media", parts[1])
            if os.path.isfile(p):
                ext = parts[1].rsplit(".", 1)[-1].lower()
                ct = {"svg": "image/svg+xml", "png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg"}.get(ext)
                if ct:
                    with open(p, "rb") as f:
                        return self.send(200, f.read(), ct)
        if parts[0] == "api":
            if parts[1:] == ["info"]:
                if self.public_url:
                    return self.send(200, {"urls": [self.public_url]})
                return self.send(200, {"urls": [f"http://{ip}:{self.server.server_port}/" for ip in local_ips()]})
            if parts[1:] == ["standings"]:
                return self.send(200, h.standings(host=is_host))
            if parts[1:] == ["standings.csv"] and is_host:
                return self.send(200, h.standings_csv(), "text/csv")
            if parts[1:] == ["myteam"]:
                return self.send(200, h.my_team(q.get("team", [""])[0]))
            if parts[1:] == ["questions"]:
                try:
                    since = int(q.get("since", ["0"])[0])
                except ValueError:
                    since = 0
                return self.send(200, h.questions.view(host=is_host, since=since))
            if parts[1:] == ["questions", "mine"]:
                return self.send(200, h.questions.mine(q.get("keys", [""])[0].split(",")))
            if parts[1:] == ["questions.csv"] and is_host:
                return self.send(200, h.questions.csv(), "text/csv")
            if parts[1:] == ["activities"]:
                return self.send(200, h.listing())
            if len(parts) == 3 and parts[2] in h.acts:
                aid = parts[2]
                if parts[1] == "activity":
                    return self.send(200, h.public(aid))
                if parts[1] == "board":
                    return self.send(200, h.board(aid, host=is_host))
                if parts[1] == "csv" and is_host:
                    return self.send(200, h.csv(aid), "text/csv")
                if parts[1] == "state" and is_host:
                    return self.send(200, {**h.state[aid], "submissions": len(h.subs[aid])})
        self.send(404, {"error": "not found"})

    def do_POST(self):
        parts = [x for x in urlparse(self.path).path.split("/") if x]; h = self.hub
        try:
            n = min(int(self.headers.get("Content-Length", 0)), 100_000)
            body = json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            return self.send(400, {"error": "bad json"})
        if len(parts) == 3 and parts[0] == "api" and parts[2] in h.acts:
            if parts[1] == "submit":
                return self.send(*h.submit(parts[2], body))
            if parts[1] == "host":
                if not self.pin_ok(body.get("pin")):
                    return self.send(403, {"error": "wrong PIN"})
                return self.send(*h.host_action(parts[2], body))
        if parts == ["api", "scores"]:
            if not self.pin_ok(body.get("pin")):
                return self.send(403, {"error": "wrong PIN"})
            return self.send(*h.score_action(body))
        if parts == ["api", "ask"]:
            host = self.pin_ok(body.get("pin"))
            dev = str(body.get("dev") or "")[:40]
            return self.send(*h.questions.post(body, f"{self.client_ip()}|{dev}", host=host))
        if parts == ["api", "questions"]:
            if not self.pin_ok(body.get("pin")):
                return self.send(403, {"error": "wrong PIN"})
            return self.send(*h.questions.action(body))
        if parts == ["api", "login"]:
            ok = self.pin_ok(body.get("pin"))
            return self.send(200 if ok else 403, {"ok": ok})
        self.send(404, {"error": "not found"})


def local_ips():
    ips = set()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("10.255.255.255", 1))
        ips.add(s.getsockname()[0]); s.close()
    except OSError:
        pass
    try:
        ips.update(i[4][0] for i in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET))
    except OSError:
        pass
    return sorted(ip for ip in ips if not ip.startswith("127.")) or ["127.0.0.1"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    # Answer keys live in the repo's mentor/hub/content/; a hub package may still ship content/ next to hub.py.
    default_content = os.path.join(HERE, "content")
    if not os.path.isdir(default_content):
        default_content = os.path.join(HERE, "..", "mentor", "hub", "content")
    ap.add_argument("--content", default=default_content, help="folder of activity JSON files")
    ap.add_argument("--only", default="", help="comma list of streams or hall names to load, e.g. FE")
    ap.add_argument("--results", default=os.path.join(HERE, "results"))
    ap.add_argument("--port", type=int, default=8080)
    ap.add_argument("--bind", default="0.0.0.0", help="address to listen on; use 127.0.0.1 behind nginx")
    ap.add_argument("--public-url", default="", help="address students use, e.g. https://mepco.intranet.siliconsetu.in/")
    ap.add_argument("--behind-proxy", action="store_true", help="trust X-Real-IP from a local reverse proxy")
    ap.add_argument("--pin", default=os.environ.get("HUB_PIN", "4321"), help="facilitator PIN (or set HUB_PIN)")
    ap.add_argument("--check", action="store_true", help="validate content and exit")
    a = ap.parse_args()
    if not os.path.isdir(a.content):
        raise SystemExit(f"Activity folder not found: {a.content}. The activity files are in the mentor copy (mentor/hub/content/); pass --content <folder>.")
    hub = Hub(a.content, a.results, a.pin)
    if a.only:
        keep = {x.strip().lower() for x in a.only.split(",")}
        for aid in [k for k, v in hub.acts.items()
                    if v.get("stream", "").lower() not in keep and v.get("hall", "").lower() not in keep]:
            hub.acts.pop(aid)
    if a.check:
        print(f"OK: {len(hub.acts)} activities:", ", ".join(hub.acts)); return
    Handler.hub, Handler.behind_proxy = hub, a.behind_proxy
    Handler.public_url = (a.public_url.rstrip("/") + "/") if a.public_url else ""
    srv = ThreadingHTTPServer((a.bind, a.port), Handler)
    srv.daemon_threads = True
    print(f"Activity hub: {len(hub.acts)} activities loaded, listening on {a.bind}:{a.port}", flush=True)
    if Handler.public_url:
        u = Handler.public_url
        print(f"  Students: {u}   Facilitator: {u}host   Board: {u}board   Questions: {u}qboard, {u}qhost, {u}ask",
              flush=True)
    for ip in ([] if Handler.public_url else local_ips()):
        print(f"  Students:     http://{ip}:{a.port}/")
        print(f"  Facilitator:  http://{ip}:{a.port}/host   (PIN {a.pin})")
        print(f"  Big screen:   http://{ip}:{a.port}/board")
        print(f"  Questions:    http://{ip}:{a.port}/qboard  (board)   /qhost  (facilitator)   /ask  (students)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped. Results are in", a.results)


if __name__ == "__main__":
    main()
