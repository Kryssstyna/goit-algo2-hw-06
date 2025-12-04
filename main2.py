

import time
import re
import hyperloglog

# Функція для завантаження IP-адрес з лог-файлу
def load_ip_addresses(file_path: str):
    ip_pattern = re.compile(r"(\d{1,3}\.){3}\d{1,3}")
    ips = []
    try:
        with open(file_path, "r") as f:
            for line in f:
                match = ip_pattern.search(line)
                if match:
                    ips.append(match.group())
    except FileNotFoundError:
        print(f"Файл {file_path} не знайдено.")
    return ips

# Точний підрахунок унікальних IP
def exact_count_unique(ips: list):
    start_time = time.time()
    unique_ips = set(ips)
    elapsed = time.time() - start_time
    return len(unique_ips), elapsed

# Наближений підрахунок унікальних IP за допомогою HyperLogLog
def hyperloglog_count_unique(ips: list, error_rate=0.01):
    hll = hyperloglog.HyperLogLog(error_rate)
    start_time = time.time()
    for ip in ips:
        hll.add(ip)
    elapsed = time.time() - start_time
    return len(hll), elapsed

if __name__ == "__main__":
    file_path = "lms-stage-access.log"
    ips = load_ip_addresses(file_path)
    print(f"Завантажено {len(ips)} IP-адрес.")

    # Точний підрахунок
    exact_count, exact_time = exact_count_unique(ips)

    # HyperLogLog
    hll_count, hll_time = hyperloglog_count_unique(ips)

    # Виведення результатів у вигляді таблиці
    print("\nРезультати порівняння:")
    print(f"{'':25} {'Точний підрахунок':>15} {'HyperLogLog':>15}")
    print(f"{'Унікальні елементи':25} {exact_count:15} {hll_count:15}")
    print(f"{'Час виконання (сек.)':25} {exact_time:15.4f} {hll_time:15.4f}")
