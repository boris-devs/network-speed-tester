from dataclasses import dataclass


@dataclass(frozen=True)
class RequestResult:
	duration: float
	size_bytes: int


@dataclass(frozen=True)
class MetricsResult:
	successful_count: int
	total_count: int
	total_megabytes: float
	avg_time: float
	total_time: float
	speed_mbytes_sec: float
	speed_mbits_sec: float
