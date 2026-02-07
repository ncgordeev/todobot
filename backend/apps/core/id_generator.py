import threading
import time


class SnowflakeIDGenerator:
    """
    Генаратор уникальных ID по алгоритму Snowflake
    """

    EPOCH = 1704067200000

    WORKER_ID_BITS = 10
    SEQUENCE_BITS = 12

    MAX_WORKER_ID = (1 << WORKER_ID_BITS) - 1
    MAX_SEQUENCE = (1 << SEQUENCE_BITS) - 1

    WORKER_ID_SHIFT = SEQUENCE_BITS
    TIMESTAMP_SHIFT = WORKER_ID_BITS + SEQUENCE_BITS

    def __init__(self, worker_id: int = 0):
        if worker_id < 0 or worker_id > self.MAX_WORKER_ID:
            raise ValueError(f"worker_id должен быть от 0 до {self.MAX_WORKER_ID}, получено : {worker_id}")
        self.worker_id = worker_id
        self.sequence = 0
        self.last_timestamp = -1
        self._lock = threading.Lock()

    def _current_timestamp(self) -> int:
        """Получить текущее время в милисекундах с момента EPOCH"""
        return int(time.time() * 1000) - self.EPOCH

    def _wait_next_millis(self, last_timestamp: int) -> int:
        """Ожидание следующей милисекунды"""
        timestamp = self._current_timestamp()
        while timestamp <= last_timestamp:
            timestamp = self._current_timestamp()
        return timestamp

    def generate_id(self):
        """Генерация уникального ID"""
        with self._lock:
            timestamp = self._current_timestamp()

            if timestamp < self.last_timestamp:
                raise Exception(
                    f"Clock moved backwards. Refusing to generate id for "
                    f"{self.last_timestamp - timestamp} milliseconds"
                )

            if timestamp == self.last_timestamp:
                self.sequence = (self.sequence + 1) & self.MAX_SEQUENCE

                if self.sequence == 0:
                    timestamp = self._wait_next_millis(self.last_timestamp)
            else:
                self.sequence = 0

            self.last_timestamp = timestamp

            snowflake_id = (
                (timestamp << self.TIMESTAMP_SHIFT) | (self.worker_id << self.WORKER_ID_SHIFT) | self.sequence
            )

            return snowflake_id


id_generator = SnowflakeIDGenerator(worker_id=0)


def generate_snowflake_id() -> int:
    """Функция для использования в модели Django"""
    return id_generator.generate_id()
