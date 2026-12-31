#!/usr/bin/env python3
"""Compare r8 recursive trees to saved OpenAI HEAD and 8937a8f baselines."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

RAW = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-r8-20261231"
)
BASE = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-20261231"
)
NAMES = RAW / "remaining-31-names.txt"
UNWALKED_BEFORE = Path(
    "/home/proart/projects/tripartite-lfm/.research-cache/clay-ns/grok3/raw/lean-fork-trees-next-r7-20261231/remaining-unwalked.txt"
)


def refuse_if_exists(path: Path) -> None:
    if path.exists():
        raise SystemExit(f"destination already exists; refusing overwrite: {path}")


def slug(full_name: str) -> str:
    return full_name.replace("/", "_")


def maps(tree: dict) -> tuple[dict[str, tuple[str, str]], dict[str, str], dict[str, str]]:
    by_path = {}
    blobs = {}
    trees = {}
    for ent in tree.get("tree", []):
        p = ent["path"]
        t = ent["type"]
        sha = ent["sha"]
        by_path[p] = (t, sha)
        if t == "blob":
            blobs[p] = sha
        elif t == "tree":
            trees[p] = sha
    return by_path, blobs, trees


def cmp(fork: dict, base: dict) -> dict:
    f_all, f_blobs, f_trees = maps(fork)
    b_all, b_blobs, b_trees = maps(base)
    f_paths = set(f_all)
    b_paths = set(b_all)
    only_fork = sorted(f_paths - b_paths)
    only_base = sorted(b_paths - f_paths)
    blob_mis = sorted(p for p in (set(f_blobs) & set(b_blobs)) if f_blobs[p] != b_blobs[p])
    tree_mis = sorted(p for p in (set(f_trees) & set(b_trees)) if f_trees[p] != b_trees[p])
    identical = (
        not only_fork
        and not only_base
        and not blob_mis
        and not tree_mis
        and f_all == b_all
    )
    return {
        "identical": identical,
        "only_fork": len(only_fork),
        "only_base": len(only_base),
        "blob_mis": len(blob_mis),
        "tree_mis": len(tree_mis),
        "only_fork_paths": only_fork,
        "only_base_paths": only_base,
        "blob_mis_paths": blob_mis,
        "tree_mis_paths": tree_mis,
    }


def pin_sha(tree: dict, path: str) -> str:
    for ent in tree.get("tree", []):
        if ent.get("path") == path and ent.get("type") == "blob":
            return ent.get("sha") or ""
    return ""


def main() -> None:
    for dest in (
        RAW / "compare-r8.tsv",
        RAW / "compare-summary.json",
        RAW / "remaining-unwalked.txt",
    ):
        refuse_if_exists(dest)
    head_body = (BASE / "openai_NavierStokesAndEuler-tree-recursive.body").read_bytes()
    old_body = (BASE / "openai_NavierStokesAndEuler-tree-8937a8f.body").read_bytes()
    head = json.loads(head_body)
    old = json.loads(old_body)
    if head.get("sha") != "f9e8bc5b38b6e212696e8a30e3e91517af887bbd":
        raise SystemExit(f"saved HEAD tree sha unexpected: {head.get('sha')}")
    if old.get("sha") != "8937a8f4cbc7abaab5e9e97d1cc7f5d2319d9538":
        raise SystemExit(f"saved 8937a8f tree sha unexpected: {old.get('sha')}")
    if len(head.get("tree", [])) != 2673:
        raise SystemExit(f"saved HEAD entry count unexpected: {len(head.get('tree', []))}")
    if len(old.get("tree", [])) != 2500:
        raise SystemExit(f"saved 8937a8f entry count unexpected: {len(old.get('tree', []))}")
    names = [ln.strip() for ln in NAMES.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(names) != 31:
        raise SystemExit(f"expected 31 names, got {len(names)}")
    rows = []
    class_counts = {
        "identical_HEAD": 0,
        "identical_8937a8f": 0,
        "neither": 0,
        "unread": 0,
    }
    details = []
    classified = []
    for full_name in names:
        stem = f"{slug(full_name)}-tree-recursive"
        status_path = RAW / f"{stem}.status"
        status = status_path.read_text(encoding="utf-8").strip() if status_path.exists() else ""
        retry_status_path = RAW / f"{stem}-retry.status"
        retry_status = retry_status_path.read_text(encoding="utf-8").strip() if retry_status_path.exists() else ""
        source = ""
        body_path = RAW / f"{stem}.body"
        if status == "200" and body_path.exists() and body_path.stat().st_size:
            source = f"{stem}.body"
        elif retry_status == "200":
            source = f"{stem}-retry.body"
            body_path = RAW / source
        repo_meta = {}
        repo_body = RAW / f"{slug(full_name)}-repo.body"
        repo_status_path = RAW / f"{slug(full_name)}-repo.status"
        repo_status = repo_status_path.read_text(encoding="utf-8").strip() if repo_status_path.exists() else ""
        repo_retry = RAW / f"{slug(full_name)}-repo-retry.body"
        repo_retry_status_path = RAW / f"{slug(full_name)}-repo-retry.status"
        if repo_status == "200" and repo_body.exists() and repo_body.stat().st_size:
            repo_meta = json.loads(repo_body.read_bytes())
        elif repo_retry_status_path.exists() and repo_retry_status_path.read_text(encoding="utf-8").strip() == "200":
            repo_meta = json.loads(repo_retry.read_bytes())
        parent = ""
        if isinstance(repo_meta.get("parent"), dict):
            parent = repo_meta["parent"].get("full_name") or ""
        row = {
            "full_name": full_name,
            "default_branch": repo_meta.get("default_branch") or "main",
            "fork": repo_meta.get("fork"),
            "parent": parent,
            "orig_status": status,
            "retry_status": retry_status,
            "source_body": source,
            "bytes": 0,
            "md5": "",
            "tree_sha": "",
            "truncated": "",
            "entries": "",
            "lean": "",
            "class": "unread",
            "identical_HEAD": False,
            "identical_8937a8f": False,
            "head_only_fork": "",
            "head_only_openai": "",
            "head_blob_mis": "",
            "head_tree_mis": "",
            "old_only_fork": "",
            "old_only_openai": "",
            "old_blob_mis": "",
            "old_tree_mis": "",
            "lean_toolchain_sha": "",
        }
        if not source:
            class_counts["unread"] += 1
            rows.append(row)
            details.append({"full_name": full_name, "class": "unread", "status": status, "retry_status": retry_status})
            continue
        body = body_path.read_bytes()
        tree = json.loads(body)
        vs_head = cmp(tree, head)
        vs_old = cmp(tree, old)
        lean = sum(1 for e in tree.get("tree", []) if e.get("path", "").endswith(".lean"))
        if vs_head["identical"]:
            klass = "identical_HEAD"
        elif vs_old["identical"]:
            klass = "identical_8937a8f"
        else:
            klass = "neither"
        class_counts[klass] += 1
        classified.append(full_name)
        row.update(
            {
                "bytes": len(body),
                "md5": hashlib.md5(body).hexdigest(),
                "tree_sha": tree.get("sha", ""),
                "truncated": tree.get("truncated"),
                "entries": len(tree.get("tree", [])),
                "lean": lean,
                "class": klass,
                "identical_HEAD": vs_head["identical"],
                "identical_8937a8f": vs_old["identical"],
                "head_only_fork": vs_head["only_fork"],
                "head_only_openai": vs_head["only_base"],
                "head_blob_mis": vs_head["blob_mis"],
                "head_tree_mis": vs_head["tree_mis"],
                "old_only_fork": vs_old["only_fork"],
                "old_only_openai": vs_old["only_base"],
                "old_blob_mis": vs_old["blob_mis"],
                "old_tree_mis": vs_old["tree_mis"],
                "lean_toolchain_sha": pin_sha(tree, "lean-toolchain"),
            }
        )
        rows.append(row)
        details.append(
            {
                "full_name": full_name,
                "class": klass,
                "tree_sha": tree.get("sha"),
                "truncated": tree.get("truncated"),
                "entries": len(tree.get("tree", [])),
                "lean": lean,
                "lean_toolchain_sha": pin_sha(tree, "lean-toolchain"),
                "bytes": len(body),
                "md5": hashlib.md5(body).hexdigest(),
                "vs_head": {k: vs_head[k] for k in ("identical", "only_fork", "only_base", "blob_mis", "tree_mis")},
                "vs_8937a8f": {k: vs_old[k] for k in ("identical", "only_fork", "only_base", "blob_mis", "tree_mis")},
                "neither_head_only_fork": vs_head["only_fork_paths"][:20] if klass == "neither" else [],
                "neither_head_only_openai": vs_head["only_base_paths"][:20] if klass == "neither" else [],
                "neither_head_blob_mis": vs_head["blob_mis_paths"][:20] if klass == "neither" else [],
                "neither_head_tree_mis": vs_head["tree_mis_paths"][:20] if klass == "neither" else [],
                "neither_old_only_fork": vs_old["only_fork_paths"][:20] if klass == "neither" else [],
                "neither_old_blob_mis": vs_old["blob_mis_paths"][:20] if klass == "neither" else [],
            }
        )

    cols = [
        "full_name",
        "default_branch",
        "fork",
        "parent",
        "orig_status",
        "retry_status",
        "source_body",
        "bytes",
        "md5",
        "tree_sha",
        "truncated",
        "entries",
        "lean",
        "class",
        "identical_HEAD",
        "identical_8937a8f",
        "head_only_fork",
        "head_only_openai",
        "head_blob_mis",
        "head_tree_mis",
        "old_only_fork",
        "old_only_openai",
        "old_blob_mis",
        "old_tree_mis",
        "lean_toolchain_sha",
    ]
    lines = ["\t".join(cols)]
    for row in rows:
        lines.append("\t".join(str(row[c]) for c in cols))
    (RAW / "compare-r8.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")

    unwalked_before = [ln.strip() for ln in UNWALKED_BEFORE.read_text(encoding="utf-8").splitlines() if ln.strip()]
    remaining = [n for n in unwalked_before if n not in set(classified)]
    (RAW / "remaining-unwalked.txt").write_text("\n".join(remaining) + ("\n" if remaining else ""), encoding="utf-8")

    head_vs_old = cmp(head, old)
    summary = {
        "head_bytes": len(head_body),
        "head_md5": hashlib.md5(head_body).hexdigest(),
        "head_sha": head.get("sha"),
        "head_truncated": head.get("truncated"),
        "head_entries": len(head.get("tree", [])),
        "head_lean": sum(1 for e in head.get("tree", []) if e.get("path", "").endswith(".lean")),
        "head_lean_toolchain_sha": pin_sha(head, "lean-toolchain"),
        "old_bytes": len(old_body),
        "old_md5": hashlib.md5(old_body).hexdigest(),
        "old_sha": old.get("sha"),
        "old_truncated": old.get("truncated"),
        "old_entries": len(old.get("tree", [])),
        "old_lean": sum(1 for e in old.get("tree", []) if e.get("path", "").endswith(".lean")),
        "old_lean_toolchain_sha": pin_sha(old, "lean-toolchain"),
        "head_vs_old": {k: head_vs_old[k] for k in ("identical", "only_fork", "only_base", "blob_mis", "tree_mis")},
        "class_counts": class_counts,
        "classified": len(classified),
        "remaining_unwalked": len(remaining),
        "remaining_first": remaining[0] if remaining else "",
        "remaining_last": remaining[-1] if remaining else "",
        "details": details,
    }
    (RAW / "compare-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("class_counts", "classified", "remaining_unwalked", "remaining_first", "remaining_last", "head_vs_old", "head_entries", "old_entries", "head_lean", "old_lean", "head_lean_toolchain_sha", "old_lean_toolchain_sha")}, indent=2))
    for d in details:
        print(f"{d['full_name']}\t{d['class']}\t{d.get('tree_sha','')}\t{d.get('entries','')}\t{d.get('lean','')}\t{d.get('truncated','')}\t{d.get('lean_toolchain_sha','')}\t{d.get('bytes','')}")


if __name__ == "__main__":
    main()
