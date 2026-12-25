import json
import logging
from unittest.mock import AsyncMock, Mock, patch

import aiohttp
import pytest
from aiohttp import web
from aiohttp.test_utils import TestServer
from pyld.jsonld import JsonLdError

from acapy_agent.vc.ld_proofs.document_downloader import (
    DOCUMENT_DOWNLOAD_TIMEOUT,
    AsyncJsonLdDocumentDownloader,
    StaticCacheJsonLdDownloader,
)


@pytest.mark.asyncio
async def test_load_cache_hit():
    downloader = Mock()
    context_loader = StaticCacheJsonLdDownloader(document_downloader=downloader)

    await context_loader.load("https://www.w3.org/2018/credentials/v1")
    downloader.download.assert_not_called()


@pytest.mark.asyncio
async def test_load_cache_miss_triggers_download():
    downloader = Mock()
    downloader.download = AsyncMock(return_value=(None, None))
    context_loader = StaticCacheJsonLdDownloader(document_downloader=downloader)

    with patch(
        "acapy_agent.vc.ld_proofs.document_downloader.aiohttp.ClientSession"
    ) as mock_session_cls:
        mock_session = AsyncMock()
        mock_session_cls.return_value.__aenter__.return_value = mock_session

        await context_loader.load("https://www.w3.org/2018/very_unlikely_name/v1")

    mock_session_cls.assert_called_once_with(
        timeout=DOCUMENT_DOWNLOAD_TIMEOUT,
        trust_env=True,
    )
    assert DOCUMENT_DOWNLOAD_TIMEOUT.total == 30
    assert DOCUMENT_DOWNLOAD_TIMEOUT.connect == 10
    assert DOCUMENT_DOWNLOAD_TIMEOUT.sock_connect == 10
    assert DOCUMENT_DOWNLOAD_TIMEOUT.sock_read == 10
    downloader.download.assert_awaited_once()


@pytest.mark.asyncio
async def test_download_jsonld_content_type_no_warning(caplog):
    payload = {"@context": {"name": "http://schema.org/name"}}

    async def handler(_request):
        return web.Response(
            text=json.dumps(payload),
            headers={"Content-Type": "application/ld+json; charset=utf-8"},
        )

    app = web.Application()
    app.router.add_get("/ctx.jsonld", handler)

    async with TestServer(app) as server, aiohttp.ClientSession() as session:
        url = f"http://127.0.0.1:{server.port}/ctx.jsonld"
        with caplog.at_level(logging.WARNING):
            doc, _ = await AsyncJsonLdDocumentDownloader().download(url, {}, session)

    assert doc["document"] == payload
    assert doc["contentType"] == "application/ld+json; charset=utf-8"
    assert not [r for r in caplog.records if r.levelno >= logging.WARNING]


@pytest.mark.asyncio
async def test_download_non_json_content_type_logs_warning_and_decodes(caplog):
    payload = {"@context": {"name": "http://schema.org/name"}}

    async def handler(_request):
        return web.Response(
            text=json.dumps(payload),
            headers={"Content-Type": "text/plain; charset=utf-8"},
        )

    app = web.Application()
    app.router.add_get("/ctx.jsonld", handler)

    async with TestServer(app) as server, aiohttp.ClientSession() as session:
        url = f"http://127.0.0.1:{server.port}/ctx.jsonld"
        with caplog.at_level(logging.WARNING):
            doc, _ = await AsyncJsonLdDocumentDownloader().download(url, {}, session)

    assert doc["document"] == payload
    assert doc["contentType"] == "text/plain; charset=utf-8"
    warnings = [r.getMessage() for r in caplog.records if r.levelno == logging.WARNING]
    assert len(warnings) == 1
    assert "non-JSON Content-Type" in warnings[0]
    assert "text/plain" in warnings[0]


@pytest.mark.asyncio
async def test_download_non_json_content_type_invalid_json_raises(caplog):
    async def handler(_request):
        return web.Response(
            text="<html>Not Found</html>",
            headers={"Content-Type": "text/html"},
        )

    app = web.Application()
    app.router.add_get("/ctx.jsonld", handler)

    async with TestServer(app) as server, aiohttp.ClientSession() as session:
        url = f"http://127.0.0.1:{server.port}/ctx.jsonld"
        with caplog.at_level(logging.WARNING), pytest.raises(JsonLdError):
            await AsyncJsonLdDocumentDownloader().download(url, {}, session)

    warnings = [r.getMessage() for r in caplog.records if r.levelno == logging.WARNING]
    assert len(warnings) == 1
    assert "text/html" in warnings[0]
