```mermaid
graph LR
    src_testme_grounding["src/testme/grounding"]
    src_testme_cli["src/testme: cli"]
    src_testme_mcp["src/testme/mcp"]
    src_testme_law["src/testme: law"]
    src_testme_grounding -- "calls into" --> src_testme_cli
    src_testme_grounding -- "calls into" --> src_testme_mcp
    src_testme_cli -- "calls into" --> src_testme_grounding
    src_testme_cli -- "calls into" --> src_testme_mcp
    src_testme_mcp -- "calls into" --> src_testme_cli
    src_testme_law -- "calls into" --> src_testme_grounding
    src_testme_law -- "calls into" --> src_testme_mcp
    click src_testme_grounding href "./src_testme_grounding.md" "Details"
```

## Details

Static architecture map of 27 files (py) in 4 components: src/testme/grounding, src/testme: cli, src/testme/mcp, src/testme: law. Structure is extracted statically without LLM calls; component prose may be enriched locally.

### src/testme/grounding (1)

src/testme/grounding groups 6 files (py) around TestmeError, __init__, to_json, Location, to_json.

**Related Classes/Methods**:

- <a href="../src/testme/api.py">src/testme/api.py::TestmeError</a>
- <a href="../src/testme/api.py#L36-L41">src/testme/api.py::__init__</a>
- <a href="../src/testme/api.py#L42-L49">src/testme/api.py::to_json</a>
- <a href="../src/testme/api.py#L50-L54">src/testme/api.py::Location</a>
- <a href="../src/testme/api.py#L55-L59">src/testme/api.py::to_json</a>
- <a href="../src/testme/api.py#L60-L65">src/testme/api.py::Diagnostic</a>
- <a href="../src/testme/api.py#L66-L75">src/testme/api.py::to_json</a>
- <a href="../src/testme/api.py#L76-L81">src/testme/api.py::Law</a>

### src/testme: cli (2)

src/testme: cli groups 5 files (py) around RunResult, to_json, preflight, add, _environment.

**Related Classes/Methods**:

- <a href="../src/testme/sandbox.py#L80-L88">src/testme/sandbox.py::RunResult</a>
- <a href="../src/testme/sandbox.py#L89-L100">src/testme/sandbox.py::to_json</a>
- <a href="../src/testme/sandbox.py#L101-L114">src/testme/sandbox.py::preflight</a>
- <a href="../src/testme/sandbox.py#L115-L146">src/testme/sandbox.py::add</a>
- <a href="../src/testme/sandbox.py#L147-L161">src/testme/sandbox.py::_environment</a>
- <a href="../src/testme/sandbox.py">src/testme/sandbox.py::_limits</a>
- <a href="../src/testme/sandbox.py#L163-L174">src/testme/sandbox.py::apply</a>
- <a href="../src/testme/sandbox.py#L175-L182">src/testme/sandbox.py::_decode</a>

### src/testme/mcp (3)

src/testme/mcp groups 4 files (py) around build_server, run, main, nfc, _normalize.

**Related Classes/Methods**:

- <a href="../src/testme/mcp/server.py#L10-L27">src/testme/mcp/server.py::build_server</a>
- <a href="../src/testme/mcp/server.py#L28-L34">src/testme/mcp/server.py::run</a>
- <a href="../src/testme/mcp/server.py#L35-L40">src/testme/mcp/server.py::main</a>
- <a href="../src/testme/determinism.py#L13-L16">src/testme/determinism.py::nfc</a>
- <a href="../src/testme/determinism.py#L17-L26">src/testme/determinism.py::_normalize</a>
- <a href="../src/testme/determinism.py#L27-L36">src/testme/determinism.py::canonical_json</a>
- <a href="../src/testme/determinism.py#L37-L40">src/testme/determinism.py::canonical_bytes</a>
- <a href="../src/testme/determinism.py#L41-L44">src/testme/determinism.py::sha256_text</a>

### src/testme: law (4)

src/testme: law groups 3 files (py) around Law, to_api, law, decorate, wrapper.

**Related Classes/Methods**:

- <a href="../src/testme/law.py#L17-L23">src/testme/law.py::Law</a>
- <a href="../src/testme/law.py#L24-L32">src/testme/law.py::to_api</a>
- <a href="../src/testme/law.py">src/testme/law.py::law</a>
- <a href="../src/testme/law.py#L34-L43">src/testme/law.py::decorate</a>
- <a href="../src/testme/law.py#L44-L71">src/testme/law.py::wrapper</a>
- <a href="../tests/test_plugin.py#L7-L10">tests/test_plugin.py::sample_law</a>
- <a href="../tests/test_plugin.py#L11-L18">tests/test_plugin.py::test_metadata</a>
- <a href="../tests/test_plugin.py#L19-L24">tests/test_plugin.py::test_skips_without_verify</a>
