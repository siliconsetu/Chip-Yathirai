#!/usr/bin/env python3
"""Chip Yathirai: CPU role-play on the hub (FE-RP1, hub version). Standalone bundle.

Two teams of 7 students each play one 8-bit CPU (Control Unit, ALU+registers, PC/AR, Memory,
Address Bus, Data Bus, Control Bus) and run the Fibonacci program by passing values on their phones.

    python3 cpu_roleplay.py --port 8090 --pin 4321
Players:  http://<laptop-ip>:8090/          (pick a team and a role)
Board:    http://<laptop-ip>:8090/board     (project this)
Host:     http://<laptop-ip>:8090/host      (PIN; reset, iterations, strict mode, auto buses)
Only the Python standard library is used.
"""
import argparse, json, os, secrets, socket, threading, time
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

LOCK = threading.Lock()
HERE = os.path.dirname(os.path.abspath(__file__))

ROLES = [
    ("cu", "Control Unit"),
    ("alu", "ALU + Registers A B C D"),
    ("pc", "Program Counter + Address Register"),
    ("mem", "Memory (RAM)"),
    ("abus", "Address Bus"),
    ("dbus", "Data Bus"),
    ("cbus", "Control Bus"),
]
ROLE_NAMES = dict(ROLES)
CMDS = {0: "LOAD (a) -> A", 1: "LOAD (a) -> B", 2: "LOAD (a) -> D", 3: "LOAD A -> (a)",
        4: "LOAD C -> (a)", 5: "ADD A,B -> C", 6: "DEC D", 7: "JMPDNZ a", 8: "OUT (a)", 9: "HALT"}
TWO_BYTE = {0, 1, 2, 3, 4, 7, 8}
PROGRAM = {0: 2, 1: 100, 2: 0, 3: 101, 4: 1, 5: 102, 6: 5, 7: 0, 8: 102, 9: 3, 10: 101,
           11: 4, 12: 102, 13: 6, 14: 7, 15: 2, 16: 8, 17: 102, 18: 9}


def reference_output(iters):
    """Instruction-level reference run of the program (host only)."""
    mem = [0] * 256
    for a, v in PROGRAM.items():
        mem[a] = v
    mem[100], mem[101], mem[102] = iters & 255, 1, 1
    pc = a_ = b = c = d = 0
    out, steps = [], 0
    while steps < 5000:
        op = mem[pc]; steps += 1
        arg = mem[(pc + 1) & 255]
        if op == 0: a_ = mem[arg]; pc += 2
        elif op == 1: b = mem[arg]; pc += 2
        elif op == 2: d = mem[arg]; pc += 2
        elif op == 3: mem[arg] = a_; pc += 2
        elif op == 4: mem[arg] = c; pc += 2
        elif op == 5: c = (a_ + b) & 255; pc += 1
        elif op == 6: d = (d - 1) & 255; pc += 1
        elif op == 7: pc = arg if d != 0 else pc + 2
        elif op == 8: out.append(mem[arg]); pc += 2
        else: break
        pc &= 255
    return out, steps


class Team:
    def __init__(self, tid, name, iters):
        self.tid, self.name = tid, name
        self.players = {}           # role -> {"name", "token"}
        self.reset(iters)

    def reset(self, iters):
        self.iters = iters
        self.mem = [0] * 256
        for a, v in PROGRAM.items():
            self.mem[a] = v
        self.mem[100], self.mem[101], self.mem[102] = iters & 255, 1, 1
        self.reg = {"PC": 0, "AR": 0, "CR": None, "OP": None, "A": 0, "B": 0, "C": 0, "D": 0}
        self.decoded = None          # command number the CU decoded
        self.last_data = None        # last byte the Data Bus delivered to the CU
        self.notice = ""             # ALU answer to the CU (zero test)
        self.port = {"addr": None, "addr_src": None, "cmd": None, "data": None}
        self.inbox = {r: [] for r, _ in ROLES}
        self.buses = {"abus": None, "dbus": None, "cbus": None}   # last value on each bus
        self.log = []
        self.output = []
        self.errors = 0
        self.instrs = 0
        self.halted = False
        self.started = None
        self.finished = None
        self.access = None           # last memory address read or written
        self.seq = 0

    # ---- helpers
    def add_log(self, text, bad=False):
        self.log.append({"t": time.strftime("%H:%M:%S"), "text": text, "bad": bad})
        self.log = self.log[-60:]

    def push(self, role, kind, prompt, inp="num", choices=None, **data):
        self.seq += 1
        self.inbox[role].append({"id": self.seq, "kind": kind, "prompt": prompt, "input": inp,
                                 "choices": choices or [], "data": data})


