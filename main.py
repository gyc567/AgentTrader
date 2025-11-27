#!/usr/bin/env python3
"""
AgentTrader 主程序入口
"""

import uvicorn
from src.api import app
from config.settings import settings


if __name__ == "__main__":
    print(f"""
    ╔════════════════════════════════════════════════════╗
    ║                                                    ║
    ║        AgentTrader 智能交易代理系统                ║
    ║                                                    ║
    ║        基于金十数据的实时市场快讯服务               ║
    ║                                                    ║
    ╚════════════════════════════════════════════════════╝
    
    🔗 API文档: http://localhost:{settings.port}/docs
    📊 健康检查: http://localhost:{settings.port}/health
    """)
    
    uvicorn.run(
        "src.api:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )
