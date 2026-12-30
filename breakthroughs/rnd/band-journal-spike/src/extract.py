#!/usr/bin/env python3
"""band-journal spike - revision extractor (stdlib only).

Parses a bare git clone's first-parent history into per-revision dimension
vectors: named numeric scalar parameters extracted from code-as-text.

Pre-registered rules (fixed before any measurement, never tuned after):
  * Scope S1 (all-code): every .py file in the revision tree.
  * Scope S2 (design-files): .py files whose source mentions the module
    token 'cadquery' or 'build123d' (the design-code filter).
  * A parameter is an Assign/AnnAssign whose target is a bare Name and whose
    value is a numeric literal (int/float, optionally unary-signed) in
    module, class, function, or method scope.
    Qualified key: <file>::[<Class>[.<method>.]]<name>.
  * Values exact: int -> Fraction(int); float -> Fraction(repr(float)),
    the shortest round-trip decimal, i.e. the source literal's exact value.
  * File renames are delete+add (blob-SHA tree history, no rename tracking).
  * Merge commits are walked via first-parent history only (documented).
"""
import ast
import subprocess
from fractions import Fraction

EXTS = (".py",)

def numeric_value(node):
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        v = numeric_value(node.operand)
        if v is None:
            return None
        return -v if isinstance(node.op, ast.USub) else v
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool):
            return None
        if isinstance(node.value, int):
            return Fraction(node.value)
        if isinstance(node.value, float):
            try:
                return Fraction(repr(node.value))
            except (ValueError, ZeroDivisionError):
                return None
    return None

def extract_params(src: str, path: str) -> dict:
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return {}
    out = {}
    def visit_body(body, prefix):
        for node in body:
            if isinstance(node, ast.Assign):
                v = numeric_value(node.value)
                if v is not None:
                    for t in node.targets:
                        if isinstance(t, ast.Name):
                            out[prefix + t.id] = v
            elif isinstance(node, ast.AnnAssign):
                if node.value is not None and isinstance(node.target, ast.Name):
                    v = numeric_value(node.value)
                    if v is not None:
                        out[prefix + node.target.id] = v
            elif isinstance(node, ast.ClassDef):
                visit_body(node.body, prefix + node.name + "::")
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                visit_body(node.body, prefix + node.name + "::")
    visit_body(tree.body, path + "::")
    return out

def design_source(src: str) -> bool:
    """Pre-registered S2 filter: module-token mention."""
    return ("cadquery" in src) or ("build123d" in src)

class CatFileBatch:
    """One long-lived 'git cat-file --batch' process per repo walk."""
    def __init__(self, repo):
        self.p = subprocess.Popen(
            ["git", "-C", repo, "cat-file", "--batch"],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def get(self, spec):
        self.p.stdin.write((spec + "\n").encode())
        self.p.stdin.flush()
        hdr = self.p.stdout.readline().decode("utf-8", "replace").strip()
        if hdr.endswith("missing"):
            return None
        parts = hdr.split()
        if len(parts) < 3 or parts[1] != "blob":
            return None
        size = int(parts[2])
        data = self.p.stdout.read(size)
        self.p.stdout.read(1)  # trailing newline
        return data
    def close(self):
        try:
            self.p.stdin.close()
            self.p.wait(timeout=10)
        except Exception:
            self.p.kill()

def ls_tree(repo, sha):
    out = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "-z", sha],
                         capture_output=True, check=True).stdout
    m = {}
    for rec in out.split(b"\0"):
        if not rec:
            continue
        meta, _, path = rec.partition(b"\t")
        parts = meta.split()
        if len(parts) == 3:
            m[path.decode("utf-8", "replace")] = parts[2].decode()
    return m

def first_parent_log(repo):
    out = subprocess.run(
        ["git", "-C", repo, "log", "--first-parent", "--reverse",
         "--format=%H\t%cI\t%s"],
        capture_output=True, check=True).stdout.decode("utf-8", "replace")
    revs = []
    for line in out.splitlines():
        if not line.strip():
            continue
        h, d, s = line.split("\t", 2)
        revs.append({"sha": h, "date": d, "subject": s})
    return revs

def build_history(repo, scope="S2"):
    """Return list of revisions: {sha,date,subject,state:{key:Fraction}}.

    Incremental: only files whose blob SHA changed since the previous
    first-parent revision are re-parsed; unchanged files carry forward.
    """
    revs = first_parent_log(repo)
    batch = CatFileBatch(repo)
    states = []
    prev_blobs = {}     # path -> blob sha (py files only)
    prev_state = {}     # key -> Fraction
    try:
        for rev in revs:
            h = rev["sha"]
            tree = ls_tree(repo, h)
            cur_blobs = {p: s for p, s in tree.items() if p.endswith(EXTS)}
            changed = [p for p, s in cur_blobs.items() if prev_blobs.get(p) != s]
            removed = [p for p in prev_blobs if p not in cur_blobs]
            cur_state = dict(prev_state)
            for p in removed:
                for k in list(cur_state):
                    if k.startswith(p + "::"):
                        del cur_state[k]
            for p in changed:
                # old keys of this file always drop first, even if the new
                # content fails the scope filter or cannot be fetched.
                for k in list(cur_state):
                    if k.startswith(p + "::"):
                        del cur_state[k]
                data = batch.get(f"{h}:{p}")
                if data is None:
                    continue
                src = data.decode("utf-8", "replace")
                if scope == "S2" and not design_source(src):
                    continue
                cur_state.update(extract_params(src, p))
            states.append({**rev, "state": cur_state})
            prev_blobs = cur_blobs
            prev_state = cur_state
    finally:
        batch.close()
    return states

if __name__ == "__main__":
    import sys, json
    repo = sys.argv[1]
    scope = sys.argv[2] if len(sys.argv) > 2 else "S2"
    hist = build_history(repo, scope)
    n_changed = sum(
        1 for a, b in zip(hist, hist[1:]) if a["state"] != b["state"])
    total_keys = len({k for r in hist for k in r["state"]})
    print(json.dumps({
        "repo": repo, "scope": scope, "revisions": len(hist),
        "revisions_with_state": sum(1 for r in hist if r["state"]),
        "revisions_with_change": n_changed, "distinct_keys": total_keys,
    }, indent=2))