class Game:
    def __init__(self, pin, state_file):
        self.pin, self.state_file = pin, state_file
        self.strict = True
        self.auto_bus = False
        self.iters = 3
        self.teams = {"t1": Team("t1", "Team 1", 3), "t2": Team("t2", "Team 2", 3)}
        self.tokens = {}            # token -> (team, role)
        self.predictions = []
        self.join = None
        self.demo = {}

    # ------------------------------------------------------------------ checks
    def check(self, t, ok, who, what, got, exp):
        """Returns error text (strict and wrong) or None. Counts mistakes."""
        if ok:
            return None
        t.errors += 1
        t.add_log(f"{ROLE_NAMES[who]}: {what} {got} (expected {exp})", bad=True)
        if self.strict:
            return "Not quite. Check again."
        return None

    # ------------------------------------------------------------------ buses
    def to_abus(self, t, value, src):
        if self.auto_bus:
            self.bus_deliver(t, "abus", value, {"src": src})
        else:
            t.push("abus", "carry", f"Carry address {value} from {src} to Memory. Type the address.", value=value, src=src)

    def to_dbus(self, t, value, src, dst):
        if self.auto_bus:
            self.bus_deliver(t, "dbus", value, {"src": src, "dst": dst})
        else:
            where = "the Control Unit" if dst == "cu" else "Memory"
            t.push("dbus", "carry", f"Carry data {value} from {src} to {where}. Type the value as you say it.",
                   value=value, src=src, dst=dst)

    def to_cbus(self, t, cmd):
        if self.auto_bus:
            self.bus_deliver(t, "cbus", cmd, {})
        else:
            t.push("cbus", "cmd", f"The Control Unit says '{cmd}'. Deliver it to Memory.", inp="choice",
                   choices=["read", "write"], value=cmd)

    def bus_deliver(self, t, bus, value, d):
        t.buses[bus] = value
        if bus == "abus":
            t.port["addr"], t.port["addr_src"] = value, d.get("src")
            t.add_log(f"Address Bus -> Memory: address {value} (from {d.get('src')})")
        elif bus == "cbus":
            t.port["cmd"] = value
            t.add_log(f"Control Bus -> Memory: {value}")
        else:
            if d.get("dst") == "cu":
                t.last_data = value
                t.add_log(f"Data Bus -> Control Unit: {value}")
            else:
                t.port["data"] = value
                t.add_log(f"Data Bus -> Memory: {value}")
        self.check_port(t)

    def check_port(self, t):
        p = t.port
        if p["addr"] is None or p["cmd"] is None:
            return
        if any(i["kind"] in ("read", "write") for i in t.inbox["mem"]):
            return
        if p["cmd"] == "read":
            t.push("mem", "read", f"READ request at address {p['addr']}. Find that cell and type the byte stored there.",
                   addr=p["addr"])
        elif p["cmd"] == "write" and p["data"] is not None:
            t.push("mem", "write", f"WRITE request: store {p['data']} at address {p['addr']}. Type the value into the cell.",
                   addr=p["addr"], value=p["data"])

    # ------------------------------------------------------------------ CU actions
    def cu_action(self, t, a, args):
        if t.halted:
            return "The program has finished."
        if t.started is None:
            t.started = time.time()
        r = t.reg
        v = args.get("value")
        if v is not None:
            try:
                v = int(v)
            except (TypeError, ValueError):
                return "Type a number."
            if not 0 <= v <= 255:
                return "Values are 0 to 255."
        if a == "fetch":
            t.push("pc", "send_pc", "Control Unit: send the PROGRAM COUNTER to the Address Bus. Type the PC value.")
            self.to_cbus(t, "read")
            t.add_log("Control Unit: FETCH (read at PC)")
        elif a == "read_ar":
            t.push("pc", "send_ar", "Control Unit: send the ADDRESS REGISTER to the Address Bus. Type the AR value.")
            self.to_cbus(t, "read")
            t.add_log("Control Unit: read at AR")
        elif a == "store_cr":
            e = self.check(t, v == t.last_data, "cu", "Command Register =", v, t.last_data)
            if e: return e
            r["CR"], r["OP"], t.decoded = v, None, None
            t.add_log(f"Control Unit: Command Register = {v}")
        elif a == "decode":
            c = args.get("cmd")
            try: c = int(c)
            except (TypeError, ValueError): return "Pick a command."
            e = self.check(t, c == r["CR"], "cu", "decoded command", c, r["CR"])
            if e: return e
            t.decoded = c
            t.instrs += 1
            t.add_log(f"Control Unit: DECODE {r['CR']} = {CMDS.get(c, '?')}")
        elif a == "store_op":
            e = self.check(t, v == t.last_data, "cu", "operand a =", v, t.last_data)
            if e: return e
            r["OP"] = v
            t.add_log(f"Control Unit: operand a = {v}")
        elif a == "pc_inc":
            t.push("pc", "pc_inc", "Control Unit: PC + 1. Type the new PC value.")
        elif a == "pc_set":
            if v is None: return "Type the jump address."
            t.push("pc", "pc_set", f"Control Unit: PC = {v}. Type the new PC value.", a=v)
        elif a == "set_ar":
            if v is None: return "Type the address."
            t.push("pc", "set_ar", f"Control Unit: put {v} in the ADDRESS REGISTER. Type the new AR value.", a=v)
        elif a == "set_reg":
            reg = args.get("reg")
            if reg not in ("A", "B", "C", "D"): return "Pick a register."
            e = self.check(t, v == t.last_data, "cu", f"value for {reg} =", v, t.last_data)
            if e: return e
            t.push("alu", "set_reg", f"Control Unit: write {v} into register {reg}. Type the new value of {reg}.",
                   reg=reg, value=v)
        elif a == "write_reg":
            reg = args.get("reg")
            if reg not in ("A", "B", "C", "D"): return "Pick a register."
            t.push("pc", "send_ar", "Control Unit: send the ADDRESS REGISTER to the Address Bus. Type the AR value.")
            t.push("alu", "put_on_bus", f"Control Unit: put register {reg} on the Data Bus. Type the value of {reg}.", reg=reg)
            self.to_cbus(t, "write")
            t.add_log(f"Control Unit: write register {reg} to memory at AR")
        elif a == "add":
            t.push("alu", "add", "Control Unit: ADD. C = A + B (8-bit). Type the new value of C.")
        elif a == "dec":
            t.push("alu", "dec", "Control Unit: DEC D. D = D - 1 (8-bit). Type the new value of D.")
        elif a == "zero":
            t.notice = ""
            t.push("alu", "zero", "Control Unit asks: is D zero?", inp="choice", choices=["D is zero", "D is not zero"])
        elif a == "out":
            e = self.check(t, v == t.last_data, "cu", "output", v, t.last_data)
            if e: return e
            t.output.append(v)
            t.add_log(f"Control Unit: THE OUTPUT IS {v}")
        elif a == "halt":
            e = self.check(t, t.decoded == 9, "cu", "HALT while decoded command is", t.decoded, 9)
            if e: return e
            t.halted, t.finished = True, time.time()
            t.add_log("Control Unit: PROGRAM FINISHED")
        else:
            return "Unknown action."
        return None

    # ------------------------------------------------------------------ responses
    def respond(self, t, role, item, value):
        k, d, r = item["kind"], item["data"], t.reg
        if item["input"] == "num":
            try:
                value = int(value)
            except (TypeError, ValueError):
                return "Type a number."
            if not 0 <= value <= 255:
                return "Values are 0 to 255."
        e = None
        if role == "pc":
            if k == "send_pc":
                e = self.check(t, value == r["PC"], role, "PC sent =", value, r["PC"])
                if not e: self.to_abus(t, value, "PC")
            elif k == "send_ar":
                e = self.check(t, value == r["AR"], role, "AR sent =", value, r["AR"])
                if not e: self.to_abus(t, value, "AR")
            elif k == "pc_inc":
                exp = (r["PC"] + 1) & 255
                e = self.check(t, value == exp, role, "PC + 1 =", value, exp)
                if not e: r["PC"] = value; t.add_log(f"PC = {value}")
            elif k == "pc_set":
                e = self.check(t, value == d["a"], role, "PC =", value, d["a"])
                if not e: r["PC"] = value; t.add_log(f"PC = {value} (jump)")
            elif k == "set_ar":
                e = self.check(t, value == d["a"], role, "AR =", value, d["a"])
                if not e: r["AR"] = value; t.add_log(f"AR = {value}")
        elif role == "alu":
            if k == "set_reg":
                e = self.check(t, value == d["value"], role, f"{d['reg']} =", value, d["value"])
                if not e: r[d["reg"]] = value; t.add_log(f"Register {d['reg']} = {value}")
            elif k == "put_on_bus":
                exp = r[d["reg"]]
                e = self.check(t, value == exp, role, f"{d['reg']} on bus =", value, exp)
                if not e: self.to_dbus(t, value, f"register {d['reg']}", "mem")
            elif k == "add":
                exp = (r["A"] + r["B"]) & 255
                e = self.check(t, value == exp, role, "C = A + B =", value, exp)
                if not e:
                    r["C"] = value
                    t.add_log(f"ALU: C = {r['A']} + {r['B']} = {value}" + ("  (carry! wrapped)" if r["A"] + r["B"] > 255 else ""))
            elif k == "dec":
                exp = (r["D"] - 1) & 255
                e = self.check(t, value == exp, role, "D - 1 =", value, exp)
                if not e: r["D"] = value; t.add_log(f"ALU: D = {value}")
            elif k == "zero":
                exp = "D is zero" if r["D"] == 0 else "D is not zero"
                e = self.check(t, value == exp, role, "zero test:", value, exp)
                if not e: t.notice = value; t.add_log(f"ALU -> Control Unit: {value}")
        elif role == "abus":
            e = self.check(t, value == d["value"], role, "address carried =", value, d["value"])
            if not e: self.bus_deliver(t, "abus", value, d)
        elif role == "dbus":
            e = self.check(t, value == d["value"], role, "data carried =", value, d["value"])
            if not e: self.bus_deliver(t, "dbus", value, d)
        elif role == "cbus":
            e = self.check(t, value == d["value"], role, "command delivered:", value, d["value"])
            if not e: self.bus_deliver(t, "cbus", value, d)
        elif role == "mem":
            addr = d["addr"]
            if k == "read":
                exp = t.mem[addr]
                e = self.check(t, value == exp, role, f"mem[{addr}] =", value, exp)
                if not e:
                    t.access = ("read", addr)
                    t.add_log(f"Memory: read [{addr}] = {value}")
                    t.port = {"addr": None, "addr_src": None, "cmd": None, "data": None}
                    self.to_dbus(t, value, f"memory [{addr}]", "cu")
            elif k == "write":
                e = self.check(t, value == d["value"], role, f"stored at [{addr}]:", value, d["value"])
                if not e:
                    t.mem[addr] = value
                    t.access = ("write", addr)
                    t.add_log(f"Memory: [{addr}] = {value}")
                    t.port = {"addr": None, "addr_src": None, "cmd": None, "data": None}
        if not e:
            t.inbox[role] = [i for i in t.inbox[role] if i["id"] != item["id"]]
        return e

    # ------------------------------------------------------------------ views
    def team_public(self, t):
        r = t.reg
        cur = None
        if t.decoded is not None:
            cur = CMDS.get(t.decoded, "?")
            if r["OP"] is not None and "a" in cur:
                cur = cur.replace("(a)", f"({r['OP']})").replace(" a", f" {r['OP']}")
        el = None
        if t.started:
            el = int((t.finished or time.time()) - t.started)
        return {"id": t.tid, "name": t.name, "reg": r, "decoded": t.decoded, "current": cur,
                "last_data": t.last_data, "buses": t.buses, "port": t.port, "log": t.log[-12:],
                "output": t.output, "errors": t.errors, "instrs": t.instrs, "halted": t.halted,
                "elapsed": el, "access": t.access, "iters": t.iters,
                "mem": {str(a): t.mem[a] for a in list(range(0, 20)) + [100, 101, 102]},
                "players": {r_: p["name"] for r_, p in t.players.items()},
                "pending": {r_: len(v) for r_, v in t.inbox.items()},
                "waiting": [ROLE_NAMES[r_] + ": " + v[0]["prompt"] for r_, v in t.inbox.items() if v]}

    def player_view(self, tok):
        tr = self.tokens.get(tok)
        if not tr:
            return {"error": "not joined"}
        t = self.teams[tr[0]]; role = tr[1]
        v = {"team": t.name, "role": role, "role_name": ROLE_NAMES[role],
             "me": t.players.get(role, {}).get("name"), "inbox": t.inbox[role], "halted": t.halted,
             "strict": self.strict, "auto_bus": self.auto_bus}
        if role == "cu":
            v.update(cr=t.reg["CR"], op=t.reg["OP"], decoded=t.decoded, last_data=t.last_data,
                     notice=t.notice, cmds=CMDS, output=t.output)
        elif role == "alu":
            v.update(regs={k: t.reg[k] for k in "ABCD"})
        elif role == "pc":
            v.update(regs={"PC": t.reg["PC"], "AR": t.reg["AR"]})
        elif role == "mem":
            v.update(mem=t.mem, access=t.access)
        return v

    def save(self):
        try:
            with open(self.state_file, "w") as f:
                json.dump({"teams": {k: self.team_public(t) for k, t in self.teams.items()},
                           "predictions": self.predictions}, f)
        except OSError:
            pass


