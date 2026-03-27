# tuiqiao-skills

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

> 推敲AI（tuiqiao.art）OpenClaw Skills 开源集合

本仓库包含 [推敲AI](https://tuiqiao.art) 的 OpenClaw Skills 实现，方便 AI Agent 调用推敲的灵感生图能力。

## 🎯 什么是推敲AI？

[推敲AI](https://tuiqiao.art) 是一款 AI 灵感生图产品，支持通过文字描述生成高质量室内设计、建筑、景观等效果图。

**核心能力：**
- 输入创意描述（中文），生成效果图
- 支持多种图片比例（4:3、16:9、1:1、9:16 等）
- 支持一次生成多张图片
- 适合室内设计、建筑方案、景观规划等场景

## 📦 包含的 Skills

### 🖼️ [灵感生图 (inspiration)](skills/inspiration/)

通过文字描述生成效果图，是本仓库的第一个 Skill。

<details>
<summary><b>快速开始</b></summary>

**在 OpenClaw Agent 中使用（无需 Cookie）：**

```javascript
// 在已登录 tuiqiao.art 的浏览器环境中执行
const resp = await fetch('/api/v1/images/generate/new', {
    method: 'POST',
    credentials: 'include',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
        prompt: "现代极简风格客厅 大落地窗 木质地板",
        ratio: "4:3",
        width: 1152,
        height: 864,
        count: 2,
        type: "INSPIRATION",
        modelId: 8889,
    })
});
const { data: { id: taskId } } = await resp.json();

// 轮询直到完成
for (let i = 0; i < 30; i++) {
    await new Promise(r => setTimeout(r, 2000));
    const rec = await fetch('/api/v1/images/records/lately', { credentials: 'include' });
    const json = await rec.json();
    const record = json.data.records.find(r => r.id === taskId);
    if (record?.status === 'COMPLETED') {
        console.log(record.generatedImages.map(img => img.imageUrl));
        break;
    }
}
```

**使用 Python CLI：**

```bash
export TUIQIAO_COOKIE="你的Cookie字符串"
pip install requests

python3 skills/inspiration/scripts/generate.py "日式枯山水庭院" --ratio 16:9 --count 2
```

</details>

## 🏗️ 仓库结构

```
tuiqiao-skills/
├── README.md
├── LICENSE
├── skills/                      # 各 Skill 目录
│   └── inspiration/              # 灵感生图 Skill
│       ├── SKILL.md             # OpenClaw Skill 定义
│       ├── README.md            # Skill 详细文档
│       ├── src/tuiqiao/         # Python SDK
│       │   ├── api.py           # API 客户端
│       │   ├── generator.py     # 生成引擎
│       │   └── types.py         # 类型定义
│       ├── scripts/
│       │   └── generate.py      # CLI 工具
│       └── tests/               # 测试用例
└── .github/workflows/           # CI/CD
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

**提交 Skill 的流程：**

1. Fork 本仓库
2. 创建新 Skill 目录 `skills/<your-skill>/`
3. 包含 `SKILL.md`、`README.md` 和实现代码
4. 提交 PR

详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 📄 License

MIT License - 详见 [LICENSE](LICENSE) 文件。
