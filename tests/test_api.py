"""
API接口测试
"""

import pytest
from httpx import AsyncClient
from src.api import app


@pytest.mark.asyncio
async def test_root():
    """测试根路径"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "name" in data
        assert data["name"] == "AgentTrader API"


@pytest.mark.asyncio
async def test_health_check():
    """测试健康检查"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert "timestamp" in data


@pytest.mark.asyncio
async def test_get_market_news():
    """测试获取市场快讯"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/news/market?limit=10")
        assert response.status_code == 200
        data = response.json()
        assert "success" in data
        assert "data" in data
        assert "total" in data


@pytest.mark.asyncio
async def test_get_market_news_with_type():
    """测试按类型获取市场快讯"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/news/market?market_type=stock&limit=5")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_get_commodity_news():
    """测试获取商品快讯"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/news/commodity?limit=10")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_get_forex_news():
    """测试获取外汇快讯"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/news/forex?limit=10")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_get_forex_news_with_pair():
    """测试按货币对获取外汇快讯"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/news/forex?currency_pair=EURUSD&limit=5")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_search_news():
    """测试搜索快讯"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/news/search?keyword=美联储&limit=10")
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_search_news_with_type():
    """测试按类型搜索快讯"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get(
            "/news/search?keyword=黄金&news_type=commodity&limit=10"
        )
        assert response.status_code == 200


@pytest.mark.asyncio
async def test_get_stats():
    """测试获取统计信息"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/stats")
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "data" in data


@pytest.mark.asyncio
async def test_invalid_limit():
    """测试无效的limit参数"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/news/market?limit=200")
        assert response.status_code == 422  # Pydantic验证错误


@pytest.mark.asyncio
async def test_missing_search_keyword():
    """测试缺少搜索关键词"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/news/search")
        assert response.status_code == 422  # Pydantic验证错误
