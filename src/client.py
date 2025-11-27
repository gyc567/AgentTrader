"""
金十API客户端
"""

import httpx
import asyncio
from typing import List, Optional, Dict, Any
from datetime import datetime
from .models import MarketNews, CommodityNews, ForexNews, NewsType, MarketType
from ..config.settings import settings


class Jin10Client:
    """金十数据API客户端"""
    
    def __init__(self):
        self.api_key = settings.jin10_api_key
        self.base_url = settings.jin10_base_url
        self.client = httpx.AsyncClient(
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "User-Agent": "AgentTrader/1.0"
            },
            timeout=30.0
        )
    
    async def __aenter__(self):
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.client.aclose()
    
    async def _get(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """发起GET请求"""
        try:
            response = await self.client.get(
                f"{self.base_url}/{endpoint}",
                params=params
            )
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            raise Exception(f"API请求失败: {e}")
    
    async def get_market_news(
        self,
        market_type: Optional[MarketType] = None,
        limit: int = 50,
        since: Optional[datetime] = None
    ) -> List[MarketNews]:
        """获取市场快讯
        
        Args:
            market_type: 市场类型
            limit: 返回条数限制
            since: 起始时间
            
        Returns:
            市场快讯列表
        """
        params = {
            "type": "flash",
            "limit": limit
        }
        
        if market_type:
            params["market"] = market_type.value
        
        if since:
            params["since"] = since.isoformat()
        
        try:
            data = await self._get("market/flash", params)
            news_list = []
            
            for item in data.get("data", []):
                news = MarketNews(
                    id=str(item.get("id")),
                    title=item.get("title", ""),
                    content=item.get("content", ""),
                    timestamp=datetime.fromisoformat(item.get("time")),
                    source="jin10",
                    importance=item.get("importance", 1),
                    market_type=MarketType(item.get("market", "stock")),
                    symbols=item.get("symbols", []),
                    impact=item.get("impact", "medium")
                )
                news_list.append(news)
            
            return news_list
        except Exception as e:
            raise Exception(f"获取市场快讯失败: {e}")
    
    async def get_commodity_news(
        self,
        commodity_type: Optional[str] = None,
        limit: int = 50
    ) -> List[CommodityNews]:
        """获取商品快讯
        
        Args:
            commodity_type: 商品类型 (如gold, oil, silver等)
            limit: 返回条数限制
            
        Returns:
            商品快讯列表
        """
        params = {
            "type": "commodity",
            "limit": limit
        }
        
        if commodity_type:
            params["commodity"] = commodity_type
        
        try:
            data = await self._get("commodity/news", params)
            news_list = []
            
            for item in data.get("data", []):
                news = CommodityNews(
                    id=str(item.get("id")),
                    title=item.get("title", ""),
                    content=item.get("content", ""),
                    timestamp=datetime.fromisoformat(item.get("time")),
                    source="jin10",
                    importance=item.get("importance", 1),
                    commodity_type=item.get("commodity", ""),
                    price_change=item.get("price_change"),
                    price_change_pct=item.get("price_change_pct"),
                    volume=item.get("volume")
                )
                news_list.append(news)
            
            return news_list
        except Exception as e:
            raise Exception(f"获取商品快讯失败: {e}")
    
    async def get_forex_news(
        self,
        currency_pair: Optional[str] = None,
        limit: int = 50
    ) -> List[ForexNews]:
        """获取外汇快讯
        
        Args:
            currency_pair: 货币对 (如EURUSD, USDJPY等)
            limit: 返回条数限制
            
        Returns:
            外汇快讯列表
        """
        params = {
            "type": "forex",
            "limit": limit
        }
        
        if currency_pair:
            params["pair"] = currency_pair
        
        try:
            data = await self._get("forex/news", params)
            news_list = []
            
            for item in data.get("data", []):
                news = ForexNews(
                    id=str(item.get("id")),
                    title=item.get("title", ""),
                    content=item.get("content", ""),
                    timestamp=datetime.fromisoformat(item.get("time")),
                    source="jin10",
                    importance=item.get("importance", 1),
                    currency_pair=item.get("pair", ""),
                    exchange_rate=item.get("rate"),
                    change_pct=item.get("change_pct"),
                    high=item.get("high"),
                    low=item.get("low")
                )
                news_list.append(news)
            
            return news_list
        except Exception as e:
            raise Exception(f"获取外汇快讯失败: {e}")
    
    async def get_news_by_type(
        self,
        news_type: NewsType,
        **kwargs
    ) -> List:
        """根据类型获取快讯
        
        Args:
            news_type: 快讯类型
            **kwargs: 其他参数
            
        Returns:
            快讯列表
        """
        if news_type == NewsType.MARKET:
            return await self.get_market_news(**kwargs)
        elif news_type == NewsType.COMMODITY:
            return await self.get_commodity_news(**kwargs)
        elif news_type == NewsType.FOREX:
            return await self.get_forex_news(**kwargs)
        else:
            raise ValueError(f"不支持的快讯类型: {news_type}")
