"""
数据模型定义
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class MarketType(str, Enum):
    """市场类型枚举"""
    STOCK = "stock"  # 股票市场
    FOREX = "forex"  # 外汇市场
    COMMODITY = "commodity"  # 商品市场
    CRYPTO = "crypto"  # 加密货币


class NewsType(str, Enum):
    """快讯类型枚举"""
    MARKET = "market"  # 市场快讯
    COMMODITY = "commodity"  # 商品快讯
    FOREX = "forex"  # 外汇快讯
    POLICY = "policy"  # 政策快讯


class BaseNews(BaseModel):
    """基础快讯模型"""
    id: str = Field(..., description="快讯ID")
    title: str = Field(..., description="标题")
    content: str = Field(..., description="内容")
    timestamp: datetime = Field(..., description="时间戳")
    source: str = Field(..., description="数据源")
    importance: int = Field(default=1, ge=1, le=5, description="重要性级别")


class MarketNews(BaseNews):
    """市场快讯模型"""
    market_type: MarketType = Field(..., description="市场类型")
    symbols: List[str] = Field(default_factory=list, description="相关标的")
    impact: str = Field(default="medium", description="市场影响")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class CommodityNews(BaseNews):
    """商品快讯模型"""
    commodity_type: str = Field(..., description="商品类型")
    price_change: Optional[float] = Field(None, description="价格变动")
    price_change_pct: Optional[float] = Field(None, description="价格变动百分比")
    volume: Optional[int] = Field(None, description="成交量")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class ForexNews(BaseNews):
    """外汇快讯模型"""
    currency_pair: str = Field(..., description="货币对")
    exchange_rate: Optional[float] = Field(None, description="汇率")
    change_pct: Optional[float] = Field(None, description="涨跌幅")
    high: Optional[float] = Field(None, description="最高价")
    low: Optional[float] = Field(None, description="最低价")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class NewsResponse(BaseModel):
    """API响应模型"""
    success: bool
    data: Optional[List[Any]] = None
    message: str = ""
    total: int = 0
    timestamp: datetime = Field(default_factory=datetime.now)
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
