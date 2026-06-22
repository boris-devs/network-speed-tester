import argparse
from dto import MetricsResult
from services import fetch_download_metrics, calculate_metrics
from settings import settings


def print_summary(metrics: MetricsResult):
	if metrics.successful_count == 0:
		print("\n[Ошибка] Не удалось выполнить ни одного успешного запроса.")
		return

	print("\n" + "=" * 40)
	print("ИТОГОВЫЕ РЕЗУЛЬТАТЫ")
	print("=" * 40)
	print(f"Успешных запросов:     {metrics.successful_count}/{metrics.total_count}")
	print(f"Всего скачано данных:  {metrics.total_megabytes:.2f} МБ")
	print(f"Среднее время запроса: {metrics.avg_time:.3f} сек")
	print(f"Суммарное время теста: {metrics.total_time:.3f} сек")
	print("-" * 40)
	print(f"Скорость интернета:    {metrics.speed_mbytes_sec:.2f} МБ/с")
	print(f"Скорость интернета:    {metrics.speed_mbits_sec:.2f} Мбит/с")
	print("=" * 40)


def run_speed_test(url: str, num_requests: int):
	print(f"Запуск тестирования скорости...")
	print(f"Целевой URL: {url}")
	print(f"Количество последовательных запросов: {num_requests}\n")

	raw_results = []
	for i in range(1, num_requests + 1):
		result = fetch_download_metrics(url, settings.HEADERS)
		if result:
			raw_results.append(result)
			print(
				f"Запрос #{i}: Успешно | Время: {result.duration:.3f} сек | Размер: {result.size_bytes / (1024 * 1024):.2f} МБ")
		else:
			print(f"Запрос #{i}: Пропущен из-за ошибки")

	metrics = calculate_metrics(raw_results, num_requests)
	print_summary(metrics)


if __name__ == "__main__":
	parser = argparse.ArgumentParser(description="Скрипт для замера скорости интернета.")
	parser.add_argument(
		"--url",
		type=str,
		default=settings.DEFAULT_URL,
		help="URL тяжелого файла/картинки для скачивания"
	)
	parser.add_argument(
		"--count",
		type=int,
		default=10,
		help="Количество последовательных запросов (по умолчанию 10)"
	)

	args = parser.parse_args()
	run_speed_test(url=args.url, num_requests=args.count)