# ---------------------------------------------------------------------- demo stepper
def answer_for(t, role, it):
    k, d, r = it["kind"], it["data"], t.reg
    if role == "pc":
        return {"send_pc": r["PC"], "send_ar": r["AR"], "pc_inc": (r["PC"] + 1) & 255}.get(k, d.get("a"))
    if role == "alu":
        return {"set_reg": d.get("value"), "put_on_bus": r.get(d.get("reg")), "add": (r["A"] + r["B"]) & 255,
                "dec": (r["D"] - 1) & 255, "zero": "D is zero" if r["D"] == 0 else "D is not zero"}[k]
    if role == "mem":
        return t.mem[d["addr"]] if k == "read" else d["value"]
    return d["value"]


def demo_gen(g, t):
    """Plays the whole team correctly. Yields "h" after every hand-off, "i" after every finished instruction."""
    def cu(action, **kw):
        e = g.cu_action(t, action, kw)
        if e:
            raise RuntimeError(e)
        yield "h"
        for _ in range(60):          # deliver everything this command started, one hand-off at a time
            moved = False
            for role in ("pc", "abus", "cbus", "alu", "dbus", "mem"):
                if t.inbox[role]:
                    it = t.inbox[role][0]
                    e = g.respond(t, role, it, answer_for(t, role, it))
                    if e:
                        raise RuntimeError(e)
                    moved = True
                    yield "h"
                    break
            if not moved:
                return
    while not t.halted:
        yield from cu("fetch"); b = t.last_data
        yield from cu("store_cr", value=b); yield from cu("decode", cmd=b); yield from cu("pc_inc")
        if b == 9:
            yield from cu("halt"); yield "i"; return
        a = None
        if b in TWO_BYTE:
            yield from cu("fetch"); a = t.last_data
            yield from cu("store_op", value=a); yield from cu("pc_inc")
        if b in (0, 1, 2):
            yield from cu("set_ar", value=a); yield from cu("read_ar")
            yield from cu("set_reg", reg="ABD"[b], value=t.last_data)
        elif b in (3, 4):
            yield from cu("set_ar", value=a); yield from cu("write_reg", reg="AC"[b - 3])
        elif b == 5:
            yield from cu("add")
        elif b == 6:
            yield from cu("dec")
        elif b == 7:
            yield from cu("zero")
            if t.notice == "D is not zero":
                yield from cu("pc_set", value=a)
        elif b == 8:
            yield from cu("set_ar", value=a); yield from cu("read_ar"); yield from cu("out", value=t.last_data)
        yield "i"


