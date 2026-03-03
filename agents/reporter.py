from __future__ import annotations
from core.config import ReportingConfig
from core.reporting import StubIncidentReporter, IncidentReporter


def build_reporter(cfg: ReportingConfig) -> IncidentReporter:
    # I'm just returning a stub for now.  Once I have API keys I can plug
    # in a real provider (OpenAI, Azure, etc.) without changing the caller.
    return StubIncidentReporter()