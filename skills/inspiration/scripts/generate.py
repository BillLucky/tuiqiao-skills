#!/usr/bin/env python3
"""
推敲AI 灵感生图 CLI

用法:
    python3 generate.py "现代极简风格客厅" --ratio 4:3 --count 2

环境变量:
    TUIQIAO_COOKIE - 登录后的 Cookie 字符串
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

# 将 src 目录加入路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tuiqiao import ImageGenerator
from tuiqiao.types import RATIO_MAP


def download_image(url: str, output_dir: str, filename: str) -> str:
    import urllib.request
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    req = urllib.request.Request(url)
    with urllib.request.urlopen(req, timeout=60) as resp:
        with open(filepath, "wb") as f:
            while chunk := resp.read(8192):
                f.write(chunk)
    return filepath


def main():
    parser = argparse.ArgumentParser(
        description="推敲AI 灵感生图",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
    python3 generate.py "日式枯山水庭院" --ratio 16:9 --count 2
    python3 generate.py "赛博朋克街道" --ratio 9:16 --count 4
    TUIQIAO_COOKIE="xxx" python3 generate.py "北欧极简卧室" --output ./output

支持的图片比例: 1:1, 16:9, 4:3, 3:2, 2:3, 3:4, 9:16
        """,
    )
    parser.add_argument("prompt", help="创意描述（中文效果最佳）")
    parser.add_argument("--ratio", "-r", default="4:3",
                        choices=list(RATIO_MAP.keys()),
                        help="图片比例 (default: 4:3)")
    parser.add_argument("--count", "-c", type=int, default=2,
                        choices=[1, 2, 3, 4],
                        help="生成数量 (default: 2)")
    parser.add_argument("--output", "-o", default="./output",
                        help="输出目录 (default: ./output)")
    parser.add_argument("--timeout", "-t", type=int, default=90,
                        help="最大等待秒数 (default: 90)")
    parser.add_argument("--no-download", action="store_true",
                        help="只打印图片 URL，不下载")

    args = parser.parse_args()

    cookie = os.environ.get("TUIQIAO_COOKIE", "").strip()
    if not cookie:
        print("❌ 错误：未设置 TUIQIAO_COOKIE 环境变量", file=sys.stderr)
        print("请运行: export TUIQIAO_COOKIE='你的Cookie字符串'", file=sys.stderr)
        sys.exit(1)

    gen = ImageGenerator(cookie=cookie)

    try:
        images = gen.generate(args.prompt, args.ratio, args.count, timeout=args.timeout)
    except Exception as e:
        print(f"❌ 生成失败: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"\n📸 共 {len(images)} 张图片:")
    downloaded = []
    for i, img in enumerate(images, 1):
        if args.no_download:
            print(f"   [{i}] {img.url}")
        else:
            filename = f"gen_{i:02d}.png"
            local_path = download_image(img.url, args.output, filename)
            size_kb = os.path.getsize(local_path) // 1024
            print(f"   [{i}] {local_path} ({img.width}×{img.height}, {size_kb}KB)")
            downloaded.append({
                "index": i,
                "local_path": local_path,
                "url": img.url,
                "width": img.width,
                "height": img.height,
            })

    result = {
        "success": True,
        "prompt": args.prompt,
        "ratio": args.ratio,
        "count": len(images),
        "images": downloaded or [{"url": img.url} for img in images],
        "timestamp": datetime.now().isoformat(),
    }
    print(f"\n---RESULT_JSON---\n{json.dumps(result, ensure_ascii=False, indent=2)}")


if __name__ == "__main__":
    main()
