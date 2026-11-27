#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
configure_brand.py — One-command Personal IP replacement across `zhuque-microscope`.

Usage:
  python3 scripts/configure_brand.py \
      --github-user "your_github_id" \
      --author-name "你的个人IP名字" \
      --x-handle "@your_x_handle"
"""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "brand.config.json"
TARGET_EXTENSIONS = {".md", ".txt", ".py", ".toml", ".svg", ".json"}


def main() -> None:
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))

    parser = argparse.ArgumentParser(description="Configure Personal IP across zhuque-microscope")
    parser.add_argument("--github-user", default=None, help="GitHub username")
    parser.add_argument("--author-name", default=None, help="Personal IP / author name")
    parser.add_argument("--x-handle", default=None, help="X (Twitter) handle, e.g. @yourname")
    args = parser.parse_args()

    old_cfg = dict(cfg)
    if args.github_user:
        cfg["github_user"] = args.github_user.strip()
    if args.author_name:
        cfg["author_name"] = args.author_name.strip()
    if args.x_handle:
        h = args.x_handle.strip()
        cfg["x_handle"] = h if h.startswith("@") else f"@{h}"

    replacements = [
        (old_cfg["github_user"], cfg["github_user"]),
        ("YOUR_GITHUB_ID", cfg["github_user"]),
        (old_cfg["author_name"], cfg["author_name"]),
        ("YOUR_PERSONAL_IP_NAME", cfg["author_name"]),
        (old_cfg["x_handle"], cfg["x_handle"]),
        ("@YOUR_X_HANDLE", cfg["x_handle"]),
    ]

    CONFIG_PATH.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    touched = 0
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix not in TARGET_EXTENSIONS:
            continue
        if p.name in ("configure_brand.py", "brand.config.json"):
            continue
        raw = p.read_text(encoding="utf-8")
        updated = raw
        for src, dst in replacements:
            if src and src != dst:
                updated = updated.replace(src, dst)
        if updated != raw:
            p.write_text(updated, encoding="utf-8")
            touched += 1

    print(f"✅ Updated {touched} files with Personal IP config:")
    print(json.dumps(cfg, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
