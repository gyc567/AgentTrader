"""
FastAPI路由定义
"""

from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from datetime import datetime
import asyncio

from .models import (
    MarketNews, 
    CommodityNews, 
    ForexNews, 
    NewsResponse,
    NewsType,
    MarketType
)
from .client import Jin10Client
from ..config.settings import settings


app = FastAPI(
    title="AgentTrader API",
    description="基于金十数据的市场快讯和外汇快讯API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 依赖注入
async def get_jin10_client():
    """获取金十API客户端"""
    async with Jin10Client() as client:
        yield client


@app.get("/", summary="根路径")
async def root():
    """根路径，返回API信息"""
    return {
        "name": "AgentTrader API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health", summary="健康检查")
async def health_check():
    """健康检查接口"""
    return {
        "status": "ok",
        "timestamp": datetime.now().isoformat(),
        "service": "AgentTrader"
    }


@app.get(
    "/news/market",
    response_model=NewsResponse,
    summary="获取市场快讯"
)
async def get_market_news(
    market_type: Optional[MarketType] = Query(None, description="市场类型"),
    limit: int = Query(50, ge=1, le=100, description="返回条数"),
    since: Optional[datetime] = Query(None, description="起始时间"),
    client: Jin10Client = Depends(get_jin10_client)
):
    """获取市场快讯
    
    - **market_type**: 可选的市场类型 (stock, forex, commodity, crypto)
    - **limit**: 返回条数，1-100之间，默认50
    - **since**: 可选的起始时间，格式: 2023-01-01T00:00:00
    """
    try:
        news_list = await client.get_market_news(
            market_type=market_type,
            limit=limit,
            since=since
        )
        
        return NewsResponse(
            success=True,
            data=news_list,
            total=len(news_list),
            message="获取市场快讯成功"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get(
    "/news/commodity",
    response_model=NewsResponse,
    summary="获取商品快讯"
)
async def get_commodity_news(
    commodity_type: Optional[str] = Query(None, description="商品类型"),
    limit: int = Query(50, ge=1, le=100, description="返回条数"),
    client: Jin10Client = Depends(get_jin10_client)
):
    """获取商品快讯
    
    - **commodity_type**: 可选的商品类型 (gold, oil, silver, copper等)
    - **limit**: 返回条数，1-100之间，默认50
    """
    try:
        news_list = await client.get_commodity_news(
            commodity_type=commodity_type,
            limit=limit
        )
        
        return NewsResponse(
            success=True,
            data=news_list,
            total=len(news_list),
            message="获取商品快讯成功"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get(
    "/news/forex",
    response_model=NewsResponse,
    summary="获取外汇快讯"
)
async def get_forex_news(
    currency_pair: Optional[str] = Query(None, description="货币对"),
    limit: int = Query(50, ge=1, le=100, description="返回条数"),
    client: Jin10Client = Depends(get_jin10_client)
):
    """获取外汇快讯
    
    - **currency_pair**: 可选的货币对 (EURUSD, USDJPY, GBPUSD等)
    - **limit**: 返回条数，1-100之间，默认50
    """
    try:
        news_list = await client.get_forex_news(
            currency_pair=currency_pair,
            limit=limit
        )
        
        return NewsResponse(
            success=True,
            data=news_list,
            total=len(news_list),
            message="获取外汇快讯成功"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get(
    "/news/type/{news_type}",
    response_model=NewsResponse,
    summary="根据类型获取快讯"
)
async def get_news_by_type(
    news_type: NewsType,
    limit: int = Query(50, ge=1, le=100, description="返回条数"),
    client: Jin10Client = Depends(get_jin10_client)
):
    """根据类型获取快讯
    
    - **news_type**: 快讯类型 (market, commodity, forex, policy)
    - **limit**: 返回条数，1-100之间，默认50
    """
    try:
        news_list = await client.get_news_by_type(
            news_type=news_type,
            limit=limit
        )
        
        return NewsResponse(
            success=True,
            data=news_list,
            total=len(news_list),
            message=f"获取{news_type}快讯成功"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get(
    "/news/search",
    response_model=NewsResponse,
    summary="搜索快讯"
)
async def search_news(
    keyword: str = Query(..., description="搜索关键词"),
    news_type: Optional[NewsType] = Query(None, description="快讯类型"),
    limit: int = Query(50, ge=1, le=100, description="返回条数"),
    client: Jin10Client = Depends(get_jin10_client)
):
    """搜索快讯
    
    - **keyword**: 搜索关键词
    - **news_type**: 可选的快讯类型过滤
    - **limit**: 返回条数，1-100之间，默认50
    """
    try:
        # 根据类型搜索
        if news_type:
            news_list = await client.get_news_by_type(
                news_type=news_type,
                limit=limit
            )
        else:
            # 搜索所有类型
            tasks = [
                client.get_market_news(limit=limit // 3),
                client.get_commodity_news(limit=limit // 3),
                client.get_forex_news(limit=limit // 3)
            ]
            results = await asyncio.gather(*tasks)
            news_list = []
            for result in results:
                news_list.extend(result)
        
        # 关键词过滤
        filtered_news = [
            news for news in news_list 
            if keyword.lower() in news.title.lower() 
            or keyword.lower() in news.content.lower()
        ][:limit]
        
        return NewsResponse(
            success=True,
            data=filtered_news,
            total=len(filtered_news),
            message=f"搜索关键词 '{keyword}' 成功"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get(
    "/stats",
    summary="获取统计信息"
)
async def get_stats(client: Jin10Client = Depends(get_jin10_client)):
    """获取系统统计信息"""
    try:
        # 获取各类型快讯数量
        market_news = await client.get_market_news(limit=1)
        commodity_news = await client.get_commodity_news(limit=1)
        forex_news = await client.get_forex_news(limit=1)
        
        return {
            "success": True,
            "data": {
                "market_news_count": len(market_news),
                "commodity_news_count": len(commodity_news),
                "forex_news_count": len(forex_news),
                "last_updated": datetime.now().isoformat()
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
