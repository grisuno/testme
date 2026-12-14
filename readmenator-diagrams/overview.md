```mermaid
graph LR
    src_testme___init__["src/testme: __init__"]
    src_testme_cli["src/testme: cli"]
    src_testme_grounding["src/testme/grounding"]
    src_testme_law["src/testme: law"]
    src_testme___init__ -- "calls into" --> src_testme_cli
    src_testme___init__ -- "calls into" --> src_testme_grounding
    src_testme_cli -- "calls into" --> src_testme___init__
    src_testme_grounding -- "calls into" --> src_testme___init__
    src_testme_grounding -- "calls into" --> src_testme_cli
    src_testme_law -- "calls into" --> src_testme___init__
    src_testme_law -- "calls into" --> src_testme_cli
    click src_testme___init__ href "./src_testme___init__.md" "Details"
    click src_testme_cli href "./src_testme_cli.md" "Details"
    click src_testme_grounding href "./src_testme_grounding.md" "Details"
```

## Details

Static architecture map of 44 files (py) in 4 components: src/testme: __init__, src/testme: cli, src/testme/grounding, src/testme: law. Structure is extracted statically without LLM calls; component prose may be enriched locally.

### src/testme: __init__ (1)

src/testme: __init__ groups 12 files (py) around TestmeError, __init__, to_json, Location, to_json. translate_c: Parse pure C source into the same TIR as Python, or reject it.

**Related Classes/Methods**:

- <a href="../src/testme/api.py">src/testme/api.py::TestmeError</a>
- <a href="../src/testme/api.py#L42-L47">src/testme/api.py::__init__</a>
- <a href="../src/testme/api.py#L48-L55">src/testme/api.py::to_json</a>
- <a href="../src/testme/api.py#L56-L60">src/testme/api.py::Location</a>
- <a href="../src/testme/api.py#L61-L65">src/testme/api.py::to_json</a>
- <a href="../src/testme/api.py#L66-L71">src/testme/api.py::Diagnostic</a>
- <a href="../src/testme/api.py#L72-L81">src/testme/api.py::to_json</a>
- <a href="../src/testme/api.py#L82-L88">src/testme/api.py::Law</a>

### src/testme: cli (2)

src/testme: cli groups 10 files (py) around RunResult, to_json, preflight, add, _environment. Release gate: every front must pass before deploynator releases testme.

**Related Classes/Methods**:

- <a href="../src/testme/sandbox.py#L119-L127">src/testme/sandbox.py::RunResult</a>
- <a href="../src/testme/sandbox.py#L128-L139">src/testme/sandbox.py::to_json</a>
- <a href="../src/testme/sandbox.py#L140-L153">src/testme/sandbox.py::preflight</a>
- <a href="../src/testme/sandbox.py#L154-L192">src/testme/sandbox.py::add</a>
- <a href="../src/testme/sandbox.py#L193-L207">src/testme/sandbox.py::_environment</a>
- <a href="../src/testme/sandbox.py">src/testme/sandbox.py::_limits</a>
- <a href="../src/testme/sandbox.py#L209-L220">src/testme/sandbox.py::apply</a>
- <a href="../src/testme/sandbox.py#L221-L228">src/testme/sandbox.py::_decode</a>

### src/testme/grounding (3)

src/testme/grounding groups 7 files (py) around KernelResult, to_json, exit_code, find_lake, lean_project_dir. Run generated Lean through the kernel and audit the axioms it used.

**Related Classes/Methods**:

- <a href="../src/testme/kernel.py#L48-L55">src/testme/kernel.py::KernelResult</a>
- <a href="../src/testme/kernel.py#L56-L65">src/testme/kernel.py::to_json</a>
- <a href="../src/testme/kernel.py#L66-L69">src/testme/kernel.py::exit_code</a>
- <a href="../src/testme/kernel.py#L70-L77">src/testme/kernel.py::find_lake</a>
- <a href="../src/testme/kernel.py#L78-L91">src/testme/kernel.py::lean_project_dir</a>
- <a href="../src/testme/kernel.py#L92-L103">src/testme/kernel.py::parse_axioms</a>
- <a href="../src/testme/kernel.py#L104-L112">src/testme/kernel.py::_with_strict_options</a>
- <a href="../src/testme/kernel.py#L113-L130">src/testme/kernel.py::_parse_errors</a>

### src/testme: law (4)

src/testme: law groups 3 files (py) around Law, to_api, law, decorate, wrapper.

**Related Classes/Methods**:

- <a href="../src/testme/law.py#L17-L23">src/testme/law.py::Law</a>
- <a href="../src/testme/law.py#L24-L33">src/testme/law.py::to_api</a>
- <a href="../src/testme/law.py">src/testme/law.py::law</a>
- <a href="../src/testme/law.py#L35-L44">src/testme/law.py::decorate</a>
- <a href="../src/testme/law.py#L45-L76">src/testme/law.py::wrapper</a>
- <a href="../tests/test_plugin.py#L7-L10">tests/test_plugin.py::sample_law</a>
- <a href="../tests/test_plugin.py#L11-L18">tests/test_plugin.py::test_metadata</a>
- <a href="../tests/test_plugin.py#L19-L24">tests/test_plugin.py::test_skips_without_verify</a>
