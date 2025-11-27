# AgentTrader 快速开始指南

## 🚀 快速启动

### 方法一：使用启动脚本 (推荐)

```bash
# 克隆项目
git clone <repository-url>
cd AgentTrader

# 运行启动脚本
./scripts/run.sh
```

### 方法二：手动启动

```bash
# 1. 安装Python依赖
pip install -r requirements.txt

# 2. 配置环境变量
cp .env.example .env
# 编辑 .env 文件，确保API密钥正确

# 3. 启动服务
python main.py

# 4. 打开浏览器访问
# API文档: http://localhost:8000/docs
# 健康检查: http://localhost:8000/health
```

### 方法三：Docker启动

```bash
# 构建并启动服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

## 📖 使用示例

### 1. 获取市场快讯

```bash
curl -X GET "http://localhost:8000/news/market?limit=10" \
  -H "Authorization: Bearer h2apjTq8QD6UdYPTl0b4l"
```

### 2. 获取特定市场类型的快讯

```bash
curl -X GET "http://localhost:8000/news/market?market_type=forex&limit=20" \
  -H "Authorization: Bearer h2apjTq8QD6UdYPTl0b4l"
```

### 3. 获取商品快讯

```bash
curl -X GET "http://localhost:8000/news/commodity?commodity_type=gold&limit=10" \
  -H "Authorization: Bearer h2apjTq8QD6UdYPTl0b4l"
```

### 4. 获取外汇快讯

```bash
curl -X GET "http://localhost:8000/news/forex?currency_pair=EURUSD&limit=10" \
  -H "Authorization: Bearer h2apjTq8QD6UdYPTl0b4l"
```

### 5. 搜索快讯

```bash
curl -X GET "http://localhost:8000/news/search?keyword=美联储&limit=10" \
  -H "Authorization: Bearer h2apjTq8QD6UdYPTl0b4l"
```

## 🧪 运行测试

```bash
# 运行所有测试
pytest

# 运行特定测试文件
pytest tests/test_api.py

# 运行测试并查看覆盖率
pytest --cov=src
```

## 📝 项目结构

```
AgentTrader/
├── src/                  # 源代码
│   ├── api.py           # FastAPI路由
│   ├── client.py        # 金十API客户端
│   └── models.py        # 数据模型
├── config/              # 配置模块
│   └── settings.py      # 设置配置
├── tests/               # 测试代码
│   ├── test_api.py      # API测试
│   └── test_models.py   # 模型测试
├── docs/                # 文档
│   ├── openapi.yaml     # OpenAPI规范
│   └── 功能提案文档.md   # 详细功能文档
├── scripts/             # 脚本
│   └── run.sh           # 启动脚本
├── main.py              # 主程序入口
├── requirements.txt     # Python依赖
├── Dockerfile          # Docker配置
└── docker-compose.yml  # Docker Compose配置
```

## 🔧 配置说明

### 环境变量

| 变量名 | 默认值 | 说明 |
|--------|--------|------|
| JIN10_API_KEY | h2apjTq8QD6UdYPTl0b4l | 金十API密钥 |
| JIN10_BASE_URL | https://open.jin10.com | API基础URL |
| HOST | 0.0.0.0 | 服务器主机 |
| PORT | 8000 | 服务器端口 |
| DEBUG | False | 调试模式 |
| DATABASE_URL | sqlite:///./data/agenttrader.db | 数据库连接 |
| LOG_LEVEL | INFO | 日志级别 |

### API密钥配置

1. 复制环境变量文件:
   ```bash
   cp .env.example .env
   ```

2. 编辑`.env`文件:
   ```bash
   JIN10_API_KEY=你的API密钥
   ```

## 📚 更多信息

- [详细功能文档](docs/功能提案文档.md)
- [OpenAPI文档](docs/openapi.yaml)
- [API文档(在线)](http://localhost:8000/docs)

## ❓ 常见问题

### Q: 如何更换API密钥？

A: 编辑`.env`文件中的`JIN10_API_KEY`字段，然后重启服务。

### Q: 如何自定义端口？

A: 修改`.env`文件中的`PORT`字段，或通过命令行参数指定：
   ```bash
   python main.py --port 9000
   ```

### Q: 如何查看详细日志？

A: 修改`.env`文件中的`LOG_LEVEL`为`DEBUG`：
   ```bash
   LOG_LEVEL=DEBUG
   ```

### Q: Docker启动失败怎么办？

A: 检查Docker和Docker Compose是否正确安装，并确保端口8000未被占用：
   ```bash
   docker-compose down
   docker-compose up --build
   ```

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License
