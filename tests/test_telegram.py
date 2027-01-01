"""Читатель из Telegram: плашка «Открой в браузере», значок канала, мини-приложение."""

from __future__ import annotations

import json
import re
import shutil
import subprocess

import pytest

from tests.test_widget_logic import ROOT, call

OVERRIDES = ROOT / "overrides"
needs_node = pytest.mark.skipif(shutil.which("node") is None, reason="нет node")

# Браузер понарошку: на входе настройки, на выходе — показана ли плашка.
RUN_BANNER = """
const [script, env] = JSON.parse(require("fs").readFileSync(0, "utf8"));
const button = { addEventListener(_, fn) { this.click = fn; } };
const banner = { hidden: true, querySelector: () => button };
const store = { ...env.local };
const storage = (data) => ({
  getItem: (key) => (key in data ? data[key] : null),
  setItem: (key, value) => { data[key] = value; },
});
const open = () => {
  banner.hidden = true;
  const names = ["window", "document", "location", "sessionStorage", "localStorage"];
  new Function(...names, script)(
    env.proxy ? { TelegramWebviewProxy: {} } : {},
    { getElementById: () => banner }, { hash: env.hash || "" },
    storage(env.session || {}), storage(store));
  return !banner.hidden;
};
const first = open();
if (first) button.click();
console.log(JSON.stringify([first, open()]));
"""


@needs_node
@pytest.mark.parametrize(
    ("env", "shown"),
    [
        ({}, False),  # обычный браузер
        ({"proxy": True}, True),  # ссылка, открытая внутри Telegram
        ({"proxy": True, "hash": "#tgWebAppData=x&tgWebAppVersion=9.0"}, False),
        # Из мини-приложения перешли на другую страницу сайта.
        (
            {
                "proxy": True,
                "session": {"__telegram__initParams": '{"tgWebAppVersion":"9.0"}'},
            },
            False,
        ),
    ],
    ids=["browser", "telegram", "mini-app", "mini-app-next-page"],
)
def test_banner_only_for_the_telegram_browser(env: dict, shown: bool) -> None:
    source = (OVERRIDES / "main.html").read_text(encoding="utf-8")
    script = re.search(r"<script>(.*?ftk-tg-banner.*?)</script>", source, re.S)
    assert script
    done = subprocess.run(
        ["node", "-e", RUN_BANNER],
        input=json.dumps([script[1], env]),
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert done.returncode == 0, done.stderr
    # Второй раз — после нажатия на крестик: плашка закрыта навсегда.
    assert json.loads(done.stdout) == [shown, False]


@pytest.mark.parametrize(
    ("channel", "link"),
    [
        ("", "https://github.com/me/repo/discussions"),
        ("@my_channel", "https://t.me/my_channel"),
    ],
)
def test_footer_icon_leads_where_it_says(channel: str, link: str) -> None:
    """Значок Telegram вёл на GitHub: без канала его быть не должно."""
    jinja2 = pytest.importorskip("jinja2")
    icons = jinja2.FunctionLoader(
        lambda name: name if name.startswith(".icons/") else None
    )
    env = jinja2.Environment(
        loader=jinja2.ChoiceLoader([jinja2.FileSystemLoader(OVERRIDES), icons])
    )
    config = {
        "repo_url": "https://github.com/me/repo",
        "extra": {"telegram_channel": channel, "social": []},
    }
    html = env.get_template("partials/social.html").render(config=config)
    assert re.findall(r'href="([^"]*)"', html) == [link]
    assert ("telegram.svg" in html) is bool(channel)


@needs_node
@pytest.mark.parametrize(
    ("done", "calc", "status"),
    [(5, "", "ok"), (4, "", "check"), (5, "warn", "stop"), (5, "danger", "stop")],
)
def test_mini_app_never_approves_a_risky_trade(done, calc, status) -> None:
    assert call("mini-app", "__fxMiniStatus", done, 5, calc) == status


def test_telegram_script_is_only_in_the_mini_app() -> None:
    """Остальные страницы не ждут telegram.org, initData не читает никто."""
    users = [
        path.name
        for path in OVERRIDES.rglob("*.html")
        if "telegram.org/js/" in path.read_text(encoding="utf-8")
    ]
    assert users == ["mini-app.html"]
    widget = ROOT / "_mkdocs/javascripts/widgets/mini-app.js"
    code = re.sub(r"/\*.*?\*/", "", widget.read_text(encoding="utf-8"), flags=re.S)
    assert "initData" not in code
