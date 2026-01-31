import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import base64

# ==================================================
# PAGE CONFIG
# ==================================================
st.set_page_config(
    page_title="💖 A Special Question 💖",
    page_icon="💝",
    layout="wide"
)

# ==================================================
# SESSION STATE
# ==================================================
if "answered" not in st.session_state:
    st.session_state.answered = False

# ==================================================
# IMAGE LOADER WITH BASE64 ENCODING
# ==================================================
@st.cache_data(show_spinner=False)
def load_images_as_base64(folder="data", limit=None):
    """Load images and convert to base64 for HTML embedding"""
    path = Path(folder)
    if not path.exists():
        return []
    
    images = []
    for ext in ("*.jpg", "*.jpeg", "*.png", "*.gif"):
        images.extend(path.glob(ext))
    
    images = sorted(images)
    if limit:
        images = images[:limit]
    
    # Convert to base64
    base64_images = []
    for img_path in images:
        try:
            with open(img_path, "rb") as f:
                img_data = f.read()
                b64 = base64.b64encode(img_data).decode()
                # Determine mime type
                ext = img_path.suffix.lower()
                mime = {
                    '.jpg': 'jpeg',
                    '.jpeg': 'jpeg',
                    '.png': 'png',
                    '.gif': 'gif'
                }.get(ext, 'jpeg')
                base64_images.append(f"data:image/{mime};base64,{b64}")
        except Exception as e:
            st.error(f"Error loading {img_path.name}: {e}")
    
    return base64_images

# ==================================================
# GLOBAL CSS (ENHANCED ANIMATIONS + MOBILE FRIENDLY)
# ==================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Poppins:wght@400;600&display=swap');

.stApp {
    background: linear-gradient(135deg, #ffeef8, #ffd6eb, #ffc4e1);
    animation: fadeIn 1.2s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

#MainMenu, footer, header { visibility: hidden; }

/* ---------- TITLES ---------- */
.proposal-title {
    font-family: 'Dancing Script', cursive;
    font-size: clamp(2.8rem, 5vw, 4.2rem);
    color: #c41e3a;
    text-align: center;
    margin: 1.5rem 0;
    animation: float 3s ease-in-out infinite;
    text-shadow: 
        0 0 10px rgba(196, 30, 58, 0.3),
        0 0 20px rgba(196, 30, 58, 0.2);
}

.question-text {
    font-family: 'Poppins', sans-serif;
    font-size: clamp(1.8rem, 4vw, 2.6rem);
    color: #8b0a50;
    text-align: center;
    font-weight: 600;
    animation: pop 0.8s ease, gentleGlow 2.5s ease-in-out infinite;
    text-shadow: 0 0 15px rgba(139, 10, 80, 0.2);
}

@keyframes float {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-8px); }
}

@keyframes pop {
    from { transform: scale(0.9); opacity: 0; }
    to { transform: scale(1); opacity: 1; }
}

@keyframes gentleGlow {
    0%, 100% {
        text-shadow: 0 0 15px rgba(139, 10, 80, 0.2);
    }
    50% {
        text-shadow: 
            0 0 20px rgba(139, 10, 80, 0.4),
            0 0 30px rgba(255, 105, 180, 0.3);
    }
}

/* ---------- BUTTONS ---------- */
.stButton > button {
    font-family: 'Poppins', sans-serif;
    font-size: 1.5rem;
    font-weight: 600;
    padding: 1rem 3rem;
    border-radius: 50px;
    transition: all 0.3s ease;
    position: relative;
    overflow: hidden;
}

.stButton > button::before {
    content: '';
    position: absolute;
    top: 50%;
    left: 50%;
    width: 0;
    height: 0;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.3);
    transform: translate(-50%, -50%);
    transition: width 0.6s, height 0.6s;
}

.stButton > button:hover::before {
    width: 300px;
    height: 300px;
}

.stButton > button:hover {
    transform: scale(1.08);
    box-shadow: 
        0 10px 25px rgba(196, 30, 58, 0.45),
        0 0 40px rgba(255, 105, 180, 0.3);
}

/* ---------- IMAGE CONTAINERS ---------- */
.image-wrapper {
    width: 100%;
    aspect-ratio: 1 / 1;
    overflow: hidden;
    border-radius: 22px;
    position: relative;
    background: #fff;
    box-shadow: 
        0 8px 20px rgba(196, 30, 58, 0.15),
        0 0 0 1px rgba(255, 255, 255, 0.5);
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    animation: fadeInUp 0.8s ease-out backwards;
}

.image-wrapper:hover {
    transform: translateY(-8px) scale(1.02);
    box-shadow: 
        0 15px 35px rgba(196, 30, 58, 0.25),
        0 0 50px rgba(255, 105, 180, 0.3);
}

.image-wrapper img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform 0.5s ease;
}

.image-wrapper:hover img {
    transform: scale(1.1);
}

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Stagger animation delays */
.image-wrapper:nth-child(1) { animation-delay: 0.1s; }
.image-wrapper:nth-child(2) { animation-delay: 0.2s; }
.image-wrapper:nth-child(3) { animation-delay: 0.3s; }
.image-wrapper:nth-child(4) { animation-delay: 0.4s; }

/* ---------- GLOW PULSE ---------- */
@keyframes glowPulse {
    0%, 100% {
        box-shadow:
            0 8px 20px rgba(196, 30, 58, 0.2),
            0 0 30px rgba(255, 105, 180, 0.4);
    }
    50% {
        box-shadow:
            0 8px 20px rgba(196, 30, 58, 0.3),
            0 0 50px rgba(255, 105, 180, 0.7),
            0 0 80px rgba(255, 182, 193, 0.4);
    }
}

