#!/usr/bin/env python3
r"""lint_v1.py — semantic-vacuity gate for the Accountable Emergence v1 spec.

Stdlib only. Gates a Markdown spec that embeds ```prolog blocks.

Design discipline (from 05-linter): "a constraint is only as strong as the
failure mode it names." This lint operationalizes SEMANTIC vacuity, not just
syntax:

  SYNTACTIC layer
    S1 singletons        — a variable used once in a clause means "anything goes"
    S2 arity drift       — same predicate name used at two arities
    S3 undefined predicate — used in a body/constraint but never defined or
                           declared primitive (NAF over it fails silently)
    S4 circular definition — a dependency SCC with no base clause exiting it

  SEMANTIC layer
    M1 unnamed failure mode — every rule and constraint must carry a % FAILURE:
                           annotation naming a constructible failure. A rule with
                           no named failure mode constrains nothing we can check.
    M2 tautological constraint — `:- P, \+ Q` where Q is entailed by P by one-step
                           definitional unfolding (redundancy masquerading as a ban)
    M3 derived right      — a right that is derived by a rule is a default setting,
                           not an entrenched right (rights must be primitive)
    M4 right without subject — a right must be a relation held by a party (arity>=2)
    M5 strong-emergence over-advertising — prose claiming untraceable / designer-free
                           macro-order without the weak-emergence qualifier
    M6 required commitments — the converged v1 claims must actually be present
                           (weak emergence, three-way taxonomy, forgetting scope,
                           one-limit-three-registers, unwitnessed avowal, falsifiability)

Exit codes: 0 = clean, 1 = vacuity/defects found, 2 = usage/IO error.
Self-test:  python3 lint_v1.py --self-test
            lint a deliberately vacuous fixture (must FAIL) and the clean v1 (must PASS).
"""
import re
import sys
import os

# ---------------------------------------------------------------- prolog parsing

BUILTINS = {
    ("findall", 3), ("member", 2), ("length", 2), ("include", 3),
    ("foldl", 4), ("once", 1), ("nat", 1), ("true", 0), ("fail", 0),
    ("append", 3), ("sort", 2), ("msort", 2), ("maplist", 2),
    ("between", 3), ("=", 2), ("\\=", 2), (">", 2), ("<", 2),
    ("=<", 2), (">=", 2), ("is", 2), ("\\+", 1), ("once", 1),
    # declaration predicates, usable in bodies (e.g. right(Right) in entrenchment)
    ("primitive", 1), ("right", 1),
}

CLAUSE_RE = re.compile(r"^\s*(:-|[^%\s].*?)\s*$")


def strip_comment(line):
    # remove % comments but keep strings simple (spec has no % inside atoms)
    idx = line.find("%")
    return line[:idx] if idx >= 0 else line


def extract_prolog_blocks(text):
    blocks = []
    in_block = False
    cur = []
    for line in text.splitlines():
        if line.strip().startswith("```prolog"):
            in_block = True
            cur = []
            continue
        if in_block and line.strip().startswith("```"):
            in_block = False
            blocks.append("\n".join(cur))
            continue
        if in_block:
            cur.append(line)
    return blocks


def tokenize_atoms(s):
    return re.findall(r"[A-Za-z_][A-Za-z0-9_]*", s)


def split_top_level(s, sep=","):
    """Split on sep at paren-depth 0 (ignores sep inside (...))."""
    parts, depth, buf = [], 0, []
    for ch in s:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == sep and depth == 0:
            parts.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if buf:
        parts.append("".join(buf).strip())
    return [p for p in parts if p]


LITERAL_RE = re.compile(r"^\s*(\\\+\s*)?([a-z_][A-Za-z0-9_]*)\s*(?:\((.*)\))?\s*$", re.S)


def parse_literal(lit):
    """Return (negated, name, arity, args_str) or None if not a plain literal."""
    lit = lit.strip()
    neg = False
    if lit.startswith("\\+"):
        neg = True
        lit = lit[2:].strip()
        # \+ (A ; B) or \+ (A, B) — compound negation; treat specially
        if lit.startswith("("):
            return ("compound_neg", lit)
    m = LITERAL_RE.match(lit)
    if not m:
        return None
    name = m.group(2)
    args = m.group(3)
    arity = 0 if args is None else len(split_top_level(args))
    return (neg, name, arity, args or "")


