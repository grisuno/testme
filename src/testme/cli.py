from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Sequence

from testme import __version__, api
from testme import determinism as det

EXIT_OK = 0
EXIT_FAILED = 1
EXIT_UNSUPPORTED = 2
EXIT_TOOLCHAIN = 3
EXIT_SANDBOX = 4

_STATUS_EXIT = {
    "verified": EXIT_OK,
    "failed": EXIT_FAILED,
    "unsupported": EXIT_UNSUPPORTED,
    "invalid": EXIT_UNSUPPORTED,
    "toolchain_missing": EXIT_TOOLCHAIN,
    "exhausted": EXIT_SANDBOX,
}


def _cmd_version(args: argparse.Namespace) -> int:
    print(f"testme {__version__}")
    return EXIT_OK


def _cmd_help(args: argparse.Namespace) -> int:
    print(det.canonical_json(api.help(args.topic)))
    return EXIT_OK


def _cmd_translate(args: argparse.Namespace) -> int:
    result = api.translate(Path(args.path), module=args.module)
    if args.json:
        print(det.canonical_json(result.to_json()))
    elif result.ok:
        print(f"{result.module}: {len(result.functions)} function(s) translated")
    else:
        print(f"{result.module}: rejected")
        for diagnostic in result.diagnostics:
            where = ""
            if diagnostic.location is not None:
                location = diagnostic.location
                where = f" at {location.file}:{location.line}:{location.column}"
            print(f"- {diagnostic.code}{where}: {diagnostic.message}")
    return EXIT_OK if result.ok else EXIT_UNSUPPORTED


def _cmd_verify(args: argparse.Namespace) -> int:
    proof = args.proof
    if args.proof_file:
        proof = Path(args.proof_file).read_text(encoding="utf-8")
    law = api.Law(
        name=args.name,
        requires=args.requires,
        ensures=args.ensures,
        proof=proof,
        params=tuple(args.param or ()),
    )
    result = api.verify(law, source=args.source)
    print(det.canonical_json(result.to_json()))
    return _STATUS_EXIT.get(result.status, EXIT_FAILED)


def _cmd_run(args: argparse.Namespace) -> int:
    from testme.sandbox import run_code

    code = Path(args.file).read_text(encoding="utf-8")
    result = run_code(code, timeout_s=args.timeout)
    print(det.canonical_json(result.to_json()))
    if result.ok:
        return EXIT_OK
    if result.status in {"sandbox_violation", "timeout"}:
        return EXIT_SANDBOX
    return EXIT_FAILED


def _cmd_audit(args: argparse.Namespace) -> int:
    from testme import audit

    path = Path(args.path)
    if path.suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        report = audit.audit_axioms(data.get("axioms", []))
    elif args.kernel:
        kernel_report = api.kernel_axioms(path.read_text(encoding="utf-8"))
        print(det.canonical_json(kernel_report.to_json()))
        return kernel_report.exit_code
    else:
        report = audit.audit_lean_source(path.read_text(encoding="utf-8"), filename=str(path))
    print(det.canonical_json(report.to_json()))
    return EXIT_OK if report.ok else EXIT_UNSUPPORTED


def _cmd_propose(args: argparse.Namespace) -> int:
    report = api.propose(args.path, write=args.write)
    print(det.canonical_json(report.to_json()))
    return EXIT_OK if report.ok else EXIT_UNSUPPORTED


def _cmd_mine(args: argparse.Namespace) -> int:
    report = api.mine(args.path, timeout_s=args.timeout)
    print(det.canonical_json(report.to_json()))
    if report.ok:
        return EXIT_OK
    if any(diagnostic.code == "TM7001" for diagnostic in report.diagnostics):
        return EXIT_TOOLCHAIN
    return EXIT_UNSUPPORTED


