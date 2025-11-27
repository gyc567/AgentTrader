#!/usr/bin/env python3
"""
金十快讯获取器 - 智能适配版本
尝试多种API调用方式，自动适配正确的接口
"""

import asyncio
import json
from datetime import datetime
from pathlib import Path
import httpx

# 配置
API_KEY = "h2apjTq8QD6UdYPTl0b4l"
BASE_URL = "https://open.jin10.com"

# 尝试多种API调用方式
API_STRATEGIES = [
    # 策略1: Bearer token + /api/flash/market
    {
        "name": "Bearer策略1",
        "url": "https://open.jin10.com/api/flash/market",
        "headers": {"Authorization": f"Bearer {API_KEY}", "Accept": "application/json"},
        "params": {}
    },
    # 策略2: access_token查询参数
    {
        "name": "Query策略",
        "url": "https://open.jin10.com/api/flash/market",
        "headers": {"Accept": "application/json"},
        "params": {"access_token": API_KEY}
    },
    # 策略3: X-API-KEY header
    {
        "name": "X-API-KEY策略",
        "url": "https://open.jin10.com/api/flash/market",
        "headers": {"X-API-KEY": API_KEY, "Accept": "application/json"},
        "params": {}
    },
    # 策略4: 不带/api前缀
    {
        "name": "直接路径",
        "url": "https://open.jin10.com/flash/market",
        "headers": {"Authorization": f"Bearer {API_KEY}", "Accept": "application/json"},
        "params": {}
    },
    # 策略5: data路径
    {
        "name": "Data路径",
        "url": "https://open.jin10.com/data/flash/market",
        "headers": {"Authorization": f"Bearer {API_KEY}", "Accept": "application/json"},
        "params": {}
    },
]

async def test_api_strategy(client, strategy, category="market"):
    """测试单个API策略"""
    url = strategy["url"].replace("market", category)
    headers = strategy["headers"].copy()
    
    try:
        print(f"  尝试 {strategy['name']}...")
        resp = await client.get(
            url,
            headers=headers,
            params=strategy["params"],
            timeout=httpx.Timeout(10.0)
        )
        
        content_type = resp.headers.get("content-type", "")
        
        # 检查是否返回JSON
        if "application/json" in content_type:
            try:
                data = resp.json()
                print(f"  ✅ {strategy['name']} 成功! 响应类型: {type(data).__name__}")
                
                # 尝试提取数据
                if isinstance(data, dict):
                    if "data" in data:
                        return data["data"]
                    elif "list" in data:
                        return data["list"]
                    elif "items" in data:
                        return data["items"]
                    elif "result" in data:
                        return data["result"]
                    return data
                elif isinstance(data, list):
                    return data
                else:
                    print(f"  ⚠️ 响应格式未识别: {type(data)}")
                    return []
                    
            except json.JSONDecodeError:
                print(f"  ⚠️ {strategy['name']} JSON解析失败")
                return []
        
        elif "text/html" in content_type:
            print(f"  ⚠️ {strategy['name']} 返回HTML (可能需要登录)")
            return []
        else:
            print(f"  ⚠️ {strategy['name']} 返回: {content_type}")
            return []
            
    except httpx.TimeoutException:
        print(f"  ⏱️ {strategy['name']} 超时")
        return []
    except httpx.RequestError as e:
        print(f"  🌐 {strategy['name']} 网络错误: {e}")
        return []
    except Exception as e:
        print(f"  ❌ {strategy['name']} 未知错误: {e}")
        return []

async def fetch_flash_news_smart(client, category):
    """智能获取快讯，尝试多种策略"""
    print(f"\n🔍 正在寻找{category}快讯的正确API...\n")
    
    for strategy in API_STRATEGIES:
        data = await test_api_strategy(client, strategy, category)
        if data:
            print(f"  💡 找到可用API: {strategy['name']}")
            return data
    
    print(f"  ❌ 所有策略均失败")
    return []

def generate_markdown(market_news, forex_news):
    """生成Markdown文档"""
    today = datetime.now().strftime("%Y-%m-%d")
    
    lines = []
    lines.append(f"# 金十快讯 - {today}\n")
    lines.append(f"*生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n")
    lines.append("---\n\n")
    
    # 市场快讯
    lines.append("## 📊 市场快讯\n")
    if market_news:
        count = 0
        for item in market_news:
            count += 1
            if count > 20:  # 限制显示20条
                lines.append(f"\n*显示前20条，共{len(market_news)}条快讯*\n")
                break
                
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
        count = 0
        for item in forex_news:
            count += 1
            if count > 20:  # 限制显示20条
                lines.append(f"\n*显示前20条，共{len(forex_news)}条快讯*\n")
                break
                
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
    """主函数"""
    print("=" * 60)
    print("🚀 金十快讯获取器 - 智能适配版本")
    print("=" * 60)
    print(f"\n📅 日期: {datetime.now().strftime('%Y-%m-%d')}")
    print(f"🔑 API密钥: {API_KEY[:8]}...")
    print(f"🔍 策略数量: {len(API_STRATEGIES)}")
    
    async with httpx.AsyncClient() as client:
        print("\n" + "=" * 60)
        print("📡 开始智能探测API...")
        print("=" * 60)
        
        # 并发获取
        market_news, forex_news = await asyncio.gather(
            fetch_flash_news_smart(client, "market"),
            fetch_flash_news_smart(client, "forex")
        )
    
    # 生成文档
    print("\n" + "=" * 60)
    print("📝 生成Markdown文档...")
    print("=" * 60)
    
    markdown_content = generate_markdown(market_news, forex_news)
    
    today = datetime.now().strftime("%Y-%m-%d")
    output_file = f"金十{today}.md"
    
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(markdown_content)
        
        market_count = len(market_news) if market_news else 0
        forex_count = len(forex_news) if forex_news else 0
        total_count = market_count + forex_count
        
        print(f"\n✅ 成功生成 {output_file}")
        print(f"\n📊 数据统计:")
        print(f"   - 市场快讯: {market_count} 条")
        print(f"   - 外汇快讯: {forex_count} 条")
        print(f"   - 总计: {total_count} 条")
        print(f"\n📄 文件大小: {len(markdown_content)} 字节")
        
        if total_count > 0:
            print(f"\n💡 提示: API调用成功!")
        else:
            print(f"\n⚠️ 未获取到数据，可能原因:")
            print(f"   1. API密钥未激活或已过期")
            print(f"   2. 需要登录金十开放平台")
            print(f"   3. API调用方式发生变化")
            print(f"\n请访问 https://open.jin10.com 查看最新文档")
        
    except Exception as e:
        print(f"\n❌ 文件写入失败: {e}\n")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断操作\n")
    except Exception as e:
        print(f"\n❌ 程序异常: {e}\n")
