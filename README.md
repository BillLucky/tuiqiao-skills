# tuiqiao-skills

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

> [推敲AI](https://tuiqiao.art) OpenClaw Skills 开源集合 — 让 AI Agent 自动调用灵感生图能力

本仓库包含[推敲AI](https://tuiqiao.art)的 OpenClaw Skills 实现，方便 AI Agent 通过自然语言生成效果图。

## 🎯 什么是推敲AI？

[推敲AI](https://tuiqiao.art) 是一款 AI 灵感生图产品，通过文字描述生成高质量室内设计、建筑、景观效果图。

- 输入中文创意描述，生成效果图
- 支持多种图片比例（4:3、16:9、1:1、9:16 等）
- 支持一次生成多张图片
- 适合室内设计、建筑方案、景观规划等场景

## 📦 包含的 Skills

### 🖼️ [灵感生图 (inspiration)](skills/inspiration/) — 主力 Skill

通过文字描述生成效果图，是本仓库的核心 Skill。

## 🤖 AI Agent 自动安装指南

AI Agent（如 OpenClaw）可完全根据此 README 自动完成安装和调用。

### 第一步：克隆仓库

```bash
git clone https://github.com/BillLucky/tuiqiao-skills.git
cd tuiqiao-skills
```

### 第二步：复制 Skill 到 Agent 目录

```bash
cp -r skills/inspiration ~/Library/Application\ Support/LobsterAI/SKILLs/tuiqiao_inspiration
```

### 第三步：在 Agent 中直接使用

安装完成后，在已登录 tuiqiao.art 的浏览器环境中，直接调用 API：

```
请帮我用推敲AI生成 2 张"东北大山里别墅 大雪纷飞 咖啡厅 视野好"的图片，比例 4:3
```

Agent 会自动执行以下流程：

**1. 创建任务**

```javascript
const resp = await fetch('/api/v1/images/generate/new', {
    method: 'POST',
    credentials: 'include',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
        prompt: "东北大山里 别墅 大雪纷飞 咖啡厅 视野好",
        ratio: "4:3",
        width: 1152,
        height: 864,
        count: 2,
        type: "INSPIRATION",
        modelId: 8889,
        promptImageUrl: null,
        underImageUrl: null,
        negativePrompt: null,
    })
});
const taskId = (await resp.json()).data.id;
```

**2. 轮询直到完成**

```javascript
for (let i = 0; i < 45; i++) {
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

**3. 返回图片给用户**

### 使用效果示例

给 AI 的指令：
![给 AI 的指令](assets/agent-instruction.png)

生成的图片：
![生成结果](assets/agent-result.png)

---

## 📐 支持的图片比例

| 比例 | 尺寸 | 适用场景 |
|------|------|----------|
| 1:1 | 1024×1024 | 方形构图、社交媒体 |
| 16:9 | 1344×756 | 宽屏、横向全景 |
| 4:3 | 1152×864 | 横向构图（默认） |
| 3:2 | 1152×768 | 横向构图 |
| 2:3 | 768×1152 | 竖向构图 |
| 3:4 | 864×1152 | 竖向构图 |
| 9:16 | 576×1024 | 手机壁纸、竖向海报 |

## 📝 提示词技巧

效果好的提示词通常包含以下要素：

- **主体**：别墅、住宅、咖啡厅、民宿等
- **风格**：现代极简、日式、北欧、中式等
- **环境**：大山里、湖边、海岛、城市等
- **细节**：大雪纷飞、大落地窗、木质地板等
- **氛围**：视野好、温馨、宁静等

**示例：**

```
东北大山里 别墅 大雪纷飞 咖啡厅 视野好
日式枯山水庭院 静谧 禅意 砂石 青苔
现代极简客厅 大落地窗 木质地板 北欧风
海边悬崖民宿 夕阳 无限视野 简约白色
```

## 💻 本地 CLI 使用

```bash
export TUIQIAO_COOKIE="你的Cookie字符串"
pip install requests

python3 skills/inspiration/scripts/generate.py "日式枯山水庭院" --ratio 16:9 --count 2
```

## 🏗️ 仓库结构

```
tuiqiao-skills/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── assets/                    # 示例图片
│   ├── agent-instruction.png  # AI 指令示例
│   └── agent-result.png       # 生成结果示例
├── .github/workflows/
│   └── test.yml               # CI 自动测试
└── skills/
    └── inspiration/            # 灵感生图 Skill
        ├── SKILL.md            # OpenClaw Skill 定义
        ├── README.md           # Skill 详细文档
        ├── src/tuiqiao/        # Python SDK
        │   ├── api.py          # API 客户端
        │   ├── generator.py    # 生成引擎
        │   └── types.py        # 类型定义
        ├── scripts/
        │   └── generate.py     # CLI 工具
        └── tests/              # 单元测试
```

## ⚠️ 注意事项

1. **生成时间**：通常 20-60 秒完成
2. **轮询间隔**：建议 2-3 秒，过于频繁可能限流
3. **SSE 不靠谱**：SSE COMPLETED 时 data 通常为 null，图片 URL 需从 `records/lately` 获取
4. **积分消耗**：每次生成消耗相应积分

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！新增推敲功能 Skill 只需在 `skills/` 下创建子目录即可。

详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 📄 License

MIT License - 详见 [LICENSE](LICENSE) 文件。