class Clause:
    def __init__(self, kind, head, body, failure, line, head_args=""):
        self.kind = kind          # 'rule' | 'constraint' | 'fact'
        self.head = head          # (name, arity) or None
        self.head_args = head_args  # raw head argument text (for singleton scan)
        self.body = body          # raw body string
        self.failure = failure    # failure-mode annotation text or None
        self.line = line
        self.literals = []        # parsed body literals
        self.head_name = head[0] if head else None
        self.head_arity = head[1] if head else None


def parse_block(block, findings):
    """Parse one prolog block into clauses, attaching preceding % FAILURE comments."""
    clauses = []
    lines = block.splitlines()
    pending_failure = None
    pending_comments = []
    i = 0
    # join continuation lines: a clause ends at a '.' at depth 0
    raw = []
    buf = []
    comment_buf = []
    for ln in lines:
        stripped = ln.strip()
        if stripped.startswith("%"):
            comment_buf.append(stripped)
            continue
        if not stripped:
            continue
        buf.append(ln)
        joined = " ".join(x.strip() for x in buf)
        # clause terminates when a '.' appears at paren depth 0
        depth = 0
        terminated = False
        for ch in joined:
            if ch in "([":
                depth += 1
            elif ch in ")]":
                depth -= 1
            elif ch == "." and depth == 0:
                terminated = True
                break
        if terminated:
            clause_text = joined[: joined.rfind(".")].strip()
            failure = None
            for c in comment_buf:
                if "FAILURE:" in c:
                    failure = c.split("FAILURE:", 1)[1].strip()
            raw.append((clause_text, failure, comment_buf[:]))
            buf = []
            comment_buf = []
    # leftover unterminated
    if buf:
        findings.append(("S0", "unterminated clause: " + " ".join(buf)[:80]))

    for clause_text, failure, comments in raw:
        if clause_text.startswith(":-"):
            body = clause_text[2:].strip()
            c = Clause("constraint", None, body, failure, 0)
        else:
            if ":-" in clause_text:
                head_s, body = clause_text.split(":-", 1)
                head_s = head_s.strip()
                body = body.strip()
                hm = LITERAL_RE.match(head_s)
                head = None
                hargs = ""
                if hm:
                    hargs = hm.group(3) or ""
                    harity = 0 if hm.group(3) is None else len(split_top_level(hargs))
                    head = (hm.group(2), harity)
                c = Clause("rule", head, body, failure, 0, hargs)
            else:
                hm = LITERAL_RE.match(clause_text)
                head = None
                hargs = ""
                if hm:
                    hargs = hm.group(3) or ""
                    harity = 0 if hm.group(3) is None else len(split_top_level(hargs))
                    head = (hm.group(2), harity)
                c = Clause("fact", head, "", failure, 0, hargs)
        # parse body literals
        if c.body:
            for lit in split_top_level(c.body):
                pl = parse_literal(lit)
                if pl is not None:
                    c.literals.append(pl)
        clauses.append(c)
    return clauses


# ---------------------------------------------------------------- semantic checks

