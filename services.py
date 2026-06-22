import time
from typing import List, Optional

import requests
from requests import RequestException
from settings import settings

from dto import RequestResult, MetricsResult


def fetch_download_metrics(url: str, headers: dict, timeout: int = settings.TIMEOUT) -> Optional[RequestResult]:
	try:
		start_time = time.perf_counter()
		response = requests.get(url, headers=headers, timeout=timeout, stream=False)
		response.raise_for_status()
		end_time = time.perf_counter()

		return RequestResult(
			duration=end_time - start_time,
			size_bytes=len(response.content)
		)
	except RequestException as e:
		print(f"Ошибка при выполнении запроса: {e}")
		return None


def calculate_metrics(results: List[RequestResult], total_planned: int) -> MetricsResult:
	successful_count = len(results)
	if successful_count == 0:
		return MetricsResult(0, total_planned, 0.0, 0.0, 0.0, 0.0, 0.0)

	total_time = sum(r.duration for r in results)
	total_bytes = sum(r.size_bytes for r in results)

	avg_time = total_time / successful_count
	total_megabytes = total_bytes / (1024 * 1024)

	speed_mbytes_sec = total_megabytes / total_time
	speed_mbits_sec = speed_mbytes_sec * 8

	return MetricsResult(
		successful_count=successful_count,
		total_count=total_planned,
		total_megabytes=total_megabytes,
		avg_time=avg_time,
		total_time=total_time,
		speed_mbytes_sec=speed_mbytes_sec,
		speed_mbits_sec=speed_mbits_sec
	)
