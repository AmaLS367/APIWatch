from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class CheckResult:
    url: str
    status_code: int | None
    response_time_ms: float | None
    success: bool
    error: str | None = None