def mainLint(path):
    findings = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"IO error: {e}", file=sys.stderr)
        return 2

    blocks = extract_prolog_blocks(text)
    clauses = []
    for b in blocks:
        clauses.extend(parse_block(b, findings))

    # gather primitive/right declarations from fact heads primitive(X)/right(X)
    primitives = set()
    rights = set()
    defined = {}
    prim_right = []
    for b in blocks:
        for ln in b.splitlines():
            s = strip_comment(ln).strip()
            m = re.match(r"^(primitive|right)\(\s*([a-z_][A-Za-z0-9_]*)\s*/\s*(\d+)\s*\)\.$", s)
            if m:
                prim_right.append((m.group(1), m.group(2), int(m.group(3))))
            m2 = re.match(r"^primitive\(\s*transcendental\((.*)\)\s*\)\.$", s)
            if m2:
                prim_right.append(("stipulation", m2.group(1), 0))
    for kind, name, arity in prim_right:
        if kind == "primitive":
            primitives.add((name, arity))
        elif kind == "right":
            rights.add((name, arity))

    for c in clauses:
        if c.head and c.head_name not in ("primitive", "right"):
            defined.setdefault(c.head, []).append(c)

    # mark axiom schemata (comment % AXIOM SCHEMA attached) — we detect via failure text
    # S2 arity drift
    arities = {}
    def note_use(name, arity):
        arities.setdefault(name, set()).add(arity)
    for c in clauses:
        if c.head and c.head_name not in ("primitive", "right"):
            note_use(c.head_name, c.head_arity)
        for lit in c.literals:
            if isinstance(lit, tuple) and len(lit) == 4:
                neg, name, arity, args = lit
                note_use(name, arity)
    for name, ars in arities.items():
        if len(ars) > 1:
            findings.append(("S2", f"arity drift: {name} used at arities {sorted(ars)}"))

    # S3 undefined predicate
    def is_defined(name, arity):
        if (name, arity) in primitives:
            return True
        if (name, arity) in defined:
            return True
        if (name, arity) in BUILTINS:
            return True
        return False
    for c in clauses:
        for lit in c.literals:
            if isinstance(lit, tuple) and len(lit) == 4:
                neg, name, arity, args = lit
                if not is_defined(name, arity):
                    findings.append(("S3", f"undefined predicate {name}/{arity} in {'constraint' if c.kind=='constraint' else c.head_name or 'clause'}"))

    # S1 singletons (per clause, head+body variable occurrences)
    for c in clauses:
        if c.kind == "fact":
            continue
        scope = (c.head_args or "") + " , " + (c.body or "")
        vars_ = re.findall(r"\b([A-Z_][A-Za-z0-9_]*)\b", scope)
        counts = {}
        for v in vars_:
            if v == "_":
                continue
            counts[v] = counts.get(v, 0) + 1
        for v, n in counts.items():
            if n == 1 and not v.startswith("_"):
                findings.append(("S1", f"singleton variable {v} in {c.head_name or 'constraint'}"))

    # S4 circular definitions (SCC with no base exit)
    # build dependency graph among defined predicates
    deps = {}
    for key, cs in defined.items():
        d = set()
        for c in cs:
            for lit in c.literals:
                if isinstance(lit, tuple) and len(lit) == 4:
                    neg, name, arity, args = lit
                    if (name, arity) in defined:
                        d.add((name, arity))
        deps[key] = d
    # find SCCs (Tarjan)
    index = {}
    low = {}
    onstack = {}
    stack = []
    counter = [0]
    sccs = []
    def strongconnect(v):
        index[v] = counter[0]; low[v] = counter[0]; counter[0] += 1
        stack.append(v); onstack[v] = True
        for w in deps.get(v, set()):
            if w not in index:
                strongconnect(w); low[v] = min(low[v], low[w])
            elif onstack.get(w):
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop(); onstack[w] = False; comp.append(w)
                if w == v:
                    break
            sccs.append(comp)
    for v in list(deps):
        if v not in index:
            strongconnect(v)
    for comp in sccs:
        if len(comp) == 1:
            v = comp[0]
            if v not in deps.get(v, set()):
                continue  # no self-loop
        compset = set(comp)
        # base exit: some clause of some member whose body avoids all comp members
        has_base = False
        for v in comp:
            for c in defined.get(v, []):
                body_preds = set()
                for lit in c.literals:
                    if isinstance(lit, tuple) and len(lit) == 4:
                        body_preds.add((lit[1], lit[2]))
                if not (body_preds & compset):
                    has_base = True
        if not has_base:
            names = ", ".join(f"{n}/{a}" for n, a in comp)
            findings.append(("S4", f"circular definition with no base case: {names}"))

    # M1 unnamed failure mode (rules + constraints)
    for c in clauses:
        if c.kind in ("rule", "constraint"):
            if not c.failure:
                findings.append(("M1", f"no named failure mode (% FAILURE:) on {c.head_name or 'constraint'}"))

    # M3 derived right
    for (name, arity) in rights:
        for c in defined.get((name, arity), []):
            if c.kind == "rule":
                findings.append(("M3", f"right {name}/{arity} is derived by a rule — a derived right is a default setting, not entrenched"))

    # M4 right without subject
    for (name, arity) in rights:
        if arity < 2:
            findings.append(("M4", f"right {name}/{arity} has no subject (a right must be held by a party; arity>=2)"))

    # M2 tautological constraint (one-step unfolding)
    for c in clauses:
        if c.kind != "constraint":
            continue
        pos = [l for l in c.literals if isinstance(l, tuple) and len(l) == 4 and not l[0]]
        negs = [l for l in c.literals if isinstance(l, tuple) and len(l) == 4 and l[0]]
        for (neg, nname, narity, nargs) in negs:
            for (p, pname, parity, pargs) in pos:
                if pname == nname and parity == narity:
                    findings.append(("M2", f"tautological constraint: \\+ {nname}/{narity} negates a predicate asserted positively in the same body"))
                    continue
                # one-step: does pname's definition body contain nname?
                for dc in defined.get((pname, parity), []):
                    for lit in dc.literals:
                        if isinstance(lit, tuple) and len(lit) == 4:
                            if lit[1] == nname and lit[2] == narity:
                                findings.append(("M2", f"vacuous constraint: \\+ {nname}/{narity} is entailed by {pname}/{parity} by definition"))

    # M7 compound negation in a constraint — the inverted-contestability pattern.
    # \+ (A ; B) forbids "no A and not-B": it can require exercise of a right
    # instead of permitting it. Rights must be permitted, never required.
    for c in clauses:
        if c.kind != "constraint":
            continue
        for lit in c.literals:
            if isinstance(lit, tuple) and len(lit) == 2 and lit[0] == "compound_neg":
                findings.append(("M7", "compound negation in constraint (inversion risk): "
                                 "express rights as permissions, not required exercise"))

    # M5 strong-emergence over-advertising (prose)
    strong_phrases = [
        "no designer wrote", "not designed", "nothing here is specified",
        "strong emergence", "irreducible to", "uncaused", "wholly novel",
        "not traceable", "designer-free",
    ]
    negators = ["not strong", "weak", "reject", "over-advertis", "over-promis", "not claim", "deny", "denied"]
    for ln in text.splitlines():
        low = ln.lower()
        for ph in strong_phrases:
            if ph in low:
                if not any(neg in low for neg in negators):
                    findings.append(("M5", f"strong-emergence over-advertising: '{ph}' in: {ln.strip()[:90]}"))

    # M6 required commitments
    required = {
        "WEAK-EMERGENCE": "weak-emergence framing",
        "TAXONOMY": "three-way seeded/emergent/constitutional taxonomy",
        "FORGETTING-SCOPE": "forgetting right's scope",
        "LIMIT-REGISTERS": "one limit in three registers",
        "UNWITNESSED-AVOWAL": "maintainer's unwitnessed avowal",
        "FALSIFIABILITY": "falsifiability posture",
    }
    for marker, desc in required.items():
        if marker not in text:
            findings.append(("M6", f"missing required v1 commitment: {desc} (marker {marker})"))
    # exact forgetting-scope sentence
    scope_sentence = ("facts (origins) are permanent; meanings are contestable and sealable by the subject; "
                      "avowals are retractable by the author; joint records deactivate by unilateral revocation, "
                      "never by unilateral sealing.")
    if scope_sentence.lower() not in text.lower():
        findings.append(("M6", "forgetting-scope sentence not present verbatim"))

    return findings


