from dataclasses import dataclass
from typing import Optional, List


@dataclass
class GeneratedImage:
    id: int
    url: str
    thumbnail: Optional[str]
    width: int
    height: int


@dataclass
class GenerationOptions:
    prompt: str
    ratio: str = "4:3"
    count: int = 2
    negative_prompt: Optional[str] = None
    prompt_image_url: Optional[str] = None
    under_image_url: Optional[str] = None


# 比例 → 尺寸映射
RATIO_MAP = {
    "1:1":   (1024, 1024),
    "16:9":  (1344, 756),
    "4:3":   (1152, 864),
    "3:2":   (1152, 768),
    "2:3":   (768, 1152),
    "3:4":   (864, 1152),
    "9:16":  (576, 1024),
}
