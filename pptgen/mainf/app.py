import streamlit as st
import requests
from pptx import Presentation
from pptx.util import Pt, Inches
from pptx.dml.color import RGBColor
import json

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI PPT Generator",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}

.main {
    background: linear-gradient(135deg, #0f172a, #020617);
}

.block {
    animation: fadeIn 0.8s ease-in-out;
    background: rgba(255,255,255,0.05);
    border-radius: 16px;
    padding: 30px;
    box-shadow: 0 0 25px rgba(99,102,241,0.15);
}

.stButton>button {
    background: linear-gradient(90deg, #6366f1, #22d3ee);
    color: black;
    font-size: 18px;
    font-weight: bold;
    border-radius: 12px;
    padding: 12px 24px;
    border: none;
}

.stDownloadButton>button {
    background: linear-gradient(90deg, #22c55e, #4ade80);
    color: black;
    font-weight: bold;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("<h1 style='text-align:center;'>AI-Powered PPT Generator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#c7d2fe;'>Create clean, professional PowerPoint slides instantly</p>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ---------------- INPUT UI ----------------
with st.container():
    st.markdown("<div class='block'>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        topic = st.text_input("Presentation Topic")
        slides_count = st.slider("Number of Slides", 3, 15, 8)

    with col2:
        tone = st.selectbox("Presentation Style", ["Professional", "Simple", "Creative"])
        audience = st.selectbox("Target Audience", ["Students", "Professionals", "Beginners", "Executives"])

    prompt = st.text_area(
        "Describe what you want in the presentation",
        height=150,
        placeholder="Example: Explain Machine Learning with real-world examples"
    )

    theme = st.selectbox("Theme", ["Dark", "Blue", "Green"])  # UI only

    generate = st.button("Generate PPT")

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- GENERATE PPT ----------------
if generate:
    if not topic or not prompt:
        st.warning("Please fill all fields")
        st.stop()

    payload = {
        "topic": topic,
        "slides": slides_count,
        "tone": tone,
        "audience": audience,
        "prompt": prompt
    }

    with st.spinner("Generating presentation..."):
        response = requests.post(
            "https://k-ragula15.app.n8n.cloud/webhook-test/53e7d279-27ab-41c5-a2c4-3365fdf237f6",
            json=payload
        )

    data = response.json()

    # ---------------- NORMALIZE RESPONSE ----------------
    slides = []

    if "slides" in data:
        slides = data["slides"]
    elif "output" in data:
        parsed = json.loads(data["output"])
        slides = parsed.get("slides", [])

    if not slides:
        st.error("No slides received from AI")
        st.stop()

    # ---------------- CREATE PPT ----------------
    prs = Presentation()

    WHITE = RGBColor(255, 255, 255)
    BLACK = RGBColor(0, 0, 0)
    DARK_GRAY = RGBColor(80, 80, 80)

    # ---------- TITLE SLIDE ----------
    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title_slide.background.fill.solid()
    title_slide.background.fill.fore_color.rgb = WHITE

    title_tf = title_slide.shapes.title.text_frame
    title_tf.text = topic
    title_tf.paragraphs[0].font.size = Pt(44)
    title_tf.paragraphs[0].font.bold = True
    title_tf.paragraphs[0].font.color.rgb = BLACK

    subtitle_tf = title_slide.placeholders[1].text_frame
    subtitle_tf.text = f"{tone} presentation for {audience}"
    subtitle_tf.paragraphs[0].font.size = Pt(22)
    subtitle_tf.paragraphs[0].font.color.rgb = BLACK

    # ---------- CONTENT SLIDES ----------
    for idx, slide_data in enumerate(slides, start=1):
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = WHITE

        title_tf = slide.shapes.title.text_frame
        title_tf.text = slide_data.get("title", "Slide")
        title_tf.paragraphs[0].font.size = Pt(32)
        title_tf.paragraphs[0].font.bold = True
        title_tf.paragraphs[0].font.color.rgb = BLACK

        body_tf = slide.placeholders[1].text_frame
        body_tf.clear()

        for point in slide_data.get("points", []):
            para = body_tf.add_paragraph()
            para.text = point[:140]
            para.font.size = Pt(20)
            para.font.color.rgb = BLACK
            para.level = 1

        # ---------- FOOTER ----------
        footer = slide.shapes.add_textbox(
            Inches(0.5), Inches(6.8), Inches(9), Inches(0.3)
        )
        footer_tf = footer.text_frame
        footer_tf.text = f"Generated by AI PPT Generator | Slide {idx}"
        footer_tf.paragraphs[0].font.size = Pt(10)
        footer_tf.paragraphs[0].font.color.rgb = DARK_GRAY
        footer_tf.paragraphs[0].alignment = 2

    output_file = "generated_presentation.pptx"
    prs.save(output_file)

    st.success("Presentation created successfully")

    with open(output_file, "rb") as f:
        st.download_button(
            "Download PPT",
            f,
            file_name="AI_Presentation.pptx",
            mime="application/vnd.openxmlformats-officedocument.presentationml.presentation"
        )

# ---------------- FOOTER ----------------
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center; color:#94a3b8;'>Built with Streamlit • python-pptx • n8n</p>",
    unsafe_allow_html=True
)