def report(findings, label):
    if not findings:
        print(f"[PASS] {label}: no semantic vacuity detected.")
        return 0
    print(f"[FAIL] {label}: {len(findings)} finding(s):")
    for code, msg in findings:
        print(f"  {code}: {msg}")
    return 1


VACUOUS_FIXTURE = """# Vacuous fixture (deliberately broken)

The order is grown and not designed; no designer wrote it.

```prolog
agent(A) :- party(A).
party(A) :- agent(A).

may_contest(R) :- record(R, _).
right(may_contest/1).

:- record(R, _), \\+ (contest(C, R) ; \\+ contestable(R)).

:- effect(E), \\+ effect_via(_, E).
effect(E) :- record(R, _), effect_via(R, E).

:- state(W), \\+ world_state(W).

:- revoked(R), right(R).

population(P, M) :- medium(M), findall(A, participant(A, P), Agents).
```
"""


def self_test(v1_path):
    import tempfile
    ok = True
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(VACUOUS_FIXTURE)
        fixture_path = f.name
    try:
        f_find = mainLint(fixture_path)
        rc_fixture = report(f_find, "vacuous fixture")
        v_find = mainLint(v1_path)
        rc_v1 = report(v_find, "v1 spec")
        print("\n--- self-test summary ---")
        print(f"vacuous fixture exit code: {rc_fixture} (expected 1)")
        print(f"v1 spec exit code:         {rc_v1} (expected 0)")
        if rc_fixture != 1:
            print("SELF-TEST FAIL: lint did not catch the vacuous fixture (lint is itself vacuous)")
            ok = False
        if rc_v1 != 0:
            print("SELF-TEST FAIL: lint rejected the clean v1")
            ok = False
        return 0 if ok else 1
    finally:
        os.unlink(fixture_path)


def main(argv):
    if len(argv) >= 2 and argv[1] == "--self-test":
        here = os.path.dirname(os.path.abspath(__file__))
        v1 = os.path.join(here, "v1-spec.md")
        return self_test(v1)
    if len(argv) != 2:
        print("usage: lint_v1.py <spec.md> | --self-test", file=sys.stderr)
        return 2
    findings = mainLint(argv[1])
    return report(findings, argv[1])


if __name__ == "__main__":
    sys.exit(main(sys.argv))
