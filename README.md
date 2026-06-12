# 二手闲置交易平台

B2603组 · 软件工程课程项目

## 技术栈

| 层 | 技术 |
|----|------|
| 前端 | Angular 17 + Angular Material + RxJS |
| 后端 | Flask 3.x + Celery + Flask-SocketIO |
| 数据库 | MySQL 8.0 |
| 缓存 | Redis 7 |
| 搜索 | Elasticsearch 8.x |
| 消息队列 | RabbitMQ 3.12 |
| 存储 | 阿里云OSS |

## 快速启动

```bash
# 启动所有中间件
cd docker && docker-compose up -d

# 后端
cd backend
pip install -r requirements.txt
python run.py

# 前端
cd frontend
npm install
ng serve
```

## 分支说明

| 分支 | 模块 | 负责人 |
|------|------|--------|
| `feature/user-auth` | 用户认证 | 高誉誉 |
| `feature/product-search` | 商品搜索 | 柯修远 |
| `feature/transaction` | 交易支付 | 郭光达 |
| `feature/im-notify` | IM通知 | 雷泽灏 |
| `feature/community` | 社区广场 | 余可源 |
| `feature/ai-recommend` | AI推荐 | 余可源 |

## 协作规范

- main 分支受保护，通过 PR 合并
- PR 需至少 1 人 Review
- 接口以 Swagger 契约为准
- 每日推送代码