def demo_step(g, tid, unit):
    t = g.teams[tid]
    if t.halted:
        return "Program finished. Reset to run again."
    if g.demo.get(tid) is None:
        busy = any(t.inbox.values())
        if busy or t.instrs:
            return "Demo stepping starts from a fresh CPU: press Reset first (students' open requests would clash)."
        g.demo[tid] = demo_gen(g, t)
        t.add_log("DEMO: the host is stepping this CPU")
    gen = g.demo[tid]
    try:
        n = {"handoff": 1, "instr": 10 ** 6, "end": 10 ** 7}[unit]
        while n:
            m = next(gen)
            if unit == "handoff" and m == "h":
                n -= 1
            elif unit == "instr" and m == "i":
                n = 0
            elif unit == "end":
                n -= 1
    except StopIteration:
        g.demo[tid] = None
    except RuntimeError as e:
        g.demo[tid] = None
        return f"Demo stopped: {e}. Press Reset."
    if t.halted:
        g.demo[tid] = None
    return None


G = None


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype="application/json"):
        b = body if isinstance(body, bytes) else (json.dumps(body) if ctype == "application/json" else body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype + ("; charset=utf-8" if "text" in ctype or "json" in ctype else ""))
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            return {}

    def do_GET(self):
        u = urlparse(self.path); q = parse_qs(u.query)
        if u.path in ("/", "/play", "/board", "/host"):
            with open(os.path.join(HERE, "static", "index.html"), "rb") as f:
                return self.send(200, f.read(), "text/html")
        with LOCK:
            if u.path == "/api/board":
                return self.send(200, {"teams": [G.team_public(t) for t in G.teams.values()],
                                       "strict": G.strict, "auto_bus": G.auto_bus, "join": G.join})
            if u.path == "/api/me":
                return self.send(200, G.player_view(q.get("token", [""])[0]))
            if u.path == "/api/roles":
                return self.send(200, {"teams": [{"id": t.tid, "name": t.name,
                                                  "taken": {r: p["name"] for r, p in t.players.items()}}
                                                 for t in G.teams.values()], "roles": ROLES})
        self.send(404, {"error": "not found"})

    def do_POST(self):
        u = urlparse(self.path); b = self.body()
        with LOCK:
            res = self.post(u.path, b)
            G.save()
        self.send(200, res)

    def post(self, path, b):
        if path == "/api/join":
            t = G.teams.get(b.get("team")); role = b.get("role"); name = (b.get("name") or "").strip()[:30]
            if not t or role not in ROLE_NAMES or not name:
                return {"error": "Pick a team, a role and type your name."}
            if role in t.players:
                return {"error": f"{ROLE_NAMES[role]} in {t.name} is taken by {t.players[role]['name']}."}
            tok = secrets.token_urlsafe(12)
            t.players[role] = {"name": name, "token": tok}
            G.tokens[tok] = (t.tid, role)
            t.add_log(f"{name} joined as {ROLE_NAMES[role]}")
            return {"token": tok}
        if path == "/api/predict":
            try:
                G.predictions.append({"name": (b.get("name") or "")[:30], "value": int(b.get("value"))})
                return {"ok": True}
            except (TypeError, ValueError):
                return {"error": "Type a number."}
        if path in ("/api/act", "/api/respond"):
            tr = G.tokens.get(b.get("token"))
            if not tr:
                return {"error": "Join first."}
            t = G.teams[tr[0]]; role = tr[1]
            if path == "/api/act":
                if role != "cu":
                    return {"error": "Only the Control Unit gives commands."}
                return {"error": G.cu_action(t, b.get("action"), b)}
            item = next((i for i in t.inbox[role] if i["id"] == b.get("item")), None)
            if not item:
                return {"error": "That request is no longer open."}
            return {"error": G.respond(t, role, item, b.get("value"))}
        if path == "/api/host":
            if str(b.get("pin")) != G.pin:
                return {"error": "Wrong PIN."}
            a = b.get("action")
            if a == "reset":
                iters = int(b.get("iters", G.iters)); G.iters = iters
                G.demo = {}
                for t in G.teams.values():
                    t.reset(iters)
            elif a == "step":
                if b.get("team") not in G.teams:
                    return {"error": "Pick a team."}
                err = demo_step(G, b["team"], b.get("unit", "handoff"))
                if err:
                    return {"error": err}
            elif a == "names":
                for tid, n in (b.get("names") or {}).items():
                    if tid in G.teams and n.strip():
                        G.teams[tid].name = n.strip()[:30]
            elif a == "strict":
                G.strict = bool(b.get("on"))
            elif a == "auto_bus":
                G.auto_bus = bool(b.get("on"))
            elif a == "free_role":
                t = G.teams.get(b.get("team")); role = b.get("role")
                if t and role in t.players:
                    G.tokens.pop(t.players[role]["token"], None); del t.players[role]
            elif a == "clear_players":
                for t in G.teams.values():
                    for p in t.players.values():
                        G.tokens.pop(p["token"], None)
                    t.players = {}
            ref, steps = reference_output(G.iters)
            return {"ok": True, "strict": G.strict, "auto_bus": G.auto_bus, "iters": G.iters,
                    "expected_output": ref, "instructions": steps, "predictions": G.predictions[-100:],
                    "teams": [{"id": t.tid, "name": t.name, "players": {r: p["name"] for r, p in t.players.items()}}
                              for t in G.teams.values()]}
        return {"error": "unknown"}


def main():
    global G
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8090)
    ap.add_argument("--pin", default="4321")
    a = ap.parse_args()
    G = Game(a.pin, os.path.join(HERE, "roleplay_state.json"))
    ip = "localhost"
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.connect(("10.255.255.255", 1)); ip = s.getsockname()[0]; s.close()
    except OSError:
        pass
    G.join = f"{ip}:{a.port}"
    print(f"CPU role-play running.\n  Players: http://{ip}:{a.port}/\n  Board:   http://{ip}:{a.port}/board\n"
          f"  Host:    http://{ip}:{a.port}/host   (PIN {a.pin})\nCtrl+C to stop.")
    ThreadingHTTPServer(("0.0.0.0", a.port), H).serve_forever()


if __name__ == "__main__":
    main()
