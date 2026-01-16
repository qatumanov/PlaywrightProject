import datetime
import os
from typing import Optional, List, Set
from dataclasses import dataclass, field


@dataclass
class NetworkLog:
    """Структура для хранения информации о сетевом запросе/ответе"""
    timestamp: str
    method: str
    url: str
    request_type: str
    status: Optional[int] = None
    post_data: Optional[str] = None


class NetworkLogger:
    """
    Класс для логирования сетевых запросов и ответов.
    Реализует паттерн наблюдателя для Playwright page.on events.
    """

    IGNORED_EXTENSIONS: Set[str] = {
        '.css', '.js', '.png', '.jpg', '.jpeg', '.gif', '.svg',
        '.woff', '.woff2', '.ttf', '.ico', '.webp'
    }

    def __init__(self, enabled: bool = True, log_static: bool = False):
        """
        Args:
            enabled: Включить/выключить логирование
            log_static: Логировать статические файлы (css, js, изображения)
        """
        self._enabled = enabled
        self._log_static = log_static
        self._logs: List[NetworkLog] = []

    def _should_log(self, url: str) -> bool:
        """Проверяет, нужно ли логировать данный URL"""
        if not self._enabled:
            return False
        if self._log_static:
            return True
        return not any(url.lower().endswith(ext) for ext in self.IGNORED_EXTENSIONS)

    def _get_timestamp(self) -> str:
        """Возвращает текущую временную метку"""
        return datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]

    def log_request(self, request) -> None:
        """
        Callback для события page.on('request').
        Используется как: page.on('request', network_logger.log_request)
        """
        if not self._should_log(request.url):
            return
        post_data = None
        try:
            post_data = request.post_data
            if post_data and len(post_data) > 500:
                post_data = post_data[:500] + "... [truncated]"
        except Exception:
            pass
        log_entry = NetworkLog(
            timestamp=self._get_timestamp(),
            method=request.method,
            url=request.url,
            request_type='REQUEST',
            post_data=post_data)
        self._logs.append(log_entry)

    def log_response(self, response) -> None:
        """
        Callback для события page.on('response').
        Используется как: page.on('response', network_logger.log_response)
        """
        if not self._should_log(response.url):
            return

        log_entry = NetworkLog(
            timestamp=self._get_timestamp(),
            method=response.request.method,
            url=response.url,
            request_type='RESPONSE',
            status=response.status)
        self._logs.append(log_entry)

    def get_logs(self) -> List[NetworkLog]:
        """Возвращает все записи логов"""
        return self._logs.copy()

    def get_failed_responses(self) -> List[NetworkLog]:
        """Возвращает только неудачные ответы (status >= 400)"""
        return [log for log in self._logs
                if log.request_type == 'RESPONSE' and log.status and log.status >= 400]

    def format_logs(self) -> str:
        """Форматирует логи в читаемую строку"""
        if not self._logs:
            return "No network activity logged.\n"

        lines = ["=" * 60, "NETWORK TRAFFIC LOG", "=" * 60]

        for log in self._logs:
            if log.request_type == 'REQUEST':
                line = f"[{log.timestamp}] ➡️  {log.method} {log.url}"
                if log.post_data:
                    line += f"\n    Body: {log.post_data}"
            else:
                status_icon = "✅" if log.status and log.status < 400 else "❌"
                line = f"[{log.timestamp}] ⬅️  {status_icon} {log.status} {log.url}"
            lines.append(line)

        lines.append("=" * 60)
        return "\n".join(lines) + "\n"

    def clear(self) -> None:
        """Очищает накопленные логи"""
        self._logs.clear()


class Logger:
    """Основной класс логгера для тестов"""
    PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    LOGS_DIR = os.path.join(PROJECT_ROOT, "logs")
    if not os.path.exists(LOGS_DIR):
        os.makedirs(LOGS_DIR)
    file_name = os.path.join(LOGS_DIR, f"log_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")

    @classmethod
    def write_log_to_file(cls, data: str) -> None:
        """Записывает данные в лог-файл"""
        with open(cls.file_name, 'a', encoding='utf-8') as logger_file:
            logger_file.write(data)

    @classmethod
    def add_start_step(cls, method: str) -> None:
        """Логирует начало шага теста"""
        test_name = os.environ.get('PYTEST_CURRENT_TEST')

        data_to_add = f"\n-----\n"
        data_to_add += f"Test: {test_name}\n"
        data_to_add += f"Start time: {str(datetime.datetime.now())}\n"
        data_to_add += f"Start name method: {method}\n"
        data_to_add += "\n"

        cls.write_log_to_file(data_to_add)

    @classmethod
    def add_end_step(cls, url: str, method: str) -> None:
        """Логирует окончание шага теста"""
        data_to_add = f"End time: {str(datetime.datetime.now())}\n"
        data_to_add += f"End name method: {method}\n"
        data_to_add += f"URL: {url}\n"
        data_to_add += f"\n-----\n"

        cls.write_log_to_file(data_to_add)

    @classmethod
    def add_network_logs(cls, network_logger: NetworkLogger) -> None:
        """Добавляет сетевые логи в файл"""
        cls.write_log_to_file("\n" + network_logger.format_logs())

    @classmethod
    def add_failed_requests_summary(cls, network_logger: NetworkLogger) -> None:
        """Добавляет сводку по неудачным запросам"""
        failed = network_logger.get_failed_responses()
        if failed:
            data = "\n⚠️  FAILED REQUESTS SUMMARY:\n"
            for log in failed:
                data += f"  ❌ {log.status} {log.method} {log.url}\n"
            cls.write_log_to_file(data)
