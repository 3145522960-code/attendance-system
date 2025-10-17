# Office Supply Request Service

这是一个基于 [FastAPI](https://fastapi.tiangolo.com/) 的轻量级办公用品申领服务。它提供 REST API 来提交、查询以及审批办公用品申领请求，使用本地 JSON 文件进行简单持久化存储，便于在后续阶段扩展为数据库或其它后端。

## 功能特性

- ✍️ 员工提交办公用品申领请求（姓名、用品名称、数量、理由）
- 📋 查询所有申领请求及其状态
- ✅ 审批请求：通过或驳回，记录审批人及原因

## 快速开始

1. 创建并激活虚拟环境，然后安装依赖：

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. 启动开发服务器：

   ```bash
   uvicorn office_supply.app:app --reload
   ```

   默认监听 `http://127.0.0.1:8000`，可以通过 `http://127.0.0.1:8000/docs` 访问交互式 API 文档。

3. 运行自动化测试：

   ```bash
   pytest
   ```

## 项目结构

```
.
├── office_supply
│   ├── __init__.py
│   ├── app.py              # FastAPI 入口
│   ├── data/               # JSON 数据存储目录
│   ├── models.py           # 领域模型与状态
│   ├── schemas.py          # Pydantic 请求/响应模型
│   └── storage.py          # 简单的文件存储实现
├── tests
│   └── test_app.py         # 核心 API 测试
├── requirements.txt
└── README.md
```

## 后续扩展建议

- 集成用户认证与权限控制
- 将存储层替换为关系型数据库
- 增加请求搜索、导出等管理能力
