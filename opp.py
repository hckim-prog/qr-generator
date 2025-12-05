import streamlit as st
import qrcode
import qrcode.image.svg  # 👈 SVG를 만들기 위한 특별한 도구
from io import BytesIO

# 1. 화면 제목
st.title("✨ 초강력 QR코드 생성기")

# 2. 주소 입력하는 칸
url = st.text_input("QR코드로 만들 주소(URL)를 입력하세요", "https://www.google.com")

# 3. 파일 형식 선택 상자 (TIFF랑 SVG가 추가됐어요!)
file_format = st.selectbox(
    "어떤 파일로 저장할까요?",
    ["PNG", "JPEG", "BMP", "GIF", "TIFF", "SVG"]
)

# 4. 버튼을 누르면 실행
if st.button("QR코드 생성! 🚀"):
    if url:
        # A. 사용자가 'SVG'를 선택했을 때 (특별한 방법 필요!)
        if file_format == "SVG":
            # SVG 전용 공장(Factory)을 가동해요
            factory = qrcode.image.svg.SvgPathImage
            img = qrcode.make(url, image_factory=factory)
            
            # 저장할 준비
            buf = BytesIO()
            img.save(buf)
            byte_im = buf.getvalue()
            
            # 화면에는 SVG를 보여주기 어려워서, 미리보기용으로 PNG를 보여줘요
            st.info("SVG는 벡터 파일이라 화면엔 미리보기(PNG)만 보여드려요!")
            preview_img = qrcode.make(url)
            st.image(preview_img.get_image(), caption="SVG 미리보기")
            
            # 다운로드 버튼 (SVG)
            st.download_button(
                label="💾 SVG 파일로 저장하기",
                data=byte_im,
                file_name="qrcode.svg",
                mime="image/svg+xml"
            )

        # B. 나머지 그림 파일(PNG, TIFF 등)을 선택했을 때
        else:
            # 일반 QR코드 만들기
            qr_img = qrcode.make(url)
            
            # 색상 모드 변환 (안전하게)
            qr_img = qr_img.convert('RGB')
            
            # 화면에 보여주기
            st.image(qr_img, caption=f"{file_format} 형식의 QR코드")
            
            # 저장할 준비
            buf = BytesIO()
            qr_img.save(buf, format=file_format)
            byte_im = buf.getvalue()
            
            # 다운로드 버튼
            st.download_button(
                label=f"💾 {file_format} 파일로 저장하기",
                data=byte_im,
                file_name=f"qrcode.{file_format.lower()}",
                mime=f"image/{file_format.lower()}"
            )
    else:
        st.warning("주소를 먼저 입력해주세요!")
