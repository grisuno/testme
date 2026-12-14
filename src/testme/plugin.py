from __future__ import annotations

import os

import pytest

VERIFY_ENV = "TESTME_VERIFY"


def pytest_addoption(parser: pytest.Parser) -> None:
    group = parser.getgroup("testme")
    group.addoption(
        "--testme",
        action="store_true",
        default=False,
        help="verify @law items with the Lean kernel",
    )
    group.addoption(
        "--testme-report",
        metavar="PATH",
        default=None,
        help="write a JSON receipt report for law verification",
    )


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line("markers", "laws: formal laws collected and verified by testme")
    if config.getoption("--testme"):
        os.environ[VERIFY_ENV] = "1"


def pytest_unconfigure(config: pytest.Config) -> None:
    if config.getoption("--testme"):
        os.environ.pop(VERIFY_ENV, None)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo) -> object:
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


def _verified_law_this_session(session: pytest.Session) -> bool:
    for item in getattr(session, "items", ()):
        if item.get_closest_marker("laws") is None:
            continue
        report = getattr(item, "rep_call", None)
        if report is not None and report.passed:
            return True
    return False


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    if not session.config.getoption("--testme"):
        return
    if int(exitstatus) != 0:
        return
    if not _verified_law_this_session(session):
        return
    from testme import api

    api.mark_tested(session.config.rootpath)


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    if config.getoption("--testme"):
        return
    skip = pytest.mark.skip(reason="law verification disabled; run with --testme")
    for item in items:
        if "laws" in item.keywords:
            item.add_marker(skip)
