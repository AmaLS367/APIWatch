from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class CheckResult:
    url: str
    status_code: int
    response_time_ms: float
    success: bool
