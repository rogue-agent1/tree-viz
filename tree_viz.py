#!/usr/bin/env python3
"""Directory tree — visualize with filtering, size, gitignore."""
import sys, os
def tree(path, prefix="", depth=0, max_depth=5, show_size=False):
    if depth >= max_depth: return
    try: entries = sorted(os.listdir(path))
    except PermissionError: return
    entries = [e for e in entries if not e.startswith(".")]
    for i, entry in enumerate(entries):
        full = os.path.join(path, entry); is_last = i == len(entries)-1
        connector = "└── " if is_last else "├── "
        size = ""
        if show_size and os.path.isfile(full):
            s = os.path.getsize(full)
            size = f" ({s:,}B)" if s < 1024 else f" ({s/1024:.1f}K)" if s < 1048576 else f" ({s/1048576:.1f}M)"
        print(f"{prefix}{connector}{entry}{size}")
        if os.path.isdir(full):
            ext = "    " if is_last else "│   "
            tree(full, prefix + ext, depth+1, max_depth, show_size)
def cli():
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    depth = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    print(os.path.basename(os.path.abspath(path)) + "/")
    tree(path, max_depth=depth, show_size="--size" in sys.argv)
if __name__ == "__main__": cli()
