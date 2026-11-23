# -*- coding: utf-8 -*-
import subprocess
import os

xelatex_bin = r"D:\texlive\2024\bin\windows\xelatex.exe"
tex_dir = r"D:\math_race_kb\final_output"
tex_file = os.path.join(tex_dir, "竞赛通关红宝书.tex")
pdf_file = os.path.join(tex_dir, "竞赛通关红宝书.pdf")

cmd = [
    xelatex_bin,
    "-interaction=nonstopmode",
    f"-output-directory={tex_dir}",
    tex_file
]

print("=== PASS 1 COMPILATION ===")
p1 = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("Pass 1 returncode:", p1.returncode)

print("=== PASS 2 COMPILATION ===")
p2 = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("Pass 2 returncode:", p2.returncode)

if os.path.exists(pdf_file):
    size_mb = os.path.getsize(pdf_file) / (1024 * 1024)
    print(f"SUCCESS! PDF exists at: {pdf_file}")
    print(f"File size: {size_mb:.2f} MB")
else:
    print("PDF generation failed.")
