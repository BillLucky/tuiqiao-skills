"""
推敲AI 生图引擎
"""

import os
from typing import Optional, List
from .api import TuiqiaoAPI
from .types import GenerationOptions, GeneratedImage


class ImageGenerator:
    """
    图片生成器

    使用方式：

        # 方式一：Cookie 认证
        gen = ImageGenerator(cookie="your_cookie_here")
        images = gen.generate("现代极简风格客厅")

        # 方式二：浏览器自动化（无需 Cookie）
        # 在 OpenClaw 等 AI Agent 环境中使用浏览器已登录状态
        gen = ImageGenerator()
        images = gen.generate_browser("日式榻榻米茶室")
    """

    def __init__(self, cookie: Optional[str] = None):
        self.api = TuiqiaoAPI(cookie=cookie)

    def generate(
        self,
        prompt: str,
        ratio: str = "4:3",
        count: int = 2,
        negative_prompt: Optional[str] = None,
        timeout: int = 90,
    ) -> List[GeneratedImage]:
        """
        Cookie 认证方式：创建任务 → 等待 SSE → 获取图片

        Args:
            prompt: 创意描述（中文效果最佳）
            ratio: 图片比例，如 "4:3", "16:9", "1:1" 等
            count: 生成数量（1-4）
            negative_prompt: 负面提示词（可选）
            timeout: 最大等待秒数

        Returns:
            GeneratedImage 列表
        """
        print(f"🎨 生成中: {prompt}")
        print(f"   比例: {ratio} | 数量: {count}")

        task_id = self.api.create_task(prompt, ratio, count, negative_prompt)
        print(f"   任务 ID: {task_id}")

        status = self.api.wait_sse(task_id, max_wait=timeout)
        if status == "FAILED":
            raise Exception("生成失败")

        images = self.api.get_images(task_id)
        print(f"   完成！共 {len(images)} 张图片")
        return images

    def generate_browser(
        self,
        prompt: str,
        ratio: str = "4:3",
        count: int = 2,
    ) -> List[GeneratedImage]:
        """
        浏览器自动化方式（无需 Cookie）

        此方法生成 JavaScript 代码，需要在已登录的浏览器环境中执行。
        适用于 OpenClaw 等 AI Agent 平台。

        Returns:
            GeneratedImage 列表（需在浏览器环境中调用）
        """
        from .types import RATIO_MAP

        if ratio not in RATIO_MAP:
            raise ValueError(f"不支持的比例: {ratio}")

        width, height = RATIO_MAP[ratio]

        js_code = f"""
async () => {{
    const payload = {{
        prompt: {json.dumps(prompt)},
        ratio: {json.dumps(ratio)},
        width: {width},
        height: {height},
        count: {count},
        type: "INSPIRATION",
        modelId: 8889,
        promptImageUrl: null,
        underImageUrl: null,
        negativePrompt: null,
    }};

    // 创建任务
    const resp = await fetch('/api/v1/images/generate/new', {{
        method: 'POST',
        credentials: 'include',
        headers: {{ 'Content-Type': 'application/json' }},
        body: JSON.stringify(payload)
    }});
    const {{ data: {{ id: taskId }} }} = await resp.json();

    // 轮询 records/lately 直到完成
    for (let i = 0; i < 45; i++) {{
        await new Promise(r => setTimeout(r, 2000));
        const rec = await fetch('/api/v1/images/records/lately', {{ credentials: 'include' }});
        const json = await rec.json();
        const record = json.data.records.find(r => r.id === taskId);
        if (record?.status === 'COMPLETED') {{
            return record.generatedImages.map(img => img.imageUrl);
        }}
    }}
    throw new Error('超时');
}}
"""
        raise Exception(
            "generate_browser() 需要在浏览器环境中执行。\n"
            "请将以下 JavaScript 代码在已登录 tuiqiao.art 的浏览器控制台中执行：\n\n"
            + js_code
        )
