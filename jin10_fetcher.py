#!/usr/bin/env python3
"""
金十快讯获取器
简洁、高效、实用

符合Linus Torvalds的代码哲学：
- 好品味：消除特殊情况，让代码自然流畅
- 简洁执念：短小精悍，只做一件事
- 实用主义：解决实际问题，不搞花架子
"""

import asyncio
import json
from datetime import datetime
from pathlib import Path
import httpx

# 配置参数
API_KEY = "h2apjTq8QD6UdYPTl0b4l"
BASE_URL = "https://open.jin10.com"

# 注意：金十API的具体调用方式可能需要根据官方文档调整
# 常见格式包括：
# - https://open.jin10.com/api/flash/market
# - https://open.jin10.com/v1/flash/market
# - https://open.jin10.com/data/flash/market

API_ENDPOINTS = {
    "market": "api/flash/market",   # 市场快讯端点
    "forex": "api/flash/forex",     # 外汇快讯端点
    "commodity": "api/flash/commodity"  # 商品快讯端点
}


async def fetch_flash_news(client: httpx.AsyncClient, category: str):
    """
    获取指定类别的快讯

    Args:
        client: HTTP客户端
        category: 快讯类别 (market/forex/commodity)

    Returns:
        list: 快讯数据列表
    """
    endpoint = API_ENDPOINTS.get(category, f"api/flash/{category}")
    url = f"{BASE_URL}/{endpoint}"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "User-Agent": "Jin10-Client/1.0"
    }

    try:
        print(f"  → 获取{category}快讯...")
        resp = await client.get(
            url,
            headers=headers,
            timeout=httpx.Timeout(10.0),
            follow_redirects=True
        )

        # 检查响应状态
        if resp.status_code == 200:
            content_type = resp.headers.get("content-type", "")

            # 如果返回HTML，说明可能不是正确的API端点
            if "text/html" in content_type:
                print(f"  ⚠️ {category}: API返回HTML而非JSON，可能是端点错误")
                return []

            try:
                data = resp.json()
                # 标准化数据结构
                if isinstance(data, dict):
                    # 如果是包装格式，提取实际数据
                    if "data" in data:
                        return data["data"]
                    return data.get("list", [])
                elif isinstance(data, list):
                    return data
                else:
                    print(f"  ⚠️ {category}: 未识别的数据格式")
                    return []

            except json.JSONDecodeError as e:
                print(f"  ⚠️ {category}: JSON解析失败: {e}")
                return []

        elif resp.status_code == 401:
            print(f"  ❌ {category}: API密钥无效")
            return []
        elif resp.status_code == 429:
            print(f"  ⚠️ {category}: 请求频率超限")
            return []
        else:
            print(f"  ❌ {category}: HTTP {resp.status_code}")
            return []

    except httpx.TimeoutException:
        print(f"  ⏱️ {category}: 请求超时")
        return []
    except httpx.RequestError as e:
        print(f"  🌐 {category}: 网络错误: {e}")
        return []
    except Exception as e:
        print(f"  ❌ {category}: 未知错误: {e}")
        return []


def generate_markdown(market_news: list, forex_news: list) -> str:
    """
    生成Markdown格式的快讯文档

    Args:
        market_news: 市场快讯列表
        forex_news: 外汇快讯列表

    Returns:
        str: Markdown格式的文档内容
    """
    today = datetime.now().strftime("%Y-%m-%d")

    lines = []
    lines.append(f"# 金十快讯 - {today}\n")
    lines.append(f"*生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n")
    lines.append("---\n")

    # 市场快讯
    lines.append("## 📊 市场快讯\n")
    if market_news:
        for item in market_news:
            # 标准化字段名
            title = item.get("title") or item.get("name") or item.get("content", "")[:50]
            content = item.get("content") or item.get("desc") or item.get("detail", "")
            time = item.get("time") or item.get("created_at") or item.get("publish_time", "")

            lines.append(f"### {title}\n")
            if content:
                lines.append(f"{content}\n")
            if time:
                lines.append(f"*发布时间: {time}*\n")
            lines.append("\n")
    else:
        lines.append("*暂无市场快讯数据*\n\n")

    # 外汇快讯
    lines.append("\n## 💱 外汇快讯\n")
    if forex_news:
        for item in forex_news:
            # 标准化字段名
            title = item.get("title") or item.get("name") or item.get("content", "")[:50]
            content = item.get("content") or item.get("desc") or item.get("detail", "")
            time = item.get("time") or item.get("created_at") or item.get("publish_time", "")

            lines.append(f"### {title}\n")
            if content:
                lines.append(f"{content}\n")
            if time:
                lines.append(f"*发布时间: {time}*\n")
            lines.append("\n")
    else:
        lines.append("*暂无外汇快讯数据*\n\n")

    lines.append("\n---\n")
    lines.append("*数据来源: 金十数据 (https://jin10.com)*\n")

    return "".join(lines)


async def main():
    """
    主函数：获取快讯并生成markdown文档

    工作流程：
    1. 并发获取市场快讯和外汇快讯
    2. 验证和清理数据
    3. 生成Markdown文档
    4. 保存到文件
    """
    print("🚀 金十快讯获取器启动\n")
    print(f"📅 日期: {datetime.now().strftime('%Y-%m-%d')}")
    print(f"🔑 API密钥: {API_KEY[:8]}...\n")

    # 使用异步HTTP客户端并发获取数据
    async with httpx.AsyncClient() as client:
        print("📡 正在获取快讯数据...\n")

        try:
            # 并发执行，提高效率
            market_news, forex_news = await asyncio.gather(
                fetch_flash_news(client, "market"),
                fetch_flash_news(client, "forex")
            )

        except Exception as e:
            print(f"\n❌ 数据获取失败: {e}\n")
            market_news, forex_news = [], []

    # 生成Markdown文档
    print("\n📝 生成Markdown文档...")
    markdown_content = generate_markdown(market_news, forex_news)

    # 保存到文件
    today = datetime.now().strftime("%Y-%m-%d")
    output_file = f"金十{today}.md"

    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(markdown_content)

        # 输出统计信息
        market_count = len(market_news) if market_news else 0
        forex_count = len(forex_news) if forex_news else 0
        total_count = market_count + forex_count

        print(f"\n✅ 成功生成 {output_file}")
        print(f"📊 数据统计:")
        print(f"   - 市场快讯: {market_count} 条")
        print(f"   - 外汇快讯: {forex_count} 条")
        print(f"   - 总计: {total_count} 条")
        print(f"\n📄 文件大小: {len(markdown_content)} 字节")

    except IOError as e:
        print(f"\n❌ 文件写入失败: {e}\n")
    except Exception as e:
        print(f"\n❌ 未知错误: {e}\n")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断操作\n")
    except Exception as e:
        print(f"\n❌ 程序异常退出: {e}\n")
        exit(1)
