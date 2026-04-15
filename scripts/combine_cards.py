#!/usr/bin/env python3
"""
combine_cards.py — 将三张塔罗牌图像水平拼接为一张图
用法：python3 combine_cards.py <card1.jpg> <card2.jpg> <card3.jpg> [output.jpg]
依赖：pip install Pillow
"""

import sys
from PIL import Image


def combine_cards(card_paths, output_path="reading.jpg"):
    images = [Image.open(p).convert("RGB") for p in card_paths]

    # 统一高度，等比缩放
    target_height = min(img.height for img in images)
    resized = []
    for img in images:
        ratio = target_height / img.height
        new_width = int(img.width * ratio)
        resized.append(img.resize((new_width, target_height), Image.LANCZOS))

    # 水平拼接，加 12px 间距，深色背景
    gap = 12
    total_width = sum(img.width for img in resized) + gap * (len(resized) - 1)
    canvas = Image.new("RGB", (total_width, target_height), (20, 20, 20))

    x = 0
    for img in resized:
        canvas.paste(img, (x, 0))
        x += img.width + gap

    canvas.save(output_path, quality=90)
    print(f"已生成：{output_path}（{canvas.width} × {canvas.height} px）")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) < 3:
        print("用法：python3 combine_cards.py <card1> <card2> <card3> [output.jpg]")
        sys.exit(1)
    output = args[3] if len(args) >= 4 else "reading.jpg"
    combine_cards(args[:3], output)