/* ---------- CELEBRATION ANIMATION ---------- */
@keyframes fadeZoomIn {
    from {
        opacity: 0;
        transform: scale(0.85) rotate(-5deg);
    }
    to {
        opacity: 1;
        transform: scale(1) rotate(0deg);
    }
}

@keyframes floatSoft {
    0%, 100% { transform: translateY(0) rotate(0deg); }
    25% { transform: translateY(-10px) rotate(2deg); }
    50% { transform: translateY(-15px) rotate(0deg); }
    75% { transform: translateY(-10px) rotate(-2deg); }
}

.celebration-img {
    animation:
        fadeZoomIn 0.9s cubic-bezier(0.34, 1.56, 0.64, 1) forwards,
        floatSoft 4s ease-in-out infinite,
        glowPulse 2.8s ease-in-out infinite;
    opacity: 0;
}

.delay-1 { animation-delay: 0.2s, 1.1s, 0.6s; }
.delay-2 { animation-delay: 0.5s, 1.4s, 0.9s; }

/* ---------- SPARKLE EFFECT ---------- */
@keyframes sparkle {
    0%, 100% {
        opacity: 0;
        transform: scale(0);
    }
    50% {
        opacity: 1;
        transform: scale(1);
    }
}

.sparkle {
    display: inline-block;
    animation: sparkle 1.5s ease-in-out infinite;
}

.sparkle:nth-child(2n) { animation-delay: 0.3s; }
.sparkle:nth-child(3n) { animation-delay: 0.6s; }
.sparkle:nth-child(4n) { animation-delay: 0.9s; }

/* ---------- MOBILE OPT ---------- */
@media (max-width: 768px) {
    .image-wrapper {
        margin-bottom: 1rem;
    }
}
</style>
""", unsafe_allow_html=True)

# ==================================================
# DISAPPEARING NO BUTTON (SMOOTH + SAFE)
# ==================================================
def disappearing_no_button():
    components.html("""
<!DOCTYPE html>
<html>
<head>
<style>
body {
    margin: 0;
    height: 160px;
    overflow: hidden;
}
#noBtn {
    position: absolute;
    left: 50%;
    top: 50%;
    transform: translate(-50%, -50%);
    padding: 1rem 3rem;
    font-size: 1.4rem;
    font-family: 'Poppins', sans-serif;
    border-radius: 50px;
    border: 3px solid #c41e3a;
    background: white;
    color: #c41e3a;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

#noBtn:hover {
    box-shadow: 0 0 20px rgba(196, 30, 58, 0.4);
}
</style>
</head>
<body>
<button id="noBtn">😢 No</button>
<script>
const btn = document.getElementById("noBtn");
let lastMove = 0;

function moveBtn() {
    const now = Date.now();
    if (now - lastMove < 120) return;
    lastMove = now;

    const maxX = window.innerWidth - btn.offsetWidth - 10;
    const maxY = window.innerHeight - btn.offsetHeight - 10;

    btn.style.transition = 'all 0.3s cubic-bezier(0.4, 0, 0.2, 1)';
    btn.style.left = Math.random() * maxX + "px";
    btn.style.top = Math.random() * maxY + "px";
}

document.addEventListener("mousemove", e => {
    const r = btn.getBoundingClientRect();
    const dx = e.clientX - (r.left + r.width / 2);
    const dy = e.clientY - (r.top + r.height / 2);
    if (Math.hypot(dx, dy) < 110) moveBtn();
});

btn.addEventListener("click", e => {
    e.preventDefault();
    moveBtn();
});
</script>
</body>
</html>
""", height=170)

# ==================================================
# MAIN VIEW
# ==================================================
if not st.session_state.answered:

    st.markdown('<h1 class="proposal-title">A Special Question For You 💝</h1>', unsafe_allow_html=True)

    images = load_images_as_base64(limit=4)
    if images:
        cols = st.columns(len(images))
        for col, img_b64 in zip(cols, images):
            with col:
                st.markdown(
                    f"""
                    <div class="image-wrapper">
                        <img src="{img_b64}" alt="Special moment">
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.markdown('<h2 class="question-text">Will You Be My Valentine? 💘</h2>', unsafe_allow_html=True)

    _, mid, _ = st.columns([1.5, 1, 1.5])
    with mid:
        if st.button("💖 YES! 💖", use_container_width=True):
            st.session_state.answered = True
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    _, center, _ = st.columns([2, 1, 2])
    with center:
        disappearing_no_button()

# ==================================================
# CELEBRATION VIEW
# ==================================================
else:
    st.balloons()

    st.markdown('<h1 class="proposal-title">YES!!! 💖✨</h1>', unsafe_allow_html=True)
    st.markdown('<h2 class="question-text">You just made me the happiest person alive 🥰</h2>', unsafe_allow_html=True)

    images = load_images_as_base64(limit=2)
    if images:
        cols = st.columns(len(images))
        for i, (col, img_b64) in enumerate(zip(cols, images), start=1):
            with col:
                st.markdown(
                    f"""
                    <div class="image-wrapper celebration-img delay-{i}">
                        <img src="{img_b64}" alt="Celebration">
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.markdown(
        '''<div style="text-align:center;font-size:3rem;margin-top:2rem;">
            <span class="sparkle">💖</span> 
            <span class="sparkle">✨</span> 
            <span class="sparkle">💝</span> 
            <span class="sparkle">⭐</span> 
            <span class="sparkle">💕</span> 
            <span class="sparkle">🌟</span> 
            <span class="sparkle">💗</span>
        </div>''',
        unsafe_allow_html=True
    )