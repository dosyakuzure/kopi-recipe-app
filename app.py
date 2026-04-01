import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import textwrap
import io

# ページ設定
st.set_page_config(page_title="農家の娘レシピ工房", layout="centered")

# アプリのタイトル
st.title("🌾 太田の恵み・秒数レシピ職人")
st.write("「AIっぽさ」を排除した、手作り感のあるレシピカードを作るんさな。")

# 入力フォーム（左側のサイドバー）
with st.sidebar:
    st.header("📋 レシピ情報")
    title = st.text_input("料理名", "やみつきブロッコリーポテチ")
    ingredients_input = st.text_area("材料と秒数（1行ずつ）", "冷凍ブロッコリー\n白だし 1秒\nごま油 1秒\nポテチ 4秒")
    steps_input = st.text_area("作り方（1行ずつ）", "① ブロッコリーをレンジでチン\n② 調味料を入れる\n③ ポテチを砕いて混ぜる\n④ まぜまぜダンス！")
    tip_text = st.text_area("農家の娘の豆知識", "キッチンペーパーに包むと水っぽくならんさな！")

# 写真のアップロード
uploaded_file = st.file_uploader("料理の写真をアップロード 📸", type=['jpg', 'png', 'jpeg'])

# 画像を合成する関数
def create_handmade_card(image_file, title, ing_text, step_text, tip):
    canvas_w, canvas_h = 1080, 1350
    bg_color = (252, 250, 242)
    img = Image.new('RGB', (canvas_w, canvas_h), bg_color)
    draw = ImageDraw.Draw(img)

    photo = Image.open(image_file).convert("RGB")
    photo_w, photo_h = photo.size
    target_aspect = 1080 / 700
    if photo_w / photo_h > target_aspect:
        new_w = int(photo_h * target_aspect)
        photo = photo.crop(((photo_w - new_w)//2, 0, (photo_w + new_w)//2, photo_h))
    else:
        new_h = int(photo_w / target_aspect)
        photo = photo.crop((0, (photo_h - new_h)//2, photo_w, (photo_h + new_h)//2))
    photo = photo.resize((1080, 700))
    img.paste(photo, (0, 0))

    # 土の色（ブラウン）
    draw.rectangle([0, 700, 1080, 820], fill=(93, 64, 55))
    draw.text((50, 730), f"⏱️ 秒数レシピ｜{title}", fill=(255, 255, 255))

    # 材料
    draw.text((60, 850), "【材料】", fill=(46, 125, 50))
    y_ing = 910
    for line in ing_text.split('\n'):
        draw.text((80, y_ing), f"・{line}", fill=(50, 50, 50))
        y_ing += 50

    # 作り方
    draw.text((550, 850), "【作り方】", fill=(46, 125, 50))
    y_step = 910
    for line in step_text.split('\n'):
        wrapped_lines = textwrap.wrap(line, width=18)
        for w_line in wrapped_lines:
            draw.text((570, y_step), w_line, fill=(50, 50, 50))
            y_step += 45
        y_step += 15

    # 豆知識
    draw.rectangle([50, 1150, 1030, 1300], fill=(255, 248, 225), outline=(93, 64, 55), width=2)
    draw.text((80, 1170), "🌾 農家の娘の豆知識", fill=(93, 64, 55))
    draw.text((80, 1220), tip, fill=(50, 50, 50))

    return img

if uploaded_file:
    if st.button("✨ カードを作る"):
        result_img = create_handmade_card(uploaded_file, title, ingredients_input, steps_input, tip_text)
        st.image(result_img, use_container_width=True)
        buf = io.BytesIO()
        result_img.save(buf, format="PNG")
        st.download_button("📥 画像を保存", buf.getvalue(), file_name=f"{title}.png")
