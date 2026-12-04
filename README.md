# Ecommerce ETL Pipeline (电商数据自动化管道工程)

## 📌 项目简介
基于 Python、Pandas 与 MySQL 构建的模块化 ETL（Extract-Transform-Load）数据管道。针对近 10 万行真实电商脏数据，实现流式分块处理、增量入库、以及基于 Pytest 框架的数据质量校验（DQC），具备高可用性与生产级排障能力。

## 📁 项目目录架构
```text
Ecommerce-ETL-Pipeline/
├── config/                 # 配置隔离 (数据库信息、路径)
├── src/                    # 核心业务代码
│   ├── extract.py          # 数据抽取 (Chunksize流式读取)
│   ├── transform.py        # 数据清洗 (格式转换与DQC断言拦截)
│   ├── load.py             # 数据加载 (增量Append入库)
│   └── pipeline.py         # 任务流编排与日志监控
├── tests/                  # 自动化测试 (Pytest)
│   └── test_dqc.py         # 数据质量校验测试用例
├── main.py                 # 主程序入口
└── requirements.txt        # 依赖清单