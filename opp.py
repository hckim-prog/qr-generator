import streamlit as st
import qrcode
from io import BytesIO

# 1. 화면 제목
st.title("✨ 만능 QR코드 생성기")

# 2. 주소 입력하는 칸
url = st.text_input("QR코드로 만들 주소(URL)를 입력하세요", "https://www.naver.com")

# 3. 파일 형식 선택 상자 (새로 추가된 기능! ⭐)
# 사용자가 여기서 파일 형식을 고를 수 있어요
file_format = st.selectbox(
    "어떤 파일로 저장할까요?",
    ["PNG", "JPEG", "BMP", "GIF", "WEBP"]
)

# 4. 버튼을 누르면 실행
if st.button("QR코드 생성! 🚀"):
    if url:
        # QR코드 만드는 마법
        qr_img = qrcode.make(url)
        
        # ⚠️ 중요: JPG 같은 형식은 투명한 색을 모릅니다.
        # 그래서 모든 색을 'RGB(빨초파)' 색상 모드로 안전하게 바꿔줍니다.
        qr_img = qr_img.convert('RGB')
        
        # 화면에 그림 보여주기
        st.image(qr_img, caption=f"{file_format} 형식의 QR코드")
        
        # 선택한 형식으로 저장 준비
        buf = BytesIO()
        qr_img.save(buf, format=file_format)
        byte_im = buf.getvalue()
        
        # 파일 이름 만들기 (예: qrcode.png, qrcode.jpeg ...)
        file_name = f"qrcode.{file_format.lower()}"
        
        # 5. 다운로드 버튼 (선택한 형식에 맞춰서 변신!)
        st.download_button(
            label=f"💾 {file_format} 파일로 저장하기",
            data=byte_im,
            file_name=file_name,
            mime=f"image/{file_format.lower()}"
        )
    else:
        st.warning("주소를 먼저 입력해주세요!")