import re

with open("esileht.html", "r", encoding="utf-8") as f:
    content = f.read()

# Fix image styling so it blends with the card background properly
content = re.sub(
    r'style="width:250px;height:250px;background-blend-mode:multiply;position:relative;margin:0 auto;"',
    r'style="width:100%;aspect-ratio:1/1;object-fit:contain;mix-blend-mode:multiply;margin:0 auto;"',
    content
)

# For direct images in cards
content = re.sub(
    r'style="width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;border-radius:12px 12px 0 0;"',
    r'style="width:100%;aspect-ratio:1/1;object-fit:contain;mix-blend-mode:multiply;border-radius:12px 12px 0 0;"',
    content
)

# Ensure placeholders don't clip the image weirdly
content = re.sub(
    r'layer-name="placeholder" style="width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;border-radius:12px 12px 0 0;"',
    r'layer-name="placeholder" style="width:100%;aspect-ratio:1/1;display:flex;justify-content:center;align-items:center;border-radius:12px 12px 0 0;"',
    content
)

# Fix the card top padding (remove gap if we want the image to touch the top)
content = re.sub(
    r'gap:22px;background:#FAF9F6;',
    r'gap:16px;background:#FAF9F6;padding-top:20px;',
    content
)

with open("esileht.html", "w", encoding="utf-8") as f:
    f.write(content)
