"""
推敲AI API 客户端
"""

import os
import json
import time
import urllib.request
import urllib.error
import socket
from typing import Optional, List, Dict, Any

from .types import GeneratedImage, RATIO_MAP

BASE_URL = "https://tuiqiao.art"
API_BASE = f"{BASE_URL}/api/v1"


class TuiqiaoAPI:
    """推敲AI API 客户端"""

    def __init__(self, cookie: Optional[str] = None):
        """
        Args:
            cookie: 登录 Cookie，不提供则需要浏览器自动化环境
        """
        self.cookie = cookie or os.environ.get("TUIQIAO_COOKIE", "").strip()

    def _build_headers(self) -> Dict[str, str]:
        return {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    def _parse_cookie(self, cookie_str: str) -> Dict[str, str]:
        """解析 Cookie 字符串为字典"""
        result = {}
        for part in cookie_str.split(";"):
            part = part.strip()
            if "=" in part:
                name, value = part.split("=", 1)
                result[name.strip()] = value.strip()
        return result

    def create_task(
        self,
        prompt: str,
        ratio: str = "4:3",
        count: int = 2,
        negative_prompt: Optional[str] = None,
    ) -> int:
        """
        创建生图任务，返回 taskId
        """
        if ratio not in RATIO_MAP:
            raise ValueError(f"不支持的比例: {ratio}，支持: {list(RATIO_MAP.keys())}")

        width, height = RATIO_MAP[ratio]
        payload = {
            "prompt": prompt,
            "ratio": ratio,
            "width": width,
            "height": height,
            "count": count,
            "type": "INSPIRATION",
            "modelId": 8889,
            "promptImageUrl": None,
            "underImageUrl": None,
            "negativePrompt": negative_prompt,
        }

        cookies = self._parse_cookie(self.cookie) if self.cookie else {}

        import urllib.request
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            f"{API_BASE}/images/generate/new",
            data=data,
            headers={**self._build_headers(), **{"Cookie": self.cookie}},
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read())

        if result.get("code") != 200:
            raise Exception(f"创建任务失败: {result.get('message')}")

        return result["data"]["id"]

    def wait_sse(self, task_id: int, max_wait: int = 90) -> str:
        """
        轮询 SSE 端点直到任务完成，返回最终状态（COMPLETED / FAILED）
        """
        sse_url = f"{API_BASE.replace(BASE_URL, BASE_URL)}/images/event/generate/{task_id}"
        # SSE 需要直连，不能走代理
        socket.setdefaulttimeout(30)
        start = time.time()
        last_status = None

        while time.time() - start < max_wait:
            elapsed = int(time.time() - start)
            try:
                req = urllib.request.Request(
                    f"{BASE_URL}/api/v1/images/event/generate/{task_id}",
                    headers={"Accept": "text/event-stream", "Cache-Control": "no-cache"},
                )
                with urllib.request.urlopen(req, timeout=5) as resp:
                    chunk = resp.read(2000)
                    if not chunk:
                        continue
                    text = chunk.decode("utf-8", errors="ignore")
                    for line in text.split("\n"):
                        line = line.strip()
                        if line.startswith("data:"):
                            try:
                                event_data = json.loads(line[5:].strip())
                                status = event_data.get("status")
                                if status:
                                    if status != last_status:
                                        print(f"\r   [{elapsed}s] {status}", end="", flush=True)
                                        last_status = status
                                    if status in ("COMPLETED", "FAILED"):
                                        print()
                                        return status
                            except json.JSONDecodeError:
                                pass
            except Exception:
                pass
            time.sleep(2)

        raise Exception(f"等待超时（{max_wait}s）")

    def get_record(self, task_id: int) -> Optional[Dict[str, Any]]:
        """从 records/lately 获取任务记录"""
        if not self.cookie:
            raise Exception("需要 Cookie 认证，请设置 TUIQIAO_COOKIE 环境变量")

        import urllib.request
        req = urllib.request.Request(
            f"{API_BASE}/images/records/lately",
            headers={"Accept": "application/json", "Cookie": self.cookie},
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read())

        if result.get("code") != 200:
            raise Exception(f"查询记录失败: {result.get('message')}")

        records = result.get("data", {}).get("records", [])
        return next((r for r in records if r["id"] == task_id), None)

    def get_images(self, task_id: int) -> List[GeneratedImage]:
        """获取生成好的图片列表"""
        record = self.get_record(task_id)
        if not record:
            raise Exception(f"未找到任务 {task_id}")

        if record["status"] != "COMPLETED":
            raise Exception(f"任务未完成，当前状态: {record['status']}")

        return [
            GeneratedImage(
                id=img["id"],
                url=img["imageUrl"],
                thumbnail=img.get("thumbnailUrl"),
                width=img["width"],
                height=img["height"],
            )
            for img in record.get("generatedImages", [])
        ]
