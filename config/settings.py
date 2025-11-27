"""
配置管理模块
"""

import os
from pydantic import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置类"""
    
    # 金十API配置
    jin10_api_key: str = "h2apjTq8QD6UdYPTl0b4l"
    jin10_base_url: str = "https://open.jin10.com"
    
    # 服务器配置
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False
    
    # 数据库配置
    database_url: str = "sqlite:///./data/agenttrader.db"
    
    # 日志配置
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
