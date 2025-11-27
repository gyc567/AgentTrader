#!/bin/bash

# AgentTrader 启动脚本

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}"
echo "╔════════════════════════════════════════════════════╗"
echo "║                                                    ║"
echo "║        AgentTrader 智能交易代理系统                ║"
echo "║                                                    ║"
echo "╚════════════════════════════════════════════════════╝"
echo -e "${NC}"

# 检查Python版本
python_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
required_version="3.9"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo -e "${RED}错误: 需要Python 3.9或更高版本，当前版本: $python_version${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Python版本检查通过: $python_version${NC}"

# 检查虚拟环境
if [ -z "$VIRTUAL_ENV" ]; then
    echo -e "${YELLOW}警告: 未检测到虚拟环境，建议使用虚拟环境${NC}"
    read -p "是否继续? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# 检查环境变量文件
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}未找到.env文件，从.env.example创建${NC}"
    cp .env.example .env
    echo -e "${YELLOW}请编辑.env文件并配置API密钥${NC}"
fi

# 安装依赖
echo -e "${BLUE}检查依赖...${NC}"
if [ -f "requirements.txt" ]; then
    pip install -q -r requirements.txt
    echo -e "${GREEN}✓ 依赖安装完成${NC}"
else
    echo -e "${RED}错误: 未找到requirements.txt${NC}"
    exit 1
fi

# 运行测试
echo -e "${BLUE}运行测试...${NC}"
if command -v pytest &> /dev/null; then
    pytest -q tests/ || echo -e "${YELLOW}警告: 测试未通过${NC}"
else
    echo -e "${YELLOW}警告: pytest未安装，跳过测试${NC}"
fi

# 创建数据目录
mkdir -p data

# 启动服务
echo -e "${GREEN}启动AgentTrader服务...${NC}"
echo -e ""
echo -e "API文档: ${BLUE}http://localhost:8000/docs${NC}"
echo -e "健康检查: ${BLUE}http://localhost:8000/health${NC}"
echo -e ""

python3 main.py
