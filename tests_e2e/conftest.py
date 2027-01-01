"""Фикстуры для браузерных (e2e) тестов виджетов-калькуляторов.

Эти тесты лежат ОТДЕЛЬНО от ``tests/`` (там ``testpaths=["tests"]``), поэтому
обычный ``pytest -q`` их не собирает. Запуск:

    pip install -e ".[dev,e2e]" && python -m playwright install chromium
    pytest tests_e2e/

Идея: собрать сайт (``mkdocs build``) во временную папку, отдать её http-сервером и
проверить браузером, что JS-математика виджетов совпадает с каноном из
``tools/`` (``margin_required`` / ``project_growth``). Виджеты используют
inline-JS и кнопку пересчёта, поэтому тест не зависит от темы Material.
"""

from __future__ import annotations

import functools
import http.server
import socketserver
import subprocess
import sys
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
# чтобы импортировать эталонные функции из tools/ по голому имени
sys.path.insert(0, str(ROOT / "tools"))

playwright_api = pytest.importorskip(
    "playwright.sync_api",
    reason="нужен playwright: pip install -e '.[e2e]' && playwright install chromium",
)


@pytest.fixture(scope="session")
def site_url(tmp_path_factory) -> str:
    """Собрать сайт в свою папку, отдать её http-сервером, вернуть базовый URL.

    Собираем НЕ в ``site/``. Эта папка общая: в неё пишут ``mkdocs build``,
    ``mkdocs serve`` и ``tools/check_links.py --build``. Любая такая сборка
    во время прогона стирает каталог под работающим сервером, и тесты падают
    таймаутом на живых страницах — 404 приходит на файл, который через минуту
    появится снова. Так уже было: три падения в test_calculators.py на
    en/uz-локалях от параллельной проверки ссылок. Своя папка убирает гонку и
    заодно не затирает локальный предпросмотр сайта.
    """
    site = tmp_path_factory.mktemp("site")
    subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "-q", "-d", str(site)],
        cwd=ROOT,
        check=True,
    )
    handler = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(site)
    )

    class Quiet(socketserver.ThreadingTCPServer):
        # Потоковый сервер: однопоточный TCPServer держит одно keep-alive
        # соединение браузера и не отвечает на остальные — страница грузит
        # ~30 JS-файлов параллельно и случайные тесты умирают по таймауту.
        allow_reuse_address = True
        daemon_threads = True
        # По умолчанию очередь — 5 подключений: macOS сбрасывает лишние
        # (ERR_CONNECTION_RESET), скрипт не грузится, и виджет остаётся пустым.
        request_queue_size = 128

    httpd = Quiet(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{port}"
    finally:
        httpd.shutdown()


@pytest.fixture(scope="session")
def _browser():
    with playwright_api.sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            yield browser
        finally:
            browser.close()


@pytest.fixture
def pw_page(_browser):
    context = _browser.new_context()

    def keep_tests_local(route):
        url = route.request.url
        if url.startswith(("http://127.0.0.1:", "http://localhost:")):
            route.continue_()
        else:
            route.abort()

    context.route("**/*", keep_tests_local)
    page = context.new_page()
    # Сломанный скрипт оставлял страницу без виджета, а тест рядом проходил.
    crashes: list[str] = []

    def remember(error) -> None:
        # Не наше: внешние адреса режет сам тест (mermaid с unpkg); __md_get —
        # чтение настроек темой, при запрете хранилища она бросает сама;
        # importScripts — поиск темы без сети, когда тест её отключил.
        text = f"{error}\n{error.stack}"
        foreign = ("Invalid script: https://", "__md_get", "'importScripts'")
        if not any(mark in text for mark in foreign):
            crashes.append(f"{page.url}: {error}")

    page.on("pageerror", remember)
    try:
        yield page
    finally:
        context.close()
    assert not crashes, f"ошибки JavaScript на странице: {crashes}"
