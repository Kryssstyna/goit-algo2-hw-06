import hashlib

class BloomFilter:
    def __init__(self, size: int, num_hashes: int):
        if size <= 0 or num_hashes <= 0:
            raise ValueError("Size and number of hashes must be positive integers.")
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size

    def _hashes(self, item: str):
        """Генерує num_hashes хешів для елемента item."""
        if not isinstance(item, str):
            raise ValueError("Item must be a string")
        hashes = []
        for i in range(self.num_hashes):
            # Використовуємо hashlib.sha256 + i для генерації різних хешів
            digest = hashlib.sha256((item + str(i)).encode()).hexdigest()
            hash_int = int(digest, 16)
            hashes.append(hash_int % self.size)
        return hashes

    def add(self, item: str):
        """Додає елемент до фільтра Блума."""
        for index in self._hashes(item):
            self.bit_array[index] = 1

    def __contains__(self, item: str):
        """Перевіряє наявність елемента у фільтрі."""
        return all(self.bit_array[index] for index in self._hashes(item))


def check_password_uniqueness(bloom_filter: BloomFilter, passwords: list):
    if not isinstance(passwords, list):
        raise ValueError("Passwords must be provided as a list")
    
    results = {}
    for password in passwords:
        if not isinstance(password, str) or password == "":
            results[password] = "некоректний пароль"
            continue
        if password in bloom_filter:
            results[password] = "вже використаний"
        else:
            results[password] = "унікальний"
            bloom_filter.add(password)  # Додаємо для наступних перевірок
    return results


if __name__ == "__main__":
    # Ініціалізація фільтра Блума
    bloom = BloomFilter(size=1000, num_hashes=3)

    # Додавання існуючих паролів
    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)

    # Перевірка нових паролів
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    # Виведення результатів
    for password, status in results.items():
        print(f"Пароль '{password}' - {status}.")
