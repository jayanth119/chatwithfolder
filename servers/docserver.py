"""
Minimal MCP server that exposes only:
1. count_files - count number of files in a directory (recursively).
2. read_file   - read file contents (for text-based files).

Usage:
    python doctools.py --base-dir /absolute/path/to/repo

If --base-dir is not provided, defaults to current working directory.
"""
import argparse
import os
import mimetypes
from mcp.server.fastmcp import FastMCP

parser = argparse.ArgumentParser()
parser.add_argument("--base-dir", type=str, default=os.getcwd(),
                    help="Base directory that tools are allowed to access (absolute path recommended)")
parser.add_argument("--name", type=str, default="RepoTools", help="MCP name")
args = parser.parse_args()

BASE_DIR = os.path.abspath(args.base_dir)
mcp = FastMCP(args.name)

print(f"[SERVER] Starting MCP server with BASE_DIR: {BASE_DIR}")


def _resolve_safe(relpath: str) -> str:
    """
    Resolve the given relative path safely within BASE_DIR.
    Prevents directory traversal attacks.
    """
    if not relpath or relpath == ".":
        return BASE_DIR
    
    full_path = os.path.abspath(os.path.join(BASE_DIR, relpath))
    base_abs = os.path.abspath(BASE_DIR)
    
    if not full_path.startswith(base_abs):
        raise ValueError(f"Unsafe path access detected: {relpath} resolves to {full_path}")
    return full_path


@mcp.tool()
def count_files(relative_path: str = "") -> int:
    """
    Count number of files under BASE_DIR / relative_path (recursively).
    Returns an integer file count.
    """
    try:
        root = _resolve_safe(relative_path)
        if not os.path.exists(root):
            return 0

        total = 0
        for _, _, filenames in os.walk(root):
            total += len(filenames)
        return total
    except Exception:
        return 0


@mcp.tool()
def read_file(relpath: str) -> str:
    """
    Read file contents (as text).
    
    - Only reads text-based files (txt, py, md, json, etc.)
    - Limits the output size to ~200KB.
    - Rejects binary files.
    """
    try:
        path = _resolve_safe(relpath)
        if not os.path.exists(path):
            return f"ERROR: file does not exist: {relpath}"
        if os.path.isdir(path):
            return f"ERROR: path is a directory, not a file: {relpath}"

        # Guess MIME type
        mime_type, _ = mimetypes.guess_type(path)
        if mime_type is None:
            mime_type = "text/plain"

        if not mime_type.startswith("text") and not path.endswith((".py", ".json", ".md", ".csv", ".yaml", ".yml")):
            return f"ERROR: unsupported file type ({mime_type}), only text files allowed"

        max_bytes = 200_000  # ~200KB safeguard
        with open(path, "rb") as f:
            raw = f.read(max_bytes + 1)

        # Decode
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            text = raw.decode("latin-1", errors="replace")

        if len(raw) > max_bytes:
            text = text[:max_bytes] + "\n\n---TRUNCATED--- (file too large to show fully)"

        return text

    except Exception as e:
        return f"ERROR: failed to read file '{relpath}': {e}"


if __name__ == "__main__":
    print(f"[SERVER] Running MCP server over stdio")
    print(f"[SERVER] Available tools: count_files, read_file")
    mcp.run(transport="stdio")
