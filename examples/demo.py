#!/usr/bin/env python3
"""
AgentTrader API 使用示例

展示如何使用AgentTrader API获取市场快讯、商品快讯和外汇快讯
"""

import asyncio
import httpx
from typing import Dict, Any


class AgentTraderDemo:
    """AgentTrader API演示客户端"""
    
    def __init__(self, base_url: str = "http://localhost:8000", api_key: str = "h2apjTq8QD6UdYPTl0b4l"):
        self.base_url = base_url
        self.api_key = api_key
        self.client = httpx.AsyncClient(
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=30.0
        )
    
    async def __aenter__(self):
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.client.aclose()
    
    async def get_market_news(self, limit: int = 10) -> Dict[str, Any]:
        """获取市场快讯"""
        response = await self.client.get(f"{self.base_url}/news/market?limit={limit}")
        return response.json()
    
    async def get_market_news_by_type(self, market_type: str, limit: int = 10) -> Dict[str, Any]:
        """按市场类型获取快讯"""
        response = await self.client.get(
            f"{self.base_url}/news/market?market_type={market_type}&limit={limit}"
        )
        return response.json()
    
    async def get_commodity_news(self, commodity_type: str = None, limit: int = 10) -> Dict[str, Any]:
        """获取商品快讯"""
        url = f"{self.base_url}/news/commodity?limit={limit}"
        if commodity_type:
            url += f"&commodity_type={commodity_type}"
        response = await self.client.get(url)
        return response.json()
    
    async def get_forex_news(self, currency_pair: str = None, limit: int = 10) -> Dict[str, Any]:
        """获取外汇快讯"""
        url = f"{self.base_url}/news/forex?limit={limit}"
        if currency_pair:
            url += f"&currency_pair={currency_pair}"
        response = await self.client.get(url)
        return response.json()
    
    async def search_news(self, keyword: str, news_type: str = None, limit: int = 10) -> Dict[str, Any]:
        """搜索快讯"""
        url = f"{self.base_url}/news/search?keyword={keyword}&limit={limit}"
        if news_type:
            url += f"&news_type={news_type}"
        response = await self.client.get(url)
        return response.json()
    
    async def get_stats(self) -> Dict[str, Any]:
        """获取统计信息"""
        response = await self.client.get(f"{self.base_url}/stats")
        return response.json()
    
    async def print_separator(self, title: str):
        """打印分隔线"""
        print("\n" + "="*70)
        print(f"  {title}")
        print("="*70)


async def main():
    """主函数 - 演示API使用"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║         AgentTrader API 使用示例演示                          ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """)
    
    async with AgentTraderDemo() as demo:
        
        # 1. 获取系统统计信息
        await demo.print_separator("📊 系统统计信息")
        stats = await demo.get_stats()
        print(f"状态: {'✅ 成功' if stats.get('success') else '❌ 失败'}")
        if stats.get('success'):
            data = stats.get('data', {})
            print(f"市场快讯数量: {data.get('market_news_count', 0)}")
            print(f"商品快讯数量: {data.get('commodity_news_count', 0)}")
            print(f"外汇快讯数量: {data.get('forex_news_count', 0)}")
            print(f"最后更新: {data.get('last_updated', 'N/A')}")
        
        # 2. 获取市场快讯
        await demo.print_separator("📈 市场快讯 (最新5条)")
        market_news = await demo.get_market_news(limit=5)
        if market_news.get('success'):
            for news in market_news.get('data', []):
                print(f"\n【{news.get('importance', '★') * news.get('importance', 1)}】 {news.get('title', 'N/A')}")
                print(f"  时间: {news.get('timestamp', 'N/A')}")
                print(f"  市场: {news.get('market_type', 'N/A')}")
                print(f"  影响: {news.get('impact', 'N/A')}")
                print(f"  摘要: {news.get('content', 'N/A')[:50]}...")
        
        # 3. 获取外汇快讯
        await demo.print_separator("💱 外汇快讯 (EURUSD)")
        forex_news = await demo.get_forex_news(currency_pair="EURUSD", limit=5)
        if forex_news.get('success'):
            for news in forex_news.get('data', []):
                print(f"\n📰 {news.get('title', 'N/A')}")
                print(f"  货币对: {news.get('currency_pair', 'N/A')}")
                print(f"  汇率: {news.get('exchange_rate', 'N/A')}")
                print(f"  涨跌幅: {news.get('change_pct', 'N/A')}%")
        
        # 4. 获取黄金快讯
        await demo.print_separator("🥇 商品快讯 (黄金)")
        gold_news = await demo.get_commodity_news(commodity_type="gold", limit=5)
        if gold_news.get('success'):
            for news in gold_news.get('data', []):
                print(f"\n💰 {news.get('title', 'N/A')}")
                print(f"  商品: {news.get('commodity_type', 'N/A')}")
                print(f"  价格变动: {news.get('price_change', 'N/A')}")
                print(f"  变动百分比: {news.get('price_change_pct', 'N/A')}%")
        
        # 5. 搜索快讯
        await demo.print_separator("🔍 搜索快讯 (关键词: 美联储)")
        search_results = await demo.search_news(keyword="美联储", limit=3)
        if search_results.get('success'):
            for news in search_results.get('data', []):
                print(f"\n🔎 {news.get('title', 'N/A')}")
                print(f"  内容: {news.get('content', 'N/A')[:60]}...")
        
        print("\n" + "="*70)
        print("  演示完成！更多API文档请访问: http://localhost:8000/docs")
        print("="*70 + "\n")


if __name__ == "__main__":
    # 检查服务是否运行
    print("正在检查AgentTrader服务状态...")
    try:
        import httpx
        response = httpx.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✅ 服务运行正常！")
            print("\n🚀 启动演示程序...\n")
            asyncio.run(main())
        else:
            print(f"❌ 服务响应异常: {response.status_code}")
            print("\n请确保AgentTrader服务已启动:")
            print("  python main.py")
    except Exception as e:
        print(f"❌ 无法连接到服务: {e}")
        print("\n请先启动AgentTrader服务:")
        print("  1. 进入项目目录")
        print("  2. 运行: python main.py")
        print("  3. 或运行: ./scripts/run.sh")
