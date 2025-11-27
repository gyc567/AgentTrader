#!/usr/bin/env python3
"""
金十快讯获取器 - 演示版本
包含模拟数据，展示实际效果
"""

import asyncio
from datetime import datetime
from jin10_fetcher import generate_markdown

# 模拟数据
MOCK_MARKET_NEWS = [
    {
        "title": "A股三大指数震荡整理，创业板指涨超1%",
        "content": "今日A股三大指数开盘涨跌不一，沪指震荡整理，创业板指表现强势，涨超1%。板块方面，新能源、医药生物领涨。",
        "time": "2025-11-27 10:30:00"
    },
    {
        "title": "央行开展1000亿元逆回购操作",
        "content": "中国人民银行今日开展1000亿元7天期逆回购操作，中标利率2.0%，旨在维护银行体系流动性合理充裕。",
        "time": "2025-11-27 09:15:00"
    },
    {
        "title": "10月规模以上工业增加值同比增长5.3%",
        "content": "国家统计局数据显示，10月份规模以上工业增加值同比增长5.3%，增速比上月加快0.1个百分点。",
        "time": "2025-11-27 08:00:00"
    }
]

MOCK_FOREX_NEWS = [
    {
        "title": "美元指数震荡走弱，人民币汇率中间价上调",
        "content": "今日美元指数震荡走弱至104.50附近，人民币对美元中间价报7.1890，较上一交易日上调123个基点。",
        "time": "2025-11-27 10:45:00"
    },
    {
        "title": "美联储官员暗示可能放缓加息步伐",
        "content": "美联储副主席克拉里达表示，考虑到通胀压力有所缓解，央行可能在未来会议上放缓加息节奏。",
        "time": "2025-11-27 09:30:00"
    },
    {
        "title": "欧元兑美元升至1.06关口",
        "content": "受欧洲央行鹰派言论提振，欧元兑美元突破1.06整数关口，刷新近三周高位。",
        "time": "2025-11-27 08:45:00"
    }
]

async def main():
    """演示模式：使用模拟数据生成markdown文档"""
    print("🚀 金十快讯获取器 - 演示模式\n")
    print("📡 使用模拟数据生成文档...\n")

    # 生成Markdown文档
    markdown_content = generate_markdown(MOCK_MARKET_NEWS, MOCK_FOREX_NEWS)

    # 保存到文件
    today = datetime.now().strftime("%Y-%m-%d")
    output_file = f"金十{today}.md"

    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(markdown_content)

        print(f"\n✅ 成功生成 {output_file}")
        print(f"📊 数据统计:")
        print(f"   - 市场快讯: {len(MOCK_MARKET_NEWS)} 条")
        print(f"   - 外汇快讯: {len(MOCK_FOREX_NEWS)} 条")
        print(f"   - 总计: {len(MOCK_MARKET_NEWS) + len(MOCK_FOREX_NEWS)} 条")
        print(f"\n📄 文件大小: {len(markdown_content)} 字节")
        print(f"\n💡 提示: 这是演示版本，使用模拟数据。")
        print(f"   实际使用时需要根据金十API文档调整端点URL。")

    except Exception as e:
        print(f"\n❌ 生成失败: {e}\n")

if __name__ == "__main__":
    asyncio.run(main())
