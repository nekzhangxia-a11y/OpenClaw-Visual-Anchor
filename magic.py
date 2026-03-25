import os
from PIL import Image, ImageDraw, ImageFont

# ==========================================
# ⚙️ 核心配置区
# ==========================================
input_folder = "images"
memory_file = "memory.txt"  # 插件的“海马体”，用来记住处理到了第几批
font_size = 72          
opacity = 180           
padding = 30            
image_map = {}

# ==========================================
# 🧠 1. 读取历史记忆（获取批次号）
# ==========================================
batch_num = 1
if os.path.exists(memory_file):
    with open(memory_file, "r") as f:
        try:
            batch_num = int(f.read().strip())
        except ValueError:
            batch_num = 1

print(f"🤖 插件启动中：当前处理批次为【第 {batch_num} 批】...")

# ==========================================
# 🎨 2. 准备高清画笔（防灰框机制）
# ==========================================
font_paths_to_try = [
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/Library/Fonts/Arial.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "/System/Library/Fonts/PingFang.ttc",
]
my_font = None
for path in font_paths_to_try:
    try:
        my_font = ImageFont.truetype(path, font_size)
        break
    except IOError:
        continue
if my_font is None:
    my_font = ImageFont.load_default()

# ==========================================
# 🖼️ 3. 渲染水印与建立映射
# ==========================================
labels = ["A", "B", "C", "D", "E"]
image_files = os.listdir(input_folder)
valid_images = [f for f in image_files if (f.endswith('.png') or f.endswith('.jpg')) and not f.startswith('marked_')]

processed_count = 0
for index, file_name in enumerate(valid_images):
    if index >= len(labels):
        break 

    original_path = os.path.join(input_folder, file_name)
    
    # 【高阶核心】：生成带批次号的全局唯一标签，例如 "1-A"
    label_key = f"{batch_num}-{labels[index]}"
    image_map[label_key] = original_path

    base_img = Image.open(original_path).convert("RGBA")
    current_label = f"[{label_key}]" 
    
    label_bbox = my_font.getbbox(current_label)
    text_w = label_bbox[2] - label_bbox[0]
    text_h = label_bbox[3] - label_bbox[1]
    x = base_img.width - text_w - padding
    y = base_img.height - text_h - padding

    # 玻璃图层画法（绝对不污染背景）
    txt_layer = Image.new('RGBA', base_img.size, (255, 255, 255, 0))
    ImageDraw.Draw(txt_layer).text((x, y), current_label, fill=(255, 255, 255, opacity), font=my_font)
    base_img = Image.alpha_composite(base_img, txt_layer)

    output_name = f"marked_{file_name}"
    if not output_name.endswith('.png'):
        output_name = output_name.rsplit('.', 1)[0] + '.png'
    base_img.save(os.path.join(input_folder, output_name), "PNG")
    processed_count += 1

# 处理完毕后，批次号 +1 并存入记忆，供下次使用
if processed_count > 0:
    with open(memory_file, "w") as f:
        f.write(str(batch_num + 1))

print("✅ 大水印预览图制作完成！内部字典已更新。\n" + "=" * 50)

# ==========================================
# 💬 4. 模拟前端交互与交付
# ==========================================
print("💬 现在我们来模拟真实用户的下载交互：")
while True:
    user_input = input(f"👤 请输入指令 (试试输入 '我要 {batch_num}-A' 或者 '下载 {batch_num}-A')，输入 '退出' 结束：")

    if user_input == '退出':
        break

    text_to_check = user_input.upper()
    found_target = False

    for label_key, real_path in image_map.items():
        # 只要用户的话里包含了 "1-A" 这样的核心字符，就能精准识别
        if label_key in text_to_check:
            print(f"\n⚡️ [成功拦截] 用户选择了图片：{label_key}")
            print(f"🤖 [插件后端] 正在向 OpenClaw 前端发送无水印原图的 Markdown 下载链接...")
            
            # 模拟向前端发送 Markdown 代码的动作
            absolute_path = os.path.abspath(real_path)
            print(f"\n   ⬇️  【前端呈现效果如下】 ⬇️")
            print(f"   [点击这里下载 {label_key} 的高清无水印原图](file://{absolute_path})")
            print(f"   ⬆️  【前端呈现效果如上】 ⬆️\n")
            
            print(f"👀 (为了直观演示，正在直接为你弹出该原图...)")
            Image.open(real_path).show()
            
            found_target = True
            break 

    if not found_target:
        print("\n[提示] 没有找到对应的批次标签，请确认输入是否正确（如 '1-A'）。\n")