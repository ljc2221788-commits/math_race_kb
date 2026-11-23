import os

path = r'D:\math_race_kb\cards\INDEX.md'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

old = "   - 2026-11-12 第三轮：对 7 张 ★★ 卡片（M2-03_29, M3-01_13, M3-03_20, M3-04_21, M4-02_18, M6-02_24, M7-02_26）进行增强\n"
new = old + "   - 2026-11-12 第四轮：对 2 张卡片（M2-03_29, M0-02_36）进行增强，完成全部 36 张 ★★★ 达标\n"

if old in content:
    content = content.replace(old, new)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated: added round 4 enhancement record")
else:
    print("Pattern not found, checking...")
    # Try with \r\n
    old2 = old.replace("\n", "\r\n")
    if old2 in content:
        new2 = new.replace("\n", "\r\n")
        content = content.replace(old2, new2)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Updated (CRLF): added round 4 enhancement record")
    else:
        print("Could not find pattern in file")
        # Show lines around "第三轮"
        lines = content.split("\n")
        for i, line in enumerate(lines):
            if "第三轮" in line:
                print(f"Line {i+1}: {line[:80]}...")
