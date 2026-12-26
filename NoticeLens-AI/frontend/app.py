
import html
import requests
import streamlit as st


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="NoticeLens AI | New Year Edition",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

API_URL = "http://127.0.0.1:8000/analyze"


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 15% 10%, #233451 0%, transparent 40%),
        radial-gradient(ellipse at 90% 85%, #382c35 0%, transparent 35%),
        #090e19;
    color: #F5F1E8;
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

#MainMenu,
footer {
    visibility: hidden;
}

/* HERO */

.hero {
    text-align: center;
    padding: 45px 20px 30px;
}

.eyebrow {
    color: #E6BD75;
    letter-spacing: 5px;
    font-size: 13px;
    font-weight: 700;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: clamp(46px, 6vw, 76px);
    font-weight: 600;
    color: #F4DFB3;
    margin: 15px 0 8px;
}

.hero p {
    color: #B7BDC9;
    font-size: 17px;
    line-height: 1.8;
}

.gold-line {
    width: 90px;
    height: 2px;
    background: linear-gradient(
        90deg,
        transparent,
        #E8C27D,
        transparent
    );
    margin: 25px auto;
}

/* GLASS CARDS */

.glass-card {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(230,189,117,0.25);
    border-radius: 18px;
    padding: 25px;
    backdrop-filter: blur(15px);
    box-shadow: 0 12px 35px rgba(0,0,0,0.18);
    margin-bottom: 20px;
}

.card-title {
    color: #E8C27D;
    font-size: 15px;
    letter-spacing: 2px;
    font-weight: 700;
    margin-bottom: 15px;
}

.card-content {
    color: #F5F1E8;
    font-size: 16px;
    line-height: 1.9;
}

/* LISTS */

.glass-card ul {
    padding-left: 24px;
    margin-bottom: 0;
}

.glass-card li {
    color: #F5F1E8;
    font-size: 16px;
    line-height: 1.9;
    margin-bottom: 10px;
}

/* INPUT AREAS */

div[data-testid="stTextArea"] textarea {
    background: #171E30 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #8E744D !important;
    border-radius: 14px !important;
    font-size: 16px !important;
    line-height: 1.8 !important;
    opacity: 1 !important;
    color-scheme: dark;
}

div[data-testid="stTextArea"] textarea:focus {
    border: 1px solid #E8C27D !important;
    box-shadow: 0 0 0 2px rgba(232,194,125,0.15) !important;
}

div[data-testid="stTextArea"] label {
    color: #E8C27D !important;
    font-size: 15px !important;
    font-weight: 700 !important;
}

/* BUTTONS */

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(110deg, #B58A4A, #F0D49C);
    color: #15121A !important;
    border: none;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 700;
    font-size: 15px;
    letter-spacing: 0.5px;
    transition: all 0.25s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: linear-gradient(110deg, #D5AD6C, #FFF0CA);
    box-shadow: 0 5px 22px rgba(230,189,117,0.25);
    transform: translateY(-2px);
}

/* CLARITY SCORE */

.metric-box {
    text-align: center;
    padding: 28px;
    background: rgba(230,189,117,0.07);
    border: 1px solid rgba(230,189,117,0.25);
    border-radius: 18px;
}

.metric-value {
    font-family: 'Playfair Display', serif;
    font-size: 55px;
    color: #F0D49C;
    font-weight: 700;
}

.metric-label {
    color: #B7BDC9;
    font-size: 13px;
    letter-spacing: 2px;
}

/* PROGRESS */

.stProgress > div > div > div {
    background: linear-gradient(90deg, #B58A4A, #F0D49C);
}

/* FOOTER */

.footer {
    text-align: center;
    color: #A7AFBE;
    font-size: 14px;
    line-height: 2;
    margin-top: 65px;
    letter-spacing: 1px;
}

</style>
""")


# ==========================================
# 3. HERO SECTION
# ==========================================

st.html("""
<div class="hero">

    <div class="eyebrow">
        ✦ THE NEW YEAR EDITION ✦
    </div>

    <h1>NoticeLens AI</h1>

    <p>
        Clarity for Every Announcement.
        Intelligence in Every Detail.
    </p>

    <div class="gold-line"></div>

    <p>
        ✧ A smarter way to understand important notices ✧
    </p>

</div>
""")


# ==========================================
# 4. NOTICE INPUT SECTION
# ==========================================

st.html("""
<div class="glass-card">

    <div class="card-title">
        ✦ NOTICE ANALYSIS STUDIO
    </div>

    <div class="card-content">
        Paste your announcement below.
        Our AI will identify important details,
        missing information and unclear statements.
    </div>

</div>
""")

notice_text = st.text_area(
    "Your Notice",
    placeholder=(
        "Paste your notice here...\n\n"
        "Example: All students are informed that..."
    ),
    height=230,
    max_chars=5000,
    key="notice_input"
)

st.caption("Minimum 20 characters · Maximum 5000 characters")

analyze_clicked = st.button(
    "✦  ANALYZE NOTICE  ✦",
    use_container_width=True
)


# ==========================================
# 5. API INTEGRATION
# ==========================================

if analyze_clicked:

    if len(notice_text.strip()) < 20:

        st.warning(
            "Please enter a notice containing at least 20 characters."
        )

    else:

        st.session_state.pop("analysis_result", None)

        with st.spinner("✨ Analyzing your notice... Please wait."):

            try:

                response = requests.post(
                    API_URL,
                    json={"notice": notice_text},
                    timeout=120
                )

                if response.status_code == 200:

                    data = response.json()

                    if not isinstance(data, dict):

                        st.error(
                            "Invalid response format received from backend."
                        )

                    else:

                        st.session_state["analysis_result"] = data
                        st.success("Notice analyzed successfully!")

                else:

                    try:

                        detail = response.json().get(
                            "detail",
                            "Unable to analyze notice."
                        )

                    except ValueError:

                        detail = (
                            "Invalid response received from backend."
                        )

                    st.error(f"Analysis failed: {detail}")

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to FastAPI. "
                    "Please start your backend first."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "The analysis request timed out. Please try again."
                )

            except requests.exceptions.RequestException as error:

                st.error(f"Request error: {error}")

            except ValueError:

                st.error(
                    "The backend returned an invalid JSON response."
                )


# ==========================================
# 6. ANALYSIS RESULTS
# ==========================================

if "analysis_result" in st.session_state:

    result = st.session_state["analysis_result"]


    # --------------------------------------
    # REPORT HEADING
    # --------------------------------------

    st.html("""
    <div class="hero">

        <div class="eyebrow">
            ✦ ANALYSIS COMPLETE ✦
        </div>

        <h1 style="font-size:46px;">
            Your Notice Report
        </h1>

        <div class="gold-line"></div>

    </div>
    """)


    # --------------------------------------
    # AI SUMMARY
    # --------------------------------------

    safe_summary = html.escape(
        str(result.get("summary", "No summary available."))
    )

    st.html(f"""
    <div class="glass-card">

        <div class="card-title">
            ✦ AI SUMMARY
        </div>

        <div class="card-content">
            {safe_summary}
        </div>

    </div>
    """)


    # --------------------------------------
    # CLARITY SCORE
    # --------------------------------------

    try:

        score = int(result.get("clarity_score", 0))

    except (TypeError, ValueError):

        score = 0

    score = max(0, min(100, score))

    col1, col2 = st.columns([1, 2])

    with col1:

        st.html(f"""
        <div class="metric-box">

            <div class="metric-value">
                {score}%
            </div>

            <div class="metric-label">
                CLARITY SCORE
            </div>

        </div>
        """)

    with col2:

        st.html("""
        <div class="glass-card">

            <div class="card-title">
                ✦ CLARITY ASSESSMENT
            </div>

            <div class="card-content">
                A higher score indicates that the notice
                is more understandable and communicates
                its information more clearly.
            </div>

        </div>
        """)

        st.progress(score / 100)


    # --------------------------------------
    # ANALYSIS LIST SECTIONS
    # --------------------------------------

    sections = [
        ("IMPORTANT POINTS", "important_points"),
        ("MISSING INFORMATION", "missing_information"),
        ("CONFUSING STATEMENTS", "confusing_statements")
    ]

    for title, key in sections:

        items = result.get(key, [])

        if isinstance(items, list) and items:

            list_html = "".join(
                f"<li>{html.escape(str(item))}</li>"
                for item in items
            )

        else:

            list_html = "<li>No items identified.</li>"

        st.html(f"""
        <div class="glass-card">

            <div class="card-title">
                ✦ {title}
            </div>

            <ul>
                {list_html}
            </ul>

        </div>
        """)


    # --------------------------------------
    # IMPROVED NOTICE
    # --------------------------------------

    improved_notice = result.get("improved_notice", "")

    st.html("""
    <div class="glass-card">

        <div class="card-title">
            ✦ IMPROVED NOTICE
        </div>

        <div class="card-content">
            Review the refined version of your original notice below.
        </div>

    </div>
    """)

    if isinstance(improved_notice, str) and improved_notice.strip():

        st.text_area(
            "✦ Refined Version",
            value=improved_notice,
            height=350,
            disabled=True,
            key="improved_notice_output"
        )

        st.download_button(
            label="✦ Download Improved Notice",
            data=improved_notice,
            file_name="NoticeLens_Improved_Notice.txt",
            mime="text/plain",
            use_container_width=True
        )

    else:

        st.warning(
            "AI did not return an improved notice. "
            "Please analyze again."
        )


# ==========================================
# 7. FOOTER
# ==========================================

st.html("""
<div class="footer">

    ✦ NOTICE LENS AI · INTELLIGENCE WITH CLARITY ✦

    <br><br>

    Crafted for a clearer tomorrow.

</div>
""")
