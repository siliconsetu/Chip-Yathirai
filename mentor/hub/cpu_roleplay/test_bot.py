#!/usr/bin/env python3
"""Plays all 7 roles of one team correctly through the HTTP API (a full rehearsal).
    python3 cpu_roleplay.py --port 8090 &      then      python3 test_bot.py [--port 8090] [--team t1] [--iters 3]
Ends by checking the output against the reference run. Also a worked script of the micro-steps for mentors."""
import argparse, json, urllib.request

ap = argparse.ArgumentParser(); ap.add_argument("--port", type=int, default=8090)
ap.add_argument("--team", default="t1"); ap.add_argument("--pin", default="4321"); ap.add_argument("--iters", type=int, default=3)
ap.add_argument("--auto-bus", action="store_true")
A = ap.parse_args(); B = f"http://127.0.0.1:{A.port}"

def call(path, body=None):
    req = urllib.request.Request(B + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req).read())

h = call("/api/host", {"pin": A.pin, "action": "auto_bus", "on": A.auto_bus})
h = call("/api/host", {"pin": A.pin, "action": "reset", "iters": A.iters})
expected = h["expected_output"]
for r in ["cu", "alu", "pc", "mem", "abus", "dbus", "cbus"]:
    call("/api/host", {"pin": A.pin, "action": "free_role", "team": A.team, "role": r})
tok = {r: call("/api/join", {"team": A.team, "role": r, "name": "bot-" + r})["token"]
       for r in ["cu", "alu", "pc", "mem", "abus", "dbus", "cbus"]}
me = lambda r: call("/api/me?token=" + tok[r])
handoffs = 0

def answer(role, v, it):
    k, d = it["kind"], it["data"]
    if role == "pc":
        return {"send_pc": v["regs"]["PC"], "send_ar": v["regs"]["AR"], "pc_inc": (v["regs"]["PC"] + 1) & 255}.get(k, d.get("a"))
    if role == "alu":
        g = v["regs"]
        return {"set_reg": d.get("value"), "put_on_bus": g.get(d.get("reg")), "add": (g["A"] + g["B"]) & 255,
                "dec": (g["D"] - 1) & 255, "zero": "D is zero" if g["D"] == 0 else "D is not zero"}[k]
    if role == "mem":
        return v["mem"][d["addr"]] if k == "read" else d["value"]
    return d["value"]

def pump():
    global handoffs
    for _ in range(50):
        moved = False
        for r in ["pc", "abus", "cbus", "alu", "dbus", "mem", "abus", "cbus", "dbus"]:
            v = me(r)
            for it in v["inbox"]:
                e = call("/api/respond", {"token": tok[r], "item": it["id"], "value": answer(r, v, it)})["error"]
                assert not e, (r, it, e); moved = True; handoffs += 1
                break
        if not moved:
            return

def cu(action, **kw):
    e = call("/api/act", dict(token=tok["cu"], action=action, **kw))["error"]
    assert not e, (action, kw, e); pump()

def data():
    return me("cu")["last_data"]

for _ in range(2000):
    cu("fetch"); b = data(); cu("store_cr", value=b); cu("decode", cmd=b); cu("pc_inc")
    if b == 9:
        cu("halt"); break
    if b in (0, 1, 2, 3, 4, 7, 8):
        cu("fetch"); a = data(); cu("store_op", value=a); cu("pc_inc")
    if b in (0, 1, 2):
        cu("set_ar", value=a); cu("read_ar"); cu("set_reg", reg="ABD"[b], value=data())
    elif b in (3, 4):
        cu("set_ar", value=a); cu("write_reg", reg="AC"[b - 3])
    elif b == 5:
        cu("add")
    elif b == 6:
        cu("dec")
    elif b == 7:
        cu("zero")
        if me("cu")["notice"] == "D is not zero":
            cu("pc_set", value=a)
    elif b == 8:
        cu("set_ar", value=a); cu("read_ar"); cu("out", value=data())

board = [t for t in call("/api/board")["teams"] if t["id"] == A.team][0]
print("output", board["output"], "expected", expected, "instructions", board["instrs"],
      "mistakes", board["errors"], "hand-offs", handoffs, "halted", board["halted"])
assert board["output"] == expected and board["halted"] and board["errors"] == 0
print("PASS")
