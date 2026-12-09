import asyncio
import json

from testme.mcp.server import build_server


def test_single_run_tool():
    server = build_server()
    tools = asyncio.run(server.list_tools())
    assert [tool.name for tool in tools] == ["run"]


def test_run_tool_executes_code_mode():
    server = build_server()
    result = asyncio.run(
        server.call_tool(
            "run",
            {"code": "import testme.api as tm\ntm.emit(tm.help()['sdk'])\n"},
        )
    )
    payload = json.loads(result.content[0].text)
    assert payload["ok"] is True
    assert "translate" in payload["emitted"][0]


def test_run_tool_reports_sandbox_violation():
    server = build_server()
    result = asyncio.run(server.call_tool("run", {"code": "import os\n"}))
    payload = json.loads(result.content[0].text)
    assert payload["ok"] is False
    assert payload["status"] == "sandbox_violation"
