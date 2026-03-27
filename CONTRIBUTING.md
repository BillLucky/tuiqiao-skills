# 贡献指南

感谢你愿意为 tuiqiao-skills 贡献力量！🎉

## 如何贡献

### 报告问题

通过 [GitHub Issues](https://github.com/BillLucky/tuiqiao-skills/issues) 报告 bug 或提出功能请求。

### 提交 Skill

本仓库采用**技能（Skill）目录**结构，每个 Skill 是独立的功能单元。

**创建新 Skill 的步骤：**

1. Fork 本仓库
2. 在 `skills/` 目录下创建新目录，如 `skills/my-feature/`
3. 包含以下必需文件：
   - `SKILL.md` — OpenClaw Skill 定义（AI Agent 运行时读取）
   - `README.md` — 使用文档（供人类阅读）
4. 实现代码放在 `src/` 或 `scripts/` 目录
5. 添加测试（可选但推荐）
6. 提交 Pull Request

### Skill 目录结构规范

```
skills/<your-skill>/
├── SKILL.md              # 必需：Skill 定义
├── README.md             # 必需：使用文档
├── src/                  # 可选：Python SDK
│   └── your_module.py
├── scripts/              # 可选：CLI 脚本
│   └── cli.py
├── tests/                # 可选：测试用例
│   └── test_*.py
└── assets/               # 可选：示例图片等
```

### SKILL.md 规范

SKILL.md 是 OpenClaw Agent 的入口文件，应包含：

1. **功能描述**：简明扼要说明 Skill 用途
2. **API 文档**：核心接口说明
3. **使用示例**：JavaScript / Python 示例代码
4. **参数说明**：各参数的类型和含义
5. **注意事项**：认证方式、限流、错误处理等

## 代码风格

- Python 代码遵循 [PEP 8](https://pep8.org/)
- 提交前运行 `python3 -m py_compile` 检查语法
- 注释使用中文或英文均可，保持一致

## Pull Request 流程

1. Fork 并创建你的分支 (`git checkout -b feat/my-new-skill`)
2. 提交你的更改 (`git commit -m 'feat: 添加 xxx Skill'`)
3. 推送到分支 (`git push origin feat/my-new-skill`)
4. 创建 Pull Request

## 问题反馈

如有问题，欢迎通过 GitHub Issues 交流！
