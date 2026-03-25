# ⚓️ Visual Anchor Pro (for OpenClaw)

> The ultimate middleware solving the AI "Visual Amnesia" problem. 

## 🌟 The Problem
When AI generates multiple images in a chat interface, it often loses track of specific visual contexts. If a user says "I want the second image," the AI might hallucinate or permanently bake watermarks into the final output. 

## 💡 The Solution
**Visual Anchor Pro** acts as a silent proxy between the AI and the user. It automatically generates dynamic, semi-transparent visual anchors (e.g., `[1-A]`, `[2-B]`) on preview images, while strictly preserving the untouched, high-resolution original files in the backend.

## ✨ Core Features

* **🏷️ Dynamic Visual Anchoring:** Automatically calculates typography and positions non-intrusive watermarks on image batches without ruining the background.
* **🧠 Lossless Original Mapping:** Keeps a persistent `memory.txt` and an internal dictionary to map user-friendly tags back to the exact pristine original files.
* **⚡️ Smart Command Interception:** Understands natural language variations (e.g., "Pic 1-A", "图1-A") and automatically replaces them with machine-level file extraction commands.
* **📦 Markdown Delivery:** Seamlessly delivers the unwatermarked, high-res original image via direct Markdown links when the user confirms their choice.

## 🚀 How it Works (Local Demo)

1. Place your raw images in the `images/` directory.
2. Run the middleware engine:
   ```bash
   python3 magic.py
The script will generate watermarked previews and simulate the OpenClaw chat interface.

Type a command like Download 1-A in the terminal to see the interception and lossless delivery in action!
Crafted with passion by Nek.

## ⚖️ License & Commercial Usage (版权与商业使用)

**For Personal & Educational Use (个人与教育用途):** Free to use, modify, and distribute for non-commercial purposes. 
(个人学习、技术研究、非盈利开源项目可免费使用本代码。)

**For Commercial Use (商业用途):**
Using this plugin or its core logic in commercial products, enterprise environments, or any profit-generating services requires a commercial license. Please contact the author for commercial authorization.
(严禁未经授权将本代码或核心逻辑用于任何商业产品、企业内部流程或盈利性服务。如需商业授权，请联系作者购买。)

*📩 Contact for License:* [nekzhang@live.cn]
