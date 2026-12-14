from __future__ import annotations

from typing import Any

from testme import __version__
from testme.determinism import canonical_json
from testme.sandbox import run_code


def build_server() -> Any:
    from mcp.server.mcpserver import MCPServer

    server = MCPServer(
        name="testme",
        version=__version__,
        instructions=(
            "Code mode: write Python against the testme SDK "
            "(import testme.api as tm) and call tm.emit(value)."
        ),
    )

    @server.tool(
        description=(
            "Run Python code against the testme SDK under a preflight plus rlimits "
            "(not a security sandbox). "
            "Import testme.api as tm and call tm.emit(value) to return canonical JSON."
        )
    )
    def run(code: str, timeout_s: int = 10) -> str:
        result = run_code(code, timeout_s=timeout_s)
        return canonical_json(result.to_json())

    return server


def main() -> None:
    build_server().run(transport="stdio")


if __name__ == "__main__":
    main()
