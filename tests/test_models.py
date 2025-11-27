"""
数据模型测试
"""

import pytest
from datetime import datetime
from src.models import (
    MarketNews, 
    CommodityNews, 
    ForexNews,
    NewsResponse,
    MarketType
)


def test_market_news_model():
    """测试市场快讯模型"""
    news = MarketNews(
        id="12345",
        title="测试快讯",
        content="这是一个测试快讯内容",
        timestamp=datetime.now(),
        source="jin10",
        importance=5,
        market_type=MarketType.STOCK,
        symbols=["SPY"],
        impact="high"
    )
    
    assert news.id == "12345"
    assert news.title == "测试快讯"
    assert news.importance == 5
    assert news.market_type == MarketType.STOCK


def test_commodity_news_model():
    """测试商品快讯模型"""
    news = CommodityNews(
        id="67890",
        title="黄金价格上涨",
        content="黄金价格上涨1.2%",
        timestamp=datetime.now(),
        source="jin10",
        importance=4,
        commodity_type="gold",
        price_change=12.50,
        price_change_pct=0.85,
        volume=125000
    )
    
    assert news.id == "67890"
    assert news.commodity_type == "gold"
    assert news.price_change == 12.50


def test_forex_news_model():
    """测试外汇快讯模型"""
    news = ForexNews(
        id="54321",
        title="EURUSD突破1.09",
        content="欧元兑美元汇率持续上涨",
        timestamp=datetime.now(),
        source="jin10",
        importance=4,
        currency_pair="EURUSD",
        exchange_rate=1.0905,
        change_pct=0.45,
        high=1.0910,
        low=1.0880
    )
    
    assert news.id == "54321"
    assert news.currency_pair == "EURUSD"
    assert news.exchange_rate == 1.0905


def test_news_response_model():
    """测试新闻响应模型"""
    response = NewsResponse(
        success=True,
        data=[],
        message="测试消息",
        total=0
    )
    
    assert response.success is True
    assert response.total == 0


def test_importance_validation():
    """测试重要性级别验证"""
    with pytest.raises(Exception):
        MarketNews(
            id="1",
            title="Test",
            content="Content",
            timestamp=datetime.now(),
            source="jin10",
            importance=6  # 超出范围
        )


def test_importance_validation_low():
    """测试重要性级别下限验证"""
    with pytest.raises(Exception):
        MarketNews(
            id="1",
            title="Test",
            content="Content",
            timestamp=datetime.now(),
            source="jin10",
            importance=0  # 低于下限
        )
