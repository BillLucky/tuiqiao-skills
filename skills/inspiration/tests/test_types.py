import sys
from pathlib import Path

# 确保 src 在路径中
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from tuiqiao.types import RATIO_MAP, GeneratedImage, GenerationOptions


def test_ratio_map():
    """测试比例映射表"""
    assert "1:1" in RATIO_MAP
    assert "4:3" in RATIO_MAP
    assert "16:9" in RATIO_MAP
    assert "9:16" in RATIO_MAP

    assert RATIO_MAP["1:1"] == (1024, 1024)
    assert RATIO_MAP["4:3"] == (1152, 864)
    assert RATIO_MAP["16:9"] == (1344, 756)
    assert RATIO_MAP["9:16"] == (576, 1024)


def test_generated_image():
    """测试 GeneratedImage 数据类"""
    img = GeneratedImage(
        id=123,
        url="https://example.com/image.png",
        thumbnail="https://example.com/thumb.png",
        width=1024,
        height=768,
    )
    assert img.id == 123
    assert img.url == "https://example.com/image.png"
    assert img.width == 1024
    assert img.height == 768


def test_generation_options():
    """测试 GenerationOptions 数据类"""
    opts = GenerationOptions(prompt="测试提示词", ratio="4:3", count=2)
    assert opts.prompt == "测试提示词"
    assert opts.ratio == "4:3"
    assert opts.count == 2
    assert opts.negative_prompt is None