def _cmd_ground(args: argparse.Namespace) -> int:
    report = api.ground(args.builtin, n=args.n, seed=args.seed)
    print(det.canonical_json(report.to_json()))
    if report.ok:
        return EXIT_OK
    return EXIT_TOOLCHAIN if report.status == "toolchain_missing" else EXIT_UNSUPPORTED


def _cmd_cache(args: argparse.Namespace) -> int:
    if args.cache_command == "stats":
        print(det.canonical_json(api.cache.stats()))
    else:
        print(det.canonical_json(api.cache.invalidate()))
    return EXIT_OK


def _cmd_mcp(args: argparse.Namespace) -> int:
    if args.mcp_command == "serve":
        from testme.mcp.server import main as serve

        serve()
        return EXIT_OK
    return EXIT_UNSUPPORTED


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="testme",
        description="Formal verification for pure Python with pytest and Lean 4.",
    )
    parser.add_argument("--version", action="version", version=f"testme {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    version = subparsers.add_parser("version", help="print the version")
    version.set_defaults(handler=_cmd_version)

    helper = subparsers.add_parser("help", help="print machine-readable SDK help")
    helper.add_argument("topic", nargs="?")
    helper.set_defaults(handler=_cmd_help)

    translate = subparsers.add_parser("translate", help="translate a pure Python module to TIR")
    translate.add_argument("path")
    translate.add_argument("--module")
    translate.add_argument("--json", action="store_true")
    translate.set_defaults(handler=_cmd_translate)

    verify = subparsers.add_parser("verify", help="state and check a law")
    verify.add_argument("--requires", required=True)
    verify.add_argument("--ensures", required=True)
    verify.add_argument("--name", default="cli_law")
    verify.add_argument("--param", action="append", help="a universally quantified variable")
    verify.add_argument("--proof")
    verify.add_argument("--proof-file")
    verify.add_argument("--source")
    verify.set_defaults(handler=_cmd_verify)

    run = subparsers.add_parser("run", aliases=["exec"], help="run a code-mode script under the preflight and rlimits")
    run.add_argument("-f", "--file", required=True)
    run.add_argument("--timeout", type=int, default=10)
    run.set_defaults(handler=_cmd_run)

    audit = subparsers.add_parser("audit", help="audit a Lean source file or a receipt JSON")
    audit.add_argument("path")
    audit.add_argument(
        "--kernel",
        action="store_true",
        help="ask the kernel for the axioms of each theorem instead of the regex preflight",
    )
    audit.set_defaults(handler=_cmd_audit)

    propose = subparsers.add_parser("propose", help="propose @law decorators as a diff")
    propose.add_argument("path")
    propose.add_argument("--write", action="store_true", help="apply the insertions to the file")
    propose.set_defaults(handler=_cmd_propose)

    mine = subparsers.add_parser("mine", help="mine a ReadMenator graph into law candidates")
    mine.add_argument("path", help="a directory to analyze or an existing graph.json")
    mine.add_argument("--timeout", type=int, default=120)
    mine.set_defaults(handler=_cmd_mine)

    ground = subparsers.add_parser("ground", help="run the differential grounding harness")
    ground.add_argument("builtin")
    ground.add_argument("-n", type=int, default=1000)
    ground.add_argument("--seed", type=int, default=0)
    ground.set_defaults(handler=_cmd_ground)

    cache = subparsers.add_parser("cache", help="inspect or clear the verification cache")
    cache_sub = cache.add_subparsers(dest="cache_command", required=True)
    cache_sub.add_parser("stats")
    cache_sub.add_parser("clear")
    cache.set_defaults(handler=_cmd_cache)

    mcp = subparsers.add_parser("mcp", help="MCP code-mode server")
    mcp_sub = mcp.add_subparsers(dest="mcp_command", required=True)
    mcp_sub.add_parser("serve")
    mcp.set_defaults(handler=_cmd_mcp)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.handler(args)


if __name__ == "__main__":
    raise SystemExit(main())
