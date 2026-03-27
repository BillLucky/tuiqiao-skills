# 推敲AI (tuiqiao.art) 灵感生图 Skill

通过 tuiqiao.art 的 API 直接调用「灵感生图」能力。

---

## 核心 API

| 操作 | 方法 | 路径 |
|------|------|------|
| 创建任务 | POST | `/api/v1/images/generate/new` |
| 查询最近记录 | GET | `/api/v1/images/records/lately` |

### records/lately 响应结构

```json
{
  "code": 200,
  "data": {
    "records": [{
      "id": 28018,
      "prompt": "提示词",
      "ratio": "4:3",
      "width": 1024,
      "height": 768,
      "count": 2,
      "status": "COMPLETED",
      "type": "INSPIRATION",
      "modelOutwardName": "灵感生图",
      "generatedImages": [{
        "id": 29016,
        "imageUrl": "https://tuiqiao.art/picture/original/ai-design-prod/...",
        "width": 1024,
        "height": 768
      }]
    }]
  }
}
```

---

## 高效工作流（只需3步）

1. **创建任务** → POST `/api/v1/images/generate/new`，拿到 `taskId`
2. **轮询记录** → GET `/api/v1/images/records/lately`，检查 `records[0].id === taskId && status === "COMPLETED"`
3. **下载图片** → 从 `generatedImages[].imageUrl` 直接拿 URL 下载

### 创建任务请求体

```json
{
  "prompt": "日本冲绳 海岛风 coworking space",
  "ratio": "4:3",
  "width": 1152,
  "height": 864,
  "count": 1,
  "type": "INSPIRATION",
  "modelId": 8889,
  "promptImageUrl": null,
  "underImageUrl": null,
  "negativePrompt": null
}
```

### 比例映射

| ratio | width | height |
|-------|-------|--------|
| 1:1 | 1024 | 1024 |
| 16:9 | 1344 | 756 |
| 4:3 | 1152 | 864 |
| 3:2 | 1152 | 768 |
| 2:3 | 768 | 1152 |
| 3:4 | 864 | 1152 |
| 9:16 | 576 | 1024 |

---

## 认证方式

### 方式一：浏览器自动化（✅ 推荐）

在已登录的浏览器中执行 JavaScript，无需提取 Cookie：

```javascript
// 创建任务
const resp = await fetch('/api/v1/images/generate/new', {
    method: 'POST',
    credentials: 'include',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload)
});
const { data: { id: taskId } } = await resp.json();

// 轮询 records/lately 直到完成
for (let i = 0; i < 30; i++) {
    const rec = await fetch('/api/v1/images/records/lately', { credentials: 'include' });
    const json = await rec.json();
    const record = json.data.records.find(r => r.id === taskId);
    if (record?.status === 'COMPLETED') {
        console.log('图片URL:', record.generatedImages.map(img => img.imageUrl));
        break;
    }
    await new Promise(r => setTimeout(r, 2000));
}
```

### 方式二：Cookie 环境变量

```bash
export TUIQIAO_COOKIE="你的Cookie字符串"
```

---

## 注意事项

- **不要用 SSE** — SSE 流不可靠，且 COMPLETED 时 data 可能为 null
- **用 records/lately** — 数据完整，包含所有图片 URL，无需额外解析
- **轮询间隔 2-3 秒** — 生成通常 20-60 秒完成
- **超时 90 秒** — 超过则放弃
