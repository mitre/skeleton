"""Tests of this plugin. They find its addresses and pages by themselves, so they also check what you add.

Run them in the folder of Caldera:
    python3 -m pytest --asyncio-mode=auto plugins/skeleton/tests
"""
import re
from importlib import import_module
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock

from aiohttp import web
from aiohttp.test_utils import TestClient, TestServer, make_mocked_request

PLUGIN = Path(__file__).resolve().parents[1]
PLACE = f'/api/v2/plugins/{PLUGIN.name}/'


async def start(login):
    """The plugin alone on a web server. `login` stands in for Caldera's check of the user, and every other service for one that does nothing."""
    app = web.Application()
    known = dict(app_svc=SimpleNamespace(application=app), auth_svc=SimpleNamespace(check_permissions=login))
    await import_module(f'plugins.{PLUGIN.name}.hook').enable(SimpleNamespace(get=lambda name: known.get(name) or AsyncMock()))
    return app


async def test_every_address_is_in_its_place_and_needs_a_login():
    app = await start(login=AsyncMock(side_effect=web.HTTPUnauthorized))
    routes = {(route.method, route.resource.canonical) for route in app.router.routes()}
    assert routes
    async with TestClient(TestServer(app)) as client:
        for method, address in routes:
            assert address.startswith(PLACE)
            assert (await client.request(method, address, json={})).status == 401, f'{method} {address} is open to everybody'


async def test_every_address_of_the_plugin_that_a_page_uses_is_there():
    app = await start(login=AsyncMock())
    assert (PLUGIN / 'gui' / 'views' / f'{PLUGIN.name}.vue').is_file()  # Caldera looks for the page under this name
    pages = ' '.join(re.sub(r'\$\{.*?\}', '0', page.read_text(encoding='utf-8')) for page in PLUGIN.glob('gui/**/*.vue'))
    requests = re.findall(r'\$api\.(\w+)\(\s*["\'`](%s[^"\'`?]+)' % PLACE, pages)
    assert requests
    for method, address in requests:
        assert (await app.router.resolve(make_mocked_request(method.upper(), address))).http_exception is None, f'{method} {address}'


async def test_mirror_sends_back_what_it_gets():
    async with TestClient(TestServer(await start(login=AsyncMock()))) as client:
        answer = await client.post(PLACE + 'mirror', json=dict(message='hello'))
        assert await answer.json() == dict(message='hello')
