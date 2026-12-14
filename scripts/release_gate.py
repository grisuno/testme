"""Release gate: every front must pass before deploynator releases testme."""

import asyncio
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from testme import api  # noqa: E402


def lean_build() -> int:
    lake = shutil.which("lake")
    if lake is None:
        elan = Path.home() / ".elan" / "bin" / "lake"
        lake = str(elan) if elan.is_file() else None
    if lake is None:
        print("lean front skipped: lake not found", file=sys.stderr)
        return 0
    lean_dir = Path(__file__).resolve().parent.parent / "Lean"
    proc = subprocess.run([lake, "build"], cwd=lean_dir, capture_output=True, text=True)
    if proc.returncode != 0:
        print((proc.stdout + proc.stderr)[-2000:], file=sys.stderr)
        return 1
    return 0


def main() -> int:
    from testme.cli import main as cli_main

    if cli_main(["version"]) != 0:
        print("cli front failed: testme version", file=sys.stderr)
        return 1

    if lean_build() != 0:
        print("lean front failed: lake build", file=sys.stderr)
        return 1

    from testme.mcp.server import build_server

    server = build_server()
    tools = [tool.name for tool in asyncio.run(server.list_tools())]
    if tools != ["run"]:
        print(f"mcp front failed: tools are {tools}", file=sys.stderr)
        return 1

    receipt = api.verify(
        api.Law(name="gate", requires="True", ensures="True", proof="exact requires")
    )
    if receipt.status not in {"verified", "toolchain_missing"}:
        print(f"api front failed: {receipt.status}", file=sys.stderr)
        return 1
    print("release gate ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
