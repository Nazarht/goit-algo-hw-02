from __future__ import annotations

import time
from dataclasses import dataclass, field
from queue import Queue
from typing import Optional
from itertools import count


@dataclass
class ServiceRequest:
    request_id: int
    created_at: float = field(default_factory=time.time)


class ServiceCenter:
    def __init__(self) -> None:
        self._queue: Queue[ServiceRequest] = Queue()
        self._id_counter = count(start=1)

    def generate_request(self) -> ServiceRequest:
        request = ServiceRequest(
            request_id=next(self._id_counter),
        )
        self._queue.put(request)
        return request

    def process_request(self) -> Optional[ServiceRequest]:
        if self._queue.empty():
            print("Черга порожня — немає заявок для обробки.")
            return None
        request: ServiceRequest = self._queue.get()
        # Імітація обробки
        print(
            f"Обробка заявки #{request.request_id} "
            f"(створена: {time.strftime('%H:%M:%S', time.localtime(request.created_at))})"
        )
        return request

    def queue_size(self) -> int:
        return self._queue.qsize()


def main() -> None:
    center = ServiceCenter()
    print("Симуляція сервісного центру (Черга заявок).")
    print("На кожному кроці: генеруємо одну заявку та обробляємо одну заявку.")
    print(
        f"Команди: Enter — крок; g — згенерувати заявку; p — обробити заявку; q — вихід.\n"
    )

    while True:
        command = (
            input("\nНатисніть Enter для наступного кроку або введіть команду (gN/pN/q): ")
            .strip()
            .lower()
        )
        if command == "q":
            print("Вихід із програми.")
            break

        if command.startswith("g"):
            extra = int(command[1:]) if len(command) > 1 else 1

            for _ in range(extra):
                center.generate_request()
            print(f"Створено {extra} заявок. Розмір черги: {center.queue_size()}")

        if command.startswith("p"):
            extra = int(command[1:]) if len(command) > 1 else 1
            
            for _ in range(extra):
                center.process_request()
            print(f"Оброблено {extra} заявок. Розмір черги: {center.queue_size()}")

if __name__ == "__main__":
    main()
