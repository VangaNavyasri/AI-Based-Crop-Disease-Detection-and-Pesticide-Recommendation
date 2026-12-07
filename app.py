
import streamlit as st
from PIL import Image, ImageDraw
from pathlib import Path
import io, random

BASE = Path(__file__).parent
ASSETS = BASE / "assets"
MODELS = BASE / "models"

st.set_page_config(page_title="CropCare AI | Disease Diagnostic Lab", page_icon="🌱", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #0d111b; color: #f4f6fb; }
header[data-testid="stHeader"] { background: rgba(13,17,27,.95); }
.block-container { padding-top: 1.8rem; padding-bottom: 2rem; max-width: 1500px; }
section[data-testid="stSidebar"] { background: #242631; border-right: 1px solid #343746; }
section[data-testid="stSidebar"] > div { padding-top: 2rem; }
.hero-title {font-size: clamp(2rem,3vw,3rem); font-weight: 800; letter-spacing:-1.2px; margin:0; color:#f6f7fb;}
.subtle {color:#aeb7c8; font-size:1rem; margin-top:.45rem;}
.section-title {font-size:1.45rem; font-weight:750; margin:0 0 .9rem 0; color:#f2f4fa;}
.panel {background:#171d2a; border:1px solid #2b3446; border-radius:15px; padding:18px 20px; margin-bottom:16px;}
.result-card {background:#f7dce2; color:#762c3c; border-radius:16px; padding:28px 22px; text-align:center; min-height:225px; display:flex; flex-direction:column; justify-content:center;}
.result-kicker {font-size:.78rem; letter-spacing:1.5px; font-weight:800; opacity:.8;}
.result-name {font-size:2.1rem; font-weight:800; margin:18px 0 12px;}
.confidence {font-size:1.35rem; font-weight:600;}
.plan {background:#321f29; border:1px solid #57303b; border-radius:14px; padding:18px; color:#f2a0a8;}
.plan h3 {color:#f6e8eb; margin:0 0 12px;}
.status-pill {display:inline-block; border-radius:30px; padding:5px 11px; font-size:.78rem; font-weight:700; background:#174a3a; color:#8df0be;}
.muted {color:#aab3c3; font-size:.88rem;}
div[data-testid="stFileUploader"] {background:#171d2a; border:1px dashed #56627a; border-radius:12px; padding:10px;}
.stButton > button {border-radius:10px; font-weight:700; min-height:44px;}
div[data-testid="stSelectbox"] label, div[data-testid="stFileUploader"] label {color:#d9deea;}
div[data-testid="stAlert"] {border-radius:12px;}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

DISEASES = {
    "Healthy Leaf": {
        "confidence": 99.1, "status": "Healthy",
        "summary": "No clear disease symptoms were identified in this demonstration.",
        "actions": ["Continue regular field monitoring and keep records of crop health.",
                    "Maintain balanced irrigation and avoid unnecessary pesticide application.",
                    "Remove weeds and keep tools clean between plants."]
    },
    "Early Blight": {
        "confidence": 97.8, "status": "Disease detected",
        "summary": "The sample is labelled as Early Blight for this demonstration.",
        "actions": ["Remove badly affected leaves where practical and dispose of them away from the crop.",
                    "Avoid overhead watering and allow foliage to dry.",
                    "Ask a local agricultural extension officer to confirm the diagnosis before treatment."]
    },
    "Late Blight": {
        "confidence": 96.4, "status": "Disease detected",
        "summary": "The sample is labelled as Late Blight for this demonstration.",
        "actions": ["Inspect nearby plants and seek prompt local agricultural advice.",
                    "Avoid moving wet plant material through the field.",
                    "Use only locally registered products and follow the label and safety directions."]
    },
    "Powdery Mildew": {
        "confidence": 98.2, "status": "Disease detected",
        "summary": "The sample is labelled as Powdery Mildew for this demonstration.",
        "actions": ["Improve airflow by maintaining suitable plant spacing.",
                    "Water at the base of plants rather than wetting foliage.",
                    "Confirm the disease and suitable control options with an agricultural expert."]
    },
    "Leaf Spot": {
        "confidence": 95.7, "status": "Disease detected",
        "summary": "The sample is labelled as Leaf Spot for this demonstration.",
        "actions": ["Remove fallen infected plant debris when appropriate.",
                    "Avoid working among plants when leaves are wet.",
                    "Get a local diagnosis before choosing any pesticide."]
    }
}

def make_sample(kind, color):
    """Create a simple illustrative sample leaf image for the UI demo."""
    im = Image.new("RGB", (720, 500), (45, 58, 43))
    d = ImageDraw.Draw(im)
    # soft background rows
    for x in range(-100, 850, 80):
        d.line((x, 0, x+180, 500), fill=(56, 73, 48), width=18)
    # leaf silhouette
    points = [(360,55),(470,105),(560,210),(520,330),(430,420),(360,455),
              (290,420),(200,330),(160,210),(250,105)]
    d.polygon(points, fill=color)
    d.line((360,65,360,445), fill=(118,150,83), width=9)
    for y in [150,220,290,355]:
        d.line((360,y,260,y-50), fill=(119,151,87), width=5)
        d.line((360,y,460,y-50), fill=(119,151,87), width=5)
    if kind != "Healthy Leaf":
        for x,y,r in [(270,190,20),(430,250,28),(320,330,16),(470,150,14),(235,285,12)]:
            fill = (178,150,83) if kind in ("Early Blight","Leaf Spot") else (215,205,177)
            d.ellipse((x-r,y-r,x+r,y+r), fill=fill)
    return im

SAMPLES = {
    "Healthy Leaf": make_sample("Healthy Leaf", (104,157,74)),
    "Early Blight.jpg": make_sample("Early Blight", (89,137,65)),
    "Late Blight.jpg": make_sample("Late Blight", (102,145,75)),
    "Powdery Mildew.jpg": make_sample("Powdery Mildew", (145,168,91)),
    "Leaf Spot.jpg": make_sample("Leaf Spot", (94,139,68)),
}
for name, image in SAMPLES.items():
    filename = name.lower().replace(" ", "_").replace(".jpg","") + ".jpg"
    image.save(ASSETS / filename, quality=92)

# Sidebar
with st.sidebar:
    st.markdown("## 🛠️ System Configuration")
    st.caption("Select your neural network architecture and load the corresponding weights.")
    architecture = st.selectbox("Choose Architecture", [
        "Hybrid-1 (ResNet50 + InceptionV3)",
        "ResNet50",
        "MobileNetV2",
        "EfficientNetB0"
    ])
    st.markdown("---")
    st.markdown("### 2. Model Weights")
    weight_files = list(MODELS.glob("*.pth")) + list(MODELS.glob("*.pt")) + list(MODELS.glob("*.h5")) + list(MODELS.glob("*.keras"))
    if weight_files:
        st.success(f"Local model file found: {weight_files[0].name}")
    else:
        st.info("Demo mode active — no trained model weights found.")
    st.markdown("---")
    with st.expander("📖 How to use this app"):
        st.markdown("""
        1. Upload a clear crop-leaf photo or choose a sample.
        2. Select the model architecture.
        3. Press **Analyze Leaf**.
        4. Review the result and suggested next steps.

        **Important:** Without trained model weights, this project runs in demonstration mode. Demo results are illustrative, not a real diagnosis.
        """)

# Main header
st.markdown('<div style="display:flex;align-items:center;gap:15px"><div style="font-size:3rem">🌱</div><div><div class="hero-title">AI-Based Crop Disease Detection</div><div class="subtle">Intelligent leaf analysis and responsible pesticide recommendation assistant.</div></div></div>', unsafe_allow_html=True)
st.write("")
left, right = st.columns([1.15, .92], gap="large")

with left:
    st.markdown('<div class="section-title">📸 Specimen Input</div>', unsafe_allow_html=True)
    tab_upload, tab_sample = st.tabs(["📤 Upload Image", "🖼️ Sample Directory"])
    selected_image = None
    selected_name = ""
    with tab_upload:
        uploaded = st.file_uploader("Upload a crop leaf image", type=["jpg","jpeg","png"], help="Use a clear, well-lit photo of one leaf.")
        if uploaded:
            selected_image = Image.open(uploaded).convert("RGB")
            selected_name = uploaded.name
        else:
            st.caption("Choose a JPG or PNG image to begin.")
    with tab_sample:
        sample_choice = st.selectbox("Select a test image from the sample directory", list(SAMPLES.keys()))
        selected_image = SAMPLES[sample_choice]
        selected_name = sample_choice
    if selected_image is not None:
        st.image(selected_image, caption=selected_name, use_container_width=True)
    else:
        st.info("Your selected leaf image will appear here.")

with right:
    st.markdown('<div class="section-title">🔬 Diagnostic Engine</div>', unsafe_allow_html=True)
    st.caption(f"Selected architecture: {architecture}")
    analyze = st.button("🚀 Analyze Leaf", type="primary", use_container_width=True, disabled=selected_image is None)
    if "diagnosis" not in st.session_state:
        st.session_state.diagnosis = None
    if analyze and selected_image is not None:
        # The sample directory has known demonstration labels. Uploaded images are assigned a
        # clearly marked illustrative result because no trained classifier is bundled.
        if selected_name in SAMPLES:
            label_key = selected_name.replace(".jpg","")
            if label_key not in DISEASES:
                label_key = "Healthy Leaf"
        else:
            label_key = "Leaf Spot"
        st.session_state.diagnosis = (label_key, selected_name not in SAMPLES)
    if st.session_state.diagnosis:
        label, is_upload = st.session_state.diagnosis
        result = DISEASES[label]
        st.markdown(f"""
        <div class="result-card">
          <div class="result-kicker">DETECTED CONDITION · DEMO</div>
          <div class="result-name">{label}</div>
          <div class="confidence">Demo confidence: {result['confidence']:.2f}%</div>
        </div>
        """, unsafe_allow_html=True)
        if is_upload:
            st.warning("This is a placeholder demonstration result, not an AI prediction. Add a trained model to enable real inference.")
        else:
            st.caption("Sample labels are preset for demonstrating the user interface; confidence is illustrative.")
        st.markdown("")
        st.markdown('<div class="section-title">📋 Recommended Action Plan</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="plan"><h3>{result["status"]}</h3><p>{result["summary"]}</p>', unsafe_allow_html=True)
        for i, action in enumerate(result["actions"], 1):
            st.markdown(f'<p>• <b>Step {i}:</b> {action}</p>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="panel" style="min-height:225px;display:flex;align-items:center;justify-content:center;text-align:center">
          <div><div style="font-size:2.3rem">🧪</div><h3>Awaiting Specimen</h3><p class="muted">Choose an image and click Analyze Leaf to view the diagnostic demo.</p></div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown('<div class="section-title">📋 Recommended Action Plan</div>', unsafe_allow_html=True)
        st.markdown('<div class="panel muted">The action plan will appear here after analysis.</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown('<div class="muted" style="text-align:center">CropCare AI · Academic prototype · Always confirm crop disease and pesticide choices with a qualified local agricultural expert.</div>', unsafe_allow_html=True)
