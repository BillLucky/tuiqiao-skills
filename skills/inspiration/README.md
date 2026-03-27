# 灵感生图 (Inspiration)

通过中文文字描述生成高质量效果图，支持室内设计、建筑、景观等多种场景。

## ✨ 功能特点

- **中文提示词**：直接使用中文描述创意，无需英文
- **多种比例**：支持 1:1、4:3、16:9、9:16 等常用比例
- **批量生成**：一次生成 1-4 张图片，方便比较
- **无需 Cookie**：在 AI Agent 浏览器环境中直接调用

## 🔧 安装依赖

```bash
# 仅使用 Python CLI 时
pip install requests

# 使用完整 SDK
pip install requests
```

## 🚀 快速开始

### OpenClaw Agent 环境（推荐）

在已登录推敲AI 的浏览器中，直接调用 API：

```javascript
// 1. 创建任务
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

// 2. 轮询直到完成
for (let i = 0; i < 45; i++) {
    await new Promise(r => setTimeout(r, 2000));
    const rec = await fetch('/api/v1/images/records/lately', { credentials: 'include' });
    const json = await rec.json();
    const record = json.data.records.find(r => r.id === taskId);
    if (record?.status === 'COMPLETED') {
        console.log('图片URL:', record.generatedImages.map(img => img.imageUrl));
        break;
    }
}
```

### Python CLI

```bash
export TUIQIAO_COOKIE="你的Cookie字符串"

python3 scripts/generate.py "现代极简风格客厅 大落地窗" --ratio 4:3 --count 2
```

### Python SDK

```python
import sys
sys.path.insert(0, 'src')

from tuiqiao import ImageGenerator

gen = ImageGenerator(cookie="your_cookie_here")
images = gen.generate("日式枯山水庭院", ratio="16:9", count=2)

for img in images:
    print(img.url)  # 原图 URL
```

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

## ⚠️ 注意事项

1. **生成时间**：通常 20-60 秒完成，请耐心等待
2. **轮询间隔**：建议 2-3 秒，过于频繁可能导致限流
3. **SSE 不靠谱**：不要用 SSE EventSource 获取图片 URL，SSE COMPLETED 时 data 通常为 null，图片 URL 需要从 `records/lately` 获取
4. **积分消耗**：每次生成消耗相应积分

## 🔗 相关链接

- [推敲AI 官网](https://tuiqiao.art)
- [OpenClaw 文档](https://docs.openclaw.ai)
