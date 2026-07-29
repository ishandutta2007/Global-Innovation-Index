import os
import subprocess

def run(cmd):
    subprocess.run(["powershell", "-Command", cmd], check=True)

with open('README.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Step 1: Emojis
content = content.replace("# Global-Innovation-Index", "🚀 # Global-Innovation-Index 🌍")
content = content.replace("## China and India", "📈 ## China and India")
content = content.replace("### How to reproduce", "🛠️ ### How to reproduce")
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(content)
run('git add . ; git commit -m "added emojis"')

# Step 2: SEO Friendly
seo_text = """
This repository contains data, insights, and comprehensive visualizations related to the **Global Innovation Index (GII)**. Explore how different countries perform in innovation metrics, with a deep dive into the comparative analysis of China and India's economic and innovative growth.
"""
content = content.replace("This repository contains data and visualizations related to the Global Innovation Index (GII).", seo_text)
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(content)
run('git add . ; git commit -m "seo optimised"')

# Step 3: Badges left
badges_left = '<p align="center">\n<a href="https://github.com/ishandutta2007/Awesome-Awesome-Awesome"><img src="https://img.shields.io/badge/Awesome-%E2%9C%94-blueviolet?style=flat-square&logo=github" alt="Awesome"/></a><a href="https://discord.gg/jc4xtF58Ve"><img src="https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white" alt="Discord" /></a>\n'
content = content.replace('<p align="center">\n', badges_left)
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(content)
run('git add . ; git commit -m "badges to left added"')

# Step 4: Badges right
badges_right = '<a href="https://github.com/ishandutta2007"><img alt="GitHub followers" src="https://img.shields.io/github/followers/ishandutta2007?label=Follow" /></a>\n  <img src="assets/banner.svg"'
content = content.replace('  <img src="assets/banner.svg"', badges_right)
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(content)
run('git add . ; git commit -m "badges to right added"')

# Step 5: Star History
folder_name = "Global-Innovation-Index"
star_history = f"""
## ⭐ Star History
<div align="center">
<a href="https://www.star-history.com/?repos=ishandutta2007%2F{folder_name}&type=date&legend=bottom-right">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/{folder_name}&type=date&theme=dark&legend=bottom-right" />
<source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=ishandutta2007/{folder_name}&type=date&legend=bottom-right" />
<img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ishandutta2007/{folder_name}&type=date&legend=bottom-right" />
</picture>
</a>
</div>
"""
content += star_history
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(content)
run('git add . ; git commit -m "star history added"')

# Step 6: Fix chartrepos
content = content.replace('chartrepos', 'chart?repos')
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(content)
run('git add . ; git commit -m "fixed star plot"')

# Step 7: Fix awesome link
content = content.replace('https://github.com/sindresorhus/awesome', 'https://github.com/ishandutta2007/Awesome-Awesome-Awesome')
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(content)
run('git add . ; git commit -m "invalid awesome link fixed"')
