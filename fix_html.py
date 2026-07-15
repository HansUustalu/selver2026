import re
import sys

def fix_html(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Add HTML boilerplate if missing
    if '<html' not in content.lower():
        content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Selver - Esileht</title>
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        body {{
            margin: 0;
            padding: 0;
            font-family: 'Montserrat', sans-serif;
            background: #f0f0f0;
            display: flex;
            justify-content: center;
        }}
        * {{
            box-sizing: border-box;
        }}
    </style>
</head>
<body>
{content}
</body>
</html>
"""
    
    # Remove the top-level absolute positioning and fixed sizes
    content = re.sub(r'width:1440px;height:4255px;', r'width:100%;max-width:1440px;min-height:100vh;', content)
    content = re.sub(r'position:absolute;left:0px;top:0px', r'position:relative;margin:0 auto;', content)
    content = re.sub(r'overflow:hidden;', r'', content)
    
    # Fix row widths
    content = re.sub(r'width:1440px;', r'width:100%;max-width:1440px;', content)
    content = re.sub(r'width:1360px;', r'width:100%;max-width:1360px;', content)
    content = re.sub(r'width:1365\.5px;', r'width:100%;max-width:1365px;', content)
    
    # Fix the banner image row
    content = re.sub(r'display:flex;width:100%;max-width:1365px;height:250px;justify-content:center;align-items:center;gap:67\.5px;flex-shrink:0;position:relative', r'display:flex;width:100%;max-width:1365px;height:auto;justify-content:center;align-items:center;position:relative;margin:20px 0;', content)
    
    # Fix the product carousels to be responsive grid/flex
    content = re.sub(r'display:flex;justify-content:space-between;align-items:center;align-self:stretch;position:relative', r'display:flex;justify-content:center;align-items:center;align-self:stretch;position:relative;flex-wrap:wrap;gap:20px;', content)
    
    # Fix image absolute positioning issues inside cards
    content = re.sub(r'position:absolute;left:0px;top:0px', r'position:relative;', content)
    
    # Fix image sizes in cards
    content = content.replace('style="width:250px;height:250px;background-blend-mode:multiply;position:relative;"', 'style="width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;background-blend-mode:multiply;border-radius:12px 12px 0 0;"')
    content = content.replace('style="width:250px;height:250px;position:relative"', 'style="width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;border-radius:12px 12px 0 0;"')
    
    # Fix card widths and add better styling
    content = content.replace('style="display:flex;width:250px;padding-bottom:20px;flex-direction:column;align-items:center;gap:22px;background:#FAF9F6;position:relative"', 'style="display:flex;width:100%;max-width:250px;padding-bottom:20px;flex-direction:column;align-items:center;gap:22px;background:#FAF9F6;position:relative;border-radius:12px;box-shadow:0 4px 6px rgba(0,0,0,0.05);overflow:hidden;"')
    
    # Remove weird right:0 bottom:-319px
    content = re.sub(r'position:relative;right:0;bottom:-319px', r'position:relative;', content)
    
    # Fix absolute positioned SVGs that act as arrows
    content = re.sub(r'aspect-ratio:9/16;fill:#000;position:relative', r'aspect-ratio:9/16;fill:#000;position:relative;cursor:pointer;', content)
    content = re.sub(r'aspect-ratio:9/16;position:relative', r'aspect-ratio:9/16;position:relative;cursor:pointer;', content)
    
    # Write back
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == "__main__":
    fix_html("esileht.html")
    print("Done")
