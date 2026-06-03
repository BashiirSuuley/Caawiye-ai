"""
Kaabe-AI — Secondary School Academic Platform
Form 1-4 · Student accounts · PDF subjects · 7 AI tools
Powered by Anthropic Claude API
"""
import streamlit as st
import sqlite3, hashlib, json, re, time, io
import requests

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Kaabe-AI", page_icon="🕌",
    layout="wide", initial_sidebar_state="collapsed"
)

# ─────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700;800&family=Syne:wght@700;800&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
html,body,[class*="css"]{font-family:'Outfit',sans-serif!important;background:#06101a!important;color:#dde6f0!important}
.stApp{background:#06101a!important}
#MainMenu,footer,header,.stDeployButton{display:none!important}
section[data-testid="stSidebar"]{display:none!important}
::-webkit-scrollbar{width:4px}
::-webkit-scrollbar-thumb{background:#d97706;border-radius:4px}
input,textarea,.stTextInput input,.stTextArea textarea,
div[data-testid="stTextInput"] input,div[data-testid="stTextArea"] textarea{
  background:#0d1f30!important;border:1.5px solid rgba(245,158,11,.25)!important;
  border-radius:9px!important;color:#f0f6ff!important;font-size:.9rem!important;
  caret-color:#f59e0b!important}
input:focus,textarea:focus{border-color:#f59e0b!important;outline:none!important;box-shadow:0 0 0 2px rgba(245,158,11,.15)!important}
input::placeholder,textarea::placeholder{color:#334155!important}
.stSelectbox>div>div,div[data-testid="stSelectbox"] div[data-baseweb="select"]>div{
  background:#0d1f30!important;border:1.5px solid rgba(245,158,11,.2)!important;border-radius:9px!important;color:#f0f6ff!important}
div[data-testid="stSelectbox"] div[data-baseweb="select"] div{color:#f0f6ff!important;background:#0d1f30!important}
.stButton>button{border-radius:9px!important;font-weight:600!important;font-size:.86rem!important;
  color:#f59e0b!important;background:rgba(245,158,11,.07)!important;border:1px solid rgba(245,158,11,.2)!important;transition:all .15s!important}
.stButton>button:hover{background:rgba(245,158,11,.14)!important;color:#fff!important;border-color:rgba(245,158,11,.4)!important}
button[kind="primary"],.stButton>button[kind="primary"]{
  background:linear-gradient(135deg,#b45309,#f59e0b)!important;border:none!important;
  color:#06101a!important;font-weight:800!important;box-shadow:0 3px 14px rgba(245,158,11,.3)!important}
button[kind="primary"]:hover{box-shadow:0 6px 24px rgba(245,158,11,.45)!important;transform:translateY(-1px)!important}
.stTabs [data-baseweb="tab-list"]{background:transparent!important;border-bottom:1px solid rgba(245,158,11,.15)!important}
.stTabs [data-baseweb="tab"]{background:transparent!important;color:#475569!important;font-weight:600!important;font-size:.84rem!important;border:none!important}
.stTabs [aria-selected="true"]{background:rgba(245,158,11,.1)!important;color:#f59e0b!important;border-bottom:2px solid #f59e0b!important}
div[data-testid="stExpander"]{background:#0d1f30!important;border:1px solid rgba(245,158,11,.12)!important;border-radius:11px!important;margin-bottom:.35rem!important}
div[data-testid="stExpander"] summary{color:#94a3b8!important}
div[data-testid="stRadio"] label{font-size:.84rem!important;color:#94a3b8!important}
.stSlider>div>div>div>div{background:#f59e0b!important}
.stNumberInput input{background:#0d1f30!important;border:1.5px solid rgba(245,158,11,.2)!important;color:#f0f6ff!important;border-radius:9px!important}
.kh{background:linear-gradient(135deg,#06101a,#0a1a28);border-bottom:1px solid rgba(245,158,11,.2);
  padding:.85rem 2rem;display:flex;align-items:center;position:sticky;top:0;z-index:100}
.klogo{font-family:'Syne',sans-serif;font-size:1.4rem;font-weight:800;
  background:linear-gradient(90deg,#f59e0b,#fcd34d);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.klogo-s{font-size:.65rem;color:#475569;text-transform:uppercase;letter-spacing:.08em;margin-top:-3px}
.kbadge{background:rgba(245,158,11,.1);border:1px solid rgba(245,158,11,.22);border-radius:20px;
  padding:.18rem .65rem;font-size:.7rem;color:#f59e0b;font-weight:600;margin-left:auto}
.hero{text-align:center;padding:3rem 1rem 2rem;
  background:radial-gradient(ellipse 70% 45% at 50% 0%,rgba(245,158,11,.07),transparent 70%)}
.hero-t{font-family:'Syne',sans-serif;font-size:2.6rem;font-weight:800;
  background:linear-gradient(135deg,#fde68a,#f59e0b);-webkit-background-clip:text;-webkit-text-fill-color:transparent;line-height:1.1;margin-bottom:.4rem}
.hero-s{font-size:.95rem;color:#64748b;max-width:460px;margin:0 auto}
.acard{background:#0a1825;border:1px solid rgba(245,158,11,.15);border-radius:14px;padding:1.6rem;max-width:400px;margin:0 auto}
.atitle{font-family:'Syne',sans-serif;font-size:1.1rem;font-weight:700;color:#fde68a;margin-bottom:.9rem}
.scard{background:#0a1825;border:1px solid rgba(245,158,11,.1);border-radius:12px;padding:1rem 1.2rem;margin-bottom:.6rem}
.scard-t{font-family:'Syne',sans-serif;font-size:.92rem;font-weight:700;color:#fde68a;margin-bottom:.18rem}
.scard-s{font-size:.73rem;color:#475569}
.shdr{font-family:'Syne',sans-serif;font-size:.95rem;font-weight:700;color:#fde68a;
  border-left:3px solid #f59e0b;padding-left:.65rem;margin:.9rem 0 .6rem}
.tcard{background:#0a1825;border:1px solid rgba(245,158,11,.1);border-radius:11px;
  padding:1rem .7rem;text-align:center;transition:border-color .15s}
.tcard:hover{border-color:rgba(245,158,11,.35)}
.ticon{font-size:1.6rem;margin-bottom:.3rem}
.tname{font-family:'Syne',sans-serif;font-weight:700;color:#fde68a;font-size:.82rem}
.tdesc{font-size:.65rem;color:#475569;margin-top:.1rem}
.rbox{background:#0a1825;border:1px solid rgba(245,158,11,.12);border-radius:12px;
  padding:1.2rem;margin-top:.7rem;line-height:1.85;font-size:.87rem;color:#cbd5e1}
.scrd{background:linear-gradient(135deg,#0b1f0e,#071510);border:1px solid rgba(16,185,129,.3);
  border-radius:14px;padding:1.3rem;text-align:center;margin:.7rem 0}
.snum{font-family:'Syne',sans-serif;font-size:3rem;font-weight:800;color:#34d399}
.slbl{font-size:.8rem;color:#6ee7b7;margin-top:.15rem}
.mu{background:rgba(245,158,11,.07);border:1px solid rgba(245,158,11,.14);border-radius:11px;padding:.7rem .9rem;margin:.35rem 0}
.ma{background:#0a1825;border:1px solid rgba(255,255,255,.05);border-radius:11px;padding:.7rem .9rem;margin:.35rem 0}
.mlbl{font-size:.65rem;font-weight:700;color:#475569;text-transform:uppercase;letter-spacing:.05em;margin-bottom:.2rem}
.pb{background:#0d1f30;border-radius:99px;height:4px;overflow:hidden;margin:.35rem 0}
.pf{height:4px;background:linear-gradient(90deg,#d97706,#f59e0b);border-radius:99px;transition:width .3s}
.fbtn{background:#0a1825;border:2px solid rgba(245,158,11,.18);border-radius:11px;padding:.8rem .6rem;text-align:center;transition:all .15s}
.fbtn.on{border-color:#f59e0b;background:rgba(245,158,11,.09)}
.fnum{font-family:'Syne',sans-serif;font-size:1.2rem;font-weight:800;color:#f59e0b}
.flbl{font-size:.65rem;color:#475569;margin-top:.08rem}
.uz{border:2px dashed rgba(245,158,11,.2);border-radius:12px;padding:1.8rem;text-align:center;color:#475569;font-size:.82rem}
.chip{background:#0a1825;border:1px solid rgba(245,158,11,.1);border-radius:7px;
  padding:.4rem .8rem;display:inline-block;margin:.18rem;font-size:.73rem;color:#94a3b8}
.chip b{color:#f59e0b;display:block;font-size:.85rem}
.exp-l{background:rgba(245,158,11,.04);border-left:3px solid #f59e0b;border-radius:0 7px 7px 0;
  padding:.45rem .8rem;font-size:.76rem;color:#94a3b8;margin-top:.35rem}
.ibox{background:rgba(245,158,11,.04);border:1px solid rgba(245,158,11,.15);
  border-radius:9px;padding:.7rem .9rem;font-size:.78rem;color:#94a3b8;margin:.35rem 0}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PDF TEXT EXTRACTION
# Strategy: send PDF directly to Claude as a document (native support)
# Works for ALL PDFs — digital, scanned, any format
# No extra libraries needed — just base64 encode
# ─────────────────────────────────────────────
def extract_pdf_text(pdf_bytes, max_chars=12000):
    """Try fast text extraction from digital PDFs using pypdf."""
    try:
        import pypdf
        reader = pypdf.PdfReader(io.BytesIO(pdf_bytes))
        text = ""
        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"
            if len(text) >= max_chars:
                break
        return text[:max_chars].strip()
    except Exception:
        return ""

def extract_pdf_with_claude(pdf_bytes, api_key, max_chars=15000):
    """
    Send PDF directly to Claude as a native document.
    Claude reads it natively — works for scanned AND digital PDFs.
    No OCR library, no system packages, no image conversion needed.
    Only uses: base64 (built-in) + requests (already installed).
    """
    import base64

    # Limit PDF size to 20MB to avoid API errors
    MAX_PDF_SIZE = 20 * 1024 * 1024
    if len(pdf_bytes) > MAX_PDF_SIZE:
        # Truncate by taking first ~20MB — Claude will read what it can
        pdf_bytes = pdf_bytes[:MAX_PDF_SIZE]

    pdf_b64 = base64.b64encode(pdf_bytes).decode()

    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }
    body = {
        "model": "claude-haiku-4-5-20251001",
        "max_tokens": 4000,
        "messages": [{
            "role": "user",
            "content": [
                {
                    "type": "document",
                    "source": {
                        "type": "base64",
                        "media_type": "application/pdf",
                        "data": pdf_b64,
                    },
                },
                {
                    "type": "text",
                    "text": (
                        "This is a textbook. Extract and transcribe ALL the text content. "
                        "Include chapter titles, headings, body text, definitions, formulas, and lists. "
                        "Preserve the structure. Output only the text content, nothing else."
                    ),
                },
            ],
        }],
    }

    try:
        resp = requests.post(
            "https://api.anthropic.com/v1/messages",
            headers=headers, json=body, timeout=120,
        )
    except requests.exceptions.Timeout:
        return "__err__Request timed out. PDF may be too large. Try a smaller PDF."
    except Exception as e:
        return f"__err__Connection error: {e}"

    if resp.status_code == 401:
        return "__invalid_key__"
    if resp.status_code == 429:
        return "__err__Rate limit (429). Wait 1 minute and try again."
    if resp.status_code == 400:
        err_msg = resp.json().get("error", {}).get("message", resp.text[:150])
        return f"__err__API error: {err_msg}"
    if resp.status_code != 200:
        return f"__err__Claude error {resp.status_code}: {resp.text[:150]}"

    text = resp.json()["content"][0]["text"].strip()
    return text[:max_chars]

# ─────────────────────────────────────────────
# UTILS
# ─────────────────────────────────────────────
def hash_pw(pw):
    return hashlib.sha256(pw.encode()).hexdigest()

# ─────────────────────────────────────────────
# DATABASE  — stores extracted TEXT, not binary PDF
# ─────────────────────────────────────────────
DB = "kaabe.db"

def get_db():
    c = sqlite3.connect(DB, check_same_thread=False)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    db = get_db()
    db.executescript("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        full_name TEXT,
        form INTEGER DEFAULT 1,
        api_key TEXT DEFAULT '',
        created_at TEXT DEFAULT (datetime('now'))
    );
    CREATE TABLE IF NOT EXISTS subjects(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        form INTEGER NOT NULL,
        name TEXT NOT NULL,
        pdf_name TEXT DEFAULT '',
        pdf_text TEXT DEFAULT '',
        created_at TEXT DEFAULT (datetime('now'))
    );
    CREATE TABLE IF NOT EXISTS sessions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        subject_id INTEGER,
        tool TEXT,
        score INTEGER,
        total INTEGER,
        created_at TEXT DEFAULT (datetime('now'))
    );
    CREATE TABLE IF NOT EXISTS admins(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    );
    """)
    # migrate old DBs
    for col, tdef in [("pdf_name","TEXT DEFAULT ''"), ("pdf_text","TEXT DEFAULT ''")]:
        try:
            db.execute(f"ALTER TABLE subjects ADD COLUMN {col} {tdef}")
            db.commit()
        except: pass
    try:
        db.execute("INSERT INTO admins(username,password) VALUES(?,?)",
                   ("admin", hash_pw("admin123")))
        db.commit()
    except: pass
    db.close()

def db_q(sql, params=(), one=False):
    db = get_db()
    cur = db.execute(sql, params)
    rows = cur.fetchone() if one else cur.fetchall()
    db.close()
    if rows is None: return None
    return dict(rows) if one else [dict(r) for r in rows]

def db_w(sql, params=()):
    db = get_db()
    db.execute(sql, params)
    db.commit()
    db.close()

def register_user(username, password, full_name, form):
    db = get_db()
    try:
        db.execute("INSERT INTO users(username,password,full_name,form) VALUES(?,?,?,?)",
                   (username.strip().lower(), hash_pw(password), full_name.strip(), form))
        db.commit()
        return True, "Account created!"
    except sqlite3.IntegrityError:
        return False, "Username already taken."
    finally:
        db.close()

def login_user(u, p):
    return db_q("SELECT * FROM users WHERE username=? AND password=?",
                (u.strip().lower(), hash_pw(p)), one=True)

def login_admin(u, p):
    return db_q("SELECT * FROM admins WHERE username=? AND password=?",
                (u.strip().lower(), hash_pw(p)), one=True)

def get_subjects(form):
    return db_q("SELECT id,form,name,pdf_name FROM subjects WHERE form=? ORDER BY name", (form,))

def get_subject_text(sid):
    """Fetch only the extracted text — fast, small."""
    row = db_q("SELECT pdf_text,name FROM subjects WHERE id=?", (sid,), one=True)
    return row["pdf_text"] if row else ""

def add_subject(form, name, pdf_name, pdf_text):
    db_w("INSERT INTO subjects(form,name,pdf_name,pdf_text) VALUES(?,?,?,?)",
         (form, name, pdf_name, pdf_text))

def delete_subject(sid):
    db_w("DELETE FROM subjects WHERE id=?", (sid,))

def save_session(uid, sid, tool, score=None, total=None):
    db_w("INSERT INTO sessions(user_id,subject_id,tool,score,total) VALUES(?,?,?,?,?)",
         (uid, sid, tool, score, total))

def get_stats(uid):
    return db_q("SELECT tool,score,total FROM sessions WHERE user_id=?", (uid,))

init_db()

# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
for k, v in [("user",None),("admin",None),("page","home"),
             ("sub",None),("tool",None),("result",None),
             ("qdata",None),("qans",{}),("qsub",False),
             ("chat",[]),("focus","")]:
    if k not in st.session_state:
        st.session_state[k] = v

# ─────────────────────────────────────────────
# GEMINI  — plain text only, no binary upload
# ─────────────────────────────────────────────
CLAUDE_URL = "https://api.anthropic.com/v1/messages"
CLAUDE_MODEL = "claude-haiku-4-5-20251001"  # fast + affordable

def ask_claude(api_key, prompt, tokens=2000, json_mode=False):
    """Call Claude API. Returns response text or raises ValueError."""
    if not api_key:
        raise ValueError("⚠️ Add your Claude API key in Settings.")
    
    system = "You are an expert secondary school teacher. Be clear, accurate and helpful."
    if json_mode:
        system += " Always respond with valid JSON only. No markdown, no explanation outside JSON."

    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json"
    }
    body = {
        "model": CLAUDE_MODEL,
        "max_tokens": tokens,
        "system": system,
        "messages": [{"role": "user", "content": prompt}]
    }
    try:
        resp = requests.post(CLAUDE_URL, headers=headers, json=body, timeout=45)
    except requests.exceptions.Timeout:
        raise ValueError("⏱️ Request timed out. Try again.")
    except requests.exceptions.ConnectionError:
        raise ValueError("🌐 Connection error. Check your internet.")

    if resp.status_code == 429:
        raise ValueError("🚫 Rate limit (429). Wait 1 minute and try again.")
    if resp.status_code == 401:
        raise ValueError("🔑 Invalid API key. Check your Claude API key in Settings.")
    if resp.status_code == 400:
        raise ValueError(f"Bad request: {resp.json().get('error',{}).get('message','Unknown error')}")
    if resp.status_code != 200:
        raise ValueError(f"Claude error {resp.status_code}: {resp.text[:150]}")
    
    data = resp.json()
    return data["content"][0]["text"]

def jparse(raw):
    try:
        return json.loads(re.sub(r"```json|```", "", raw).strip())
    except:
        m = re.search(r'\{.*\}', raw, re.DOTALL)
        if m:
            try: return json.loads(m.group())
            except: pass
        return {}

# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
def hdr():
    u = st.session_state.user
    badge = ('<div class="kbadge">⚙️ Admin</div>' if st.session_state.admin
             else f'<div class="kbadge">📚 {u["full_name"]}</div>' if u
             else '<div class="kbadge">🔐 Guest</div>')
    st.markdown(f"""
    <div class="kh">
      <div><div class="klogo">كعبة · Kaabe-AI</div>
      <div class="klogo-s">Secondary School AI Platform</div></div>
      {badge}
    </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PAGE: HOME
# ─────────────────────────────────────────────
def page_home():
    hdr()
    st.markdown('<div class="hero"><div class="hero-t">Learn Smarter.<br>Study Deeper.</div><div class="hero-s">AI study tools for Form 1–4 students.</div></div>', unsafe_allow_html=True)
    _, col, _ = st.columns([1,2,1])
    with col:
        t1, t2, t3 = st.tabs(["🔐 Login","✨ Sign Up","⚙️ Admin"])
        with t1:
            st.markdown('<div class="acard"><div class="atitle">Welcome Back</div>', unsafe_allow_html=True)
            u = st.text_input("Username", key="li_u", placeholder="username")
            p = st.text_input("Password", type="password", key="li_p", placeholder="••••••••")
            if st.button("Login →", type="primary", use_container_width=True, key="btn_li"):
                if u and p:
                    row = login_user(u, p)
                    if row:
                        st.session_state.user = row
                        st.session_state.page = "dash"
                        st.rerun()
                    else:
                        st.error("Wrong username or password.")
                else:
                    st.warning("Fill all fields.")
            st.markdown('</div>', unsafe_allow_html=True)

        with t2:
            st.markdown('<div class="acard"><div class="atitle">Create Account</div>', unsafe_allow_html=True)
            fn  = st.text_input("Full Name",       key="su_fn", placeholder="Ahmed Hassan")
            un  = st.text_input("Username",         key="su_u",  placeholder="ahmed123")
            pw  = st.text_input("Password",         type="password", key="su_p",  placeholder="min 6 chars")
            pw2 = st.text_input("Confirm Password", type="password", key="su_p2", placeholder="repeat")
            fm  = st.selectbox("Form", [1,2,3,4], format_func=lambda x: f"Form {x}", key="su_fm")
            if st.button("Create Account →", type="primary", use_container_width=True, key="btn_su"):
                if all([fn,un,pw,pw2]):
                    if pw!=pw2:      st.error("Passwords don't match.")
                    elif len(pw)<6:  st.error("Password too short.")
                    else:
                        ok, msg = register_user(un, pw, fn, fm)
                        st.success(msg+" Please login.") if ok else st.error(msg)
                else:
                    st.warning("Fill all fields.")
            st.markdown('</div>', unsafe_allow_html=True)

        with t3:
            st.markdown('<div class="acard"><div class="atitle">Admin Login</div>', unsafe_allow_html=True)
            au = st.text_input("Admin Username", key="au", placeholder="admin")
            ap = st.text_input("Admin Password", type="password", key="ap")
            if st.button("Admin Login →", type="primary", use_container_width=True, key="btn_adm"):
                row = login_admin(au, ap)
                if row:
                    st.session_state.admin = row
                    st.session_state.page  = "admin"
                    st.rerun()
                else:
                    st.error("Invalid credentials.")
            st.caption("Default: admin / admin123")
            st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PAGE: ADMIN
# ─────────────────────────────────────────────
def page_admin():
    hdr()
    if st.button("← Logout", key="adm_out"):
        st.session_state.admin = None
        st.session_state.page  = "home"
        st.rerun()

    st.markdown('<div class="shdr">⚙️ Admin Panel</div>', unsafe_allow_html=True)
    tb1, tb2, tb3 = st.tabs(["📚 Subjects","👥 Students","📊 Stats"])

    with tb1:
        st.markdown('<div class="shdr">Upload Subject PDF</div>', unsafe_allow_html=True)
        st.markdown('<div class="ibox">📄 Fill in the subject name, upload a PDF, enter your Claude API key, then click Add Subject. Claude will read the PDF automatically — works for both digital and scanned PDFs.</div>', unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            af  = st.selectbox("Form", [1,2,3,4], format_func=lambda x:f"Form {x}", key="af")
            an  = st.text_input("Subject Name", key="an", placeholder="e.g. Mathematics")
            ak  = st.text_input("Claude API Key", type="password", key="ak",
                                placeholder="sk-ant-…")
        with c2:
            apdf = st.file_uploader("Subject PDF", type=["pdf"], key="apdf")
            if apdf:
                kb = round(len(apdf.getvalue())/1024, 1)
                st.markdown(f'<div class="ibox">📄 <b>{apdf.name}</b> · {kb} KB</div>',
                            unsafe_allow_html=True)

        if st.button("➕ Add Subject", type="primary", key="btn_as"):
            if not an.strip():
                st.warning("Enter a subject name.")
            elif not apdf:
                st.warning("Upload a PDF file.")
            elif not ak.strip():
                st.warning("Enter your Claude API key.")
            else:
                pdf_bytes = apdf.read()
                subject_name = an.strip()
                kb = round(len(pdf_bytes)/1024, 1)

                # Try fast pypdf extraction first (free, instant)
                with st.spinner("📖 Reading PDF…"):
                    pdf_text = extract_pdf_text(pdf_bytes)

                if pdf_text.strip() and len(pdf_text) > 200:
                    # Digital PDF — enough text extracted
                    add_subject(af, subject_name, apdf.name, pdf_text)
                    st.success(f"✅ '{subject_name}' added to Form {af}! ({len(pdf_text):,} chars)")
                    st.rerun()
                else:
                    # Scanned or low-text PDF — use Claude to read it
                    with st.spinner(f"📄 Claude is reading the PDF ({kb} KB)… this may take 30–90 seconds"):
                        result = extract_pdf_with_claude(pdf_bytes, ak.strip())

                    if result == "__invalid_key__":
                        st.error("🔑 Invalid Claude API key. Check and try again.")
                    elif isinstance(result, str) and result.startswith("__err__"):
                        st.error(f"❌ {result[7:]}")
                    elif result and result.strip():
                        add_subject(af, subject_name, apdf.name, result)
                        st.success(f"✅ '{subject_name}' added to Form {af}! ({len(result):,} chars read by Claude)")
                        st.rerun()
                    else:
                        st.error("❌ Could not read PDF. Try a different file.")

        st.markdown('<div class="shdr">All Subjects</div>', unsafe_allow_html=True)
        for fn in [1,2,3,4]:
            subs = get_subjects(fn)
            if subs:
                with st.expander(f"Form {fn} — {len(subs)} subject(s)"):
                    for s in subs:
                        ca, cb = st.columns([4,1])
                        with ca:
                            pdf_tag = f"📄 {s['pdf_name']}" if s.get("pdf_name") else "📝 No PDF"
                            st.markdown(f"**{s['name']}** &nbsp; <span style='font-size:.72rem;color:#64748b'>{pdf_tag}</span>", unsafe_allow_html=True)
                        with cb:
                            if st.button("🗑️", key=f"ds_{s['id']}"):
                                delete_subject(s['id'])
                                st.rerun()

    with tb2:
        users = db_q("SELECT id,username,full_name,form,created_at FROM users ORDER BY created_at DESC")
        st.markdown(f'<div class="shdr">👥 {len(users)} Students</div>', unsafe_allow_html=True)
        for u in users:
            st.markdown(f'<div class="scard"><div class="scard-t">{u["full_name"]} <span style="color:#475569">(@{u["username"]})</span></div><div class="scard-s">Form {u["form"]} · Joined {u["created_at"][:10]}</div></div>', unsafe_allow_html=True)

    with tb3:
        nu = db_q("SELECT COUNT(*) n FROM users",    one=True)["n"]
        ns = db_q("SELECT COUNT(*) n FROM sessions", one=True)["n"]
        nb = db_q("SELECT COUNT(*) n FROM subjects", one=True)["n"]
        c1,c2,c3 = st.columns(3)
        for col,icon,lbl,val in [(c1,"👨‍🎓","Students",nu),(c2,"📖","Sessions",ns),(c3,"📚","Subjects",nb)]:
            with col:
                st.markdown(f'<div class="tcard"><div class="ticon">{icon}</div><div class="tname" style="font-size:2rem">{val}</div><div class="tdesc">{lbl}</div></div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PAGE: DASHBOARD
# ─────────────────────────────────────────────
def page_dash():
    u = st.session_state.user
    hdr()
    _, cn = st.columns([4,1])
    with cn:
        if st.button("⚙️ Settings", key="gs"): st.session_state.page="settings"; st.rerun()
        if st.button("🚪 Logout",   key="lo"):
            st.session_state.user=None; st.session_state.page="home"; st.rerun()

    st.markdown(f"""
    <div style="padding:1rem 0 .3rem">
      <div style="font-family:'Syne',sans-serif;font-size:1.4rem;font-weight:800;color:#fde68a">
        Salaam, {u['full_name'].split()[0]}! 👋
      </div>
      <div style="color:#475569;font-size:.83rem;margin-top:.15rem">
        You are in <b style="color:#f59e0b">Form {u['form']}</b> — choose a subject.
      </div>
    </div>""", unsafe_allow_html=True)

    # Form selector
    st.markdown('<div class="shdr">📋 Select Form</div>', unsafe_allow_html=True)
    fc = st.columns(4)
    for i, fn in enumerate([1,2,3,4]):
        with fc[i]:
            on = "on" if u["form"]==fn else ""
            st.markdown(f'<div class="fbtn {on}"><div class="fnum">F{fn}</div><div class="flbl">Form {fn}</div></div>', unsafe_allow_html=True)
            if st.button(f"F{fn}", key=f"sf{fn}", use_container_width=True):
                db_w("UPDATE users SET form=? WHERE id=?", (fn, u["id"]))
                st.session_state.user["form"] = fn
                st.rerun()

    # Subjects
    st.markdown(f'<div class="shdr">📚 Form {u["form"]} Subjects</div>', unsafe_allow_html=True)
    subs = get_subjects(u["form"])
    if not subs:
        st.markdown('<div class="uz">📭 No subjects yet.<br><span style="color:#f59e0b;font-size:.78rem">Ask your teacher to upload subjects.</span></div>', unsafe_allow_html=True)
    else:
        sc = st.columns(3)
        for i, s in enumerate(subs):
            with sc[i%3]:
                pdf_tag = f"📄 {s['pdf_name']}" if s.get("pdf_name") else "📝 No PDF"
                st.markdown(f'<div class="scard"><div class="scard-t">📘 {s["name"]}</div><div class="scard-s">{pdf_tag}</div><div style="font-size:.7rem;color:#475569;margin-top:.2rem">✏️ Type your focus area when you open</div></div>', unsafe_allow_html=True)
                if st.button("Open →", key=f"os_{s['id']}", use_container_width=True, type="primary"):
                    st.session_state.sub    = s
                    st.session_state.tool   = None
                    st.session_state.result = None
                    st.session_state.qdata  = None
                    st.session_state.qans   = {}
                    st.session_state.qsub   = False
                    st.session_state.chat   = []
                    st.session_state.focus  = ""
                    st.session_state.page   = "subject"
                    st.rerun()

    # Stats
    stats = get_stats(u["id"])
    if stats:
        st.markdown('<div class="shdr">📊 Activity</div>', unsafe_allow_html=True)
        tu = {}
        for s in stats: tu[s["tool"]] = tu.get(s["tool"],0)+1
        c1,c2,c3 = st.columns(3)
        with c1: st.markdown(f'<div class="chip"><b>{len(stats)}</b>Sessions</div>', unsafe_allow_html=True)
        with c2:
            qs = [s for s in stats if s["tool"]=="quiz" and s["score"] is not None and s["total"]]
            avg = int(sum(s["score"]/s["total"]*100 for s in qs)/len(qs)) if qs else 0
            st.markdown(f'<div class="chip"><b>{avg}%</b>Avg Quiz</div>', unsafe_allow_html=True)
        with c3:
            fav = max(tu, key=tu.get) if tu else "—"
            st.markdown(f'<div class="chip"><b>{fav}</b>Fav Tool</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# PAGE: SUBJECT
# ─────────────────────────────────────────────
TOOLS = [
    ("📖","read",    "Read & Study","AI explains your topic"),
    ("❓","mcq",     "MCQ",         "Multiple choice Qs"),
    ("📝","exam",    "Exam",        "Full exam + key"),
    ("🧪","quiz",    "Quiz Me",     "Scored quiz"),
    ("🃏","flash",   "Flashcards",  "Key term cards"),
    ("✏️","summary", "Summary",     "Concise notes"),
    ("💬","tutor",   "AI Tutor",    "Live chat"),
]

def page_subject():
    u   = st.session_state.user
    sub = st.session_state.sub
    if not sub:
        st.session_state.page = "dash"; st.rerun(); return

    hdr()
    cb, _, cs = st.columns([1,4,1])
    with cb:
        if st.button("← Back", key="bk"):
            st.session_state.page="dash"; st.rerun()
    with cs:
        if st.button("⚙️", key="st_btn"):
            st.session_state.page="settings"; st.rerun()

    st.markdown(f'<div style="padding:.6rem 0"><div style="font-family:\'Syne\',sans-serif;font-size:1.3rem;font-weight:800;color:#fde68a">📘 {sub["name"]}</div><div style="color:#475569;font-size:.78rem">Form {u["form"]} · {sub.get("pdf_name") or "No PDF"}</div></div>', unsafe_allow_html=True)

    api_key = u.get("api_key","")
    if not api_key:
        st.warning("⚠️ No Claude API key. Add it in ⚙️ Settings.", icon="🔑")

    # ── FOCUS AREA ────────────────────────────────────────────
    st.markdown('<div class="shdr">🎯 Focus Area</div>', unsafe_allow_html=True)
    st.markdown('<div class="ibox">Type the topic or chapter you want to study. The AI will use the subject PDF + your focus area to answer.</div>', unsafe_allow_html=True)

    QLIST = ["All topics","Chapter 1","Key definitions","Formulas & rules","Exam topics"]
    qc = st.columns(len(QLIST))
    for i, q in enumerate(QLIST):
        with qc[i]:
            if st.button(q, key=f"q{i}", use_container_width=True):
                st.session_state.focus = q
                st.rerun()

    focus = st.text_input(
        "focus", value=st.session_state.focus,
        placeholder="e.g.  Photosynthesis  or  Chapter 4: Algebra  or  All topics",
        key="fi", label_visibility="collapsed"
    )
    if focus != st.session_state.focus:
        st.session_state.focus = focus

    focus = focus.strip()
    ctx   = f"the topic '{focus}'" if focus else "the full subject"
    lbl   = focus or "Whole Subject"
    st.caption(f"▸ Focus: {lbl}")

    # ── TOOLS ─────────────────────────────────────────────────
    st.markdown('<div class="shdr">🛠️ Tools</div>', unsafe_allow_html=True)
    tc = st.columns(len(TOOLS))
    for i,(icon,tid,name,desc) in enumerate(TOOLS):
        with tc[i]:
            st.markdown(f'<div class="tcard"><div class="ticon">{icon}</div><div class="tname">{name}</div><div class="tdesc">{desc}</div></div>', unsafe_allow_html=True)
            if st.button(name, key=f"t_{tid}", use_container_width=True):
                st.session_state.tool   = tid
                st.session_state.result = None
                st.session_state.qdata  = None
                st.session_state.qans   = {}
                st.session_state.qsub   = False
                st.rerun()

    tool = st.session_state.tool
    if not tool:
        return

    # ── Fetch PDF text ONCE per subject, cache in session ─────
    pdf_cache_key = f"pdftxt_{sub['id']}"
    if pdf_cache_key not in st.session_state:
        st.session_state[pdf_cache_key] = get_subject_text(sub["id"])
    pdf_text = st.session_state[pdf_cache_key]

    # Build context snippet: find paragraphs relevant to focus
    def get_ctx_snippet(text, focus_query, max_chars=3000):
        if not text: return ""
        if not focus_query:
            return text[:max_chars]
        # find the most relevant section containing focus keywords
        keywords = focus_query.lower().split()
        lines = text.split("\n")
        scored = []
        for i, line in enumerate(lines):
            score = sum(1 for kw in keywords if kw in line.lower())
            scored.append((score, i, line))
        scored.sort(reverse=True)
        # take top matching lines + surrounding context
        selected = set()
        for score, idx, line in scored[:8]:
            if score > 0:
                for j in range(max(0,idx-3), min(len(lines),idx+8)):
                    selected.add(j)
        if not selected:
            return text[:max_chars]
        snippet = "\n".join(lines[j] for j in sorted(selected))
        return snippet[:max_chars]

    ctx_text = get_ctx_snippet(pdf_text, focus)

    def build_prompt(instruction):
        """Combine book excerpt + focus + instruction."""
        parts = [f"Subject: {sub['name']} | Form {u['form']}"]
        if ctx_text:
            parts.append(f"\n--- RELEVANT BOOK CONTENT ---\n{ctx_text}\n--- END ---")
        parts.append(f"\nStudent focus area: {lbl}")
        parts.append(f"\nTask: {instruction}")
        return "\n".join(parts)

    def ok():
        if not api_key:
            st.error("⚠️ Add Claude API key in Settings."); return False
        return True

    def ask(instruction, tokens=2000, jm=False):
        try:
            prompt = build_prompt(instruction)
            r = ask_claude(api_key, prompt, tokens=tokens, json_mode=jm)
            save_session(u["id"], sub["id"], tool)
            return r
        except Exception as e:
            st.error(str(e)); return None

    sname = sub["name"]
    form  = u["form"]

    st.markdown("---")
    tlbl = {t[1]:f"{t[0]} {t[2]}" for t in TOOLS}
    st.markdown(f'<div class="shdr">{tlbl.get(tool,"")}</div>', unsafe_allow_html=True)

    # ── READ ──────────────────────────────────────────────────
    if tool == "read":
        c1,c2 = st.columns(2)
        with c1: depth = st.selectbox("Level",["Simple","Standard","Advanced"],key="rd")
        with c2: lang  = st.selectbox("Language",["English","Somali","Both"],key="rl")
        if st.button("📖 Generate Notes", type="primary", use_container_width=True):
            if not ok(): st.stop()
            with st.spinner("Generating…"):
                li = ("Write in Somali." if lang=="Somali"
                      else "Write in both English and Somali." if lang=="Both"
                      else "Write in English.")
                r = ask(
                    f"You are an expert secondary school teacher.\n"
                    f"Explain {ctx} for Form {form} students at {depth} level. {li}\n"
                    f"Include: key concepts, definitions, formulas, worked examples, exam tips.\n"
                    f"Use clear headings and bullet points. Be thorough.", tokens=2500)
                if r: st.session_state.result = r
        if st.session_state.result:
            st.markdown(f'<div class="rbox">{st.session_state.result}</div>', unsafe_allow_html=True)

    # ── MCQ ───────────────────────────────────────────────────
    elif tool == "mcq":
        c1,c2 = st.columns(2)
        with c1: n = st.slider("Questions",5,25,10,key="mn")
        with c2: d = st.selectbox("Difficulty",["Easy","Medium","Hard","Mixed"],key="md")
        if st.button("❓ Generate MCQ", type="primary", use_container_width=True):
            if not ok(): st.stop()
            with st.spinner("Generating…"):
                r = ask(
                    f"Create {n} MCQ questions about {ctx} for Form {form} students.\n"
                    f"Difficulty: {d}. 4 options each (A,B,C,D). One correct answer.\n"
                    f"Base questions on the book content provided. Do NOT say 'according to the text'.\n"
                    f'JSON only: {{"questions":[{{"n":1,"q":"...","o":{{"A":"...","B":"...","C":"...","D":"..."}},"c":"A","e":"why"}}]}}',
                    tokens=3500, jm=True)
                if r: st.session_state.result = jparse(r)

        if st.session_state.result and isinstance(st.session_state.result,dict):
            for q in st.session_state.result.get("questions",[]):
                o=q.get("o",{}); c=q.get("c",""); e=q.get("e","")
                st.markdown(f'<div style="margin-bottom:.8rem;padding:.85rem;background:#0a1825;border:1px solid rgba(245,158,11,.1);border-radius:11px">', unsafe_allow_html=True)
                st.markdown(f'**Q{q.get("n","")}.**  {q.get("q","")}')
                for k,v in o.items():
                    col = "#34d399" if k==c else "#94a3b8"
                    ico = "✓ " if k==c else ""
                    st.markdown(f'<div style="color:{col};font-size:.82rem;padding:.15rem .45rem">{ico}<b>{k})</b> {v}</div>', unsafe_allow_html=True)
                if e: st.markdown(f'<div class="exp-l">💡 {e}</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

    # ── EXAM ──────────────────────────────────────────────────
    elif tool == "exam":
        c1,c2 = st.columns(2)
        with c1: nq = st.slider("Questions",10,40,20,key="en")
        with c2: mk = st.number_input("Marks",20,100,40,step=5,key="em")
        es = st.checkbox("Include essay questions",value=True,key="ee")
        if st.button("📝 Generate Exam", type="primary", use_container_width=True):
            if not ok(): st.stop()
            with st.spinner("Generating…"):
                r = ask(
                    f"Write a formal secondary school exam on {ctx} for Form {form} {sname}.\n"
                    f"Total: {nq} questions, {mk} marks.\n"
                    f"Section A: Short answer (1–2 marks)\n"
                    f"Section B: Structured questions (4–8 marks)\n"
                    f"{'Section C: 2 essay questions (10+ marks)' if es else ''}\n"
                    f"End with a complete ANSWER KEY / MARKING SCHEME.", tokens=3500)
                if r: st.session_state.result = r
        if st.session_state.result:
            st.markdown(f'<div class="rbox">{st.session_state.result}</div>', unsafe_allow_html=True)
            st.download_button("📥 Download",st.session_state.result,
                file_name=f"exam_{sname.replace(' ','_')}_F{form}.txt", use_container_width=True)

    # ── QUIZ ──────────────────────────────────────────────────
    elif tool == "quiz":
        c1,c2 = st.columns(2)
        with c1: nq2 = st.slider("Questions",3,15,8,key="qn")
        with c2: qd  = st.selectbox("Difficulty",["Mixed","Easy","Medium","Hard"],key="qd")
        if st.button("🧪 Start Quiz", type="primary", use_container_width=True):
            if not ok(): st.stop()
            with st.spinner("Generating…"):
                r = ask(
                    f"Create exactly {nq2} MCQ questions on {ctx} for Form {form} {sname}.\n"
                    f"Difficulty: {qd}. 4 options each. Base on book content.\n"
                    f'JSON only: {{"questions":[{{"n":1,"q":"...","o":{{"A":"...","B":"...","C":"...","D":"..."}},"c":"A","e":"..."}}]}}',
                    tokens=3000, jm=True)
                if r:
                    st.session_state.qdata = jparse(r)
                    st.session_state.qans  = {}
                    st.session_state.qsub  = False

        if st.session_state.qdata and not st.session_state.qsub:
            qs = st.session_state.qdata.get("questions",[])
            st.markdown("---")
            for q in qs:
                n2=q.get("n",""); o2=q.get("o",{})
                st.markdown(f'<div style="font-weight:600;color:#fde68a;margin-top:.65rem">Q{n2}. {q.get("q","")}</div>', unsafe_allow_html=True)
                ch = st.radio(f"r{n2}", list(o2.keys()),
                    format_func=lambda k,o=o2: f"{k})  {o[k]}",
                    key=f"qa_{n2}", label_visibility="collapsed")
                if ch: st.session_state.qans[str(n2)] = ch
            done=len(st.session_state.qans); tot=len(qs)
            pct=int(done/tot*100) if tot else 0
            st.markdown(f'<div class="pb"><div class="pf" style="width:{pct}%"></div></div>', unsafe_allow_html=True)
            st.caption(f"{done}/{tot} answered")
            if st.button("✅ Submit", type="primary", use_container_width=True, key="qs_btn"):
                st.session_state.qsub=True; st.rerun()

        elif st.session_state.qdata and st.session_state.qsub:
            qs=st.session_state.qdata.get("questions",[]); ans=st.session_state.qans
            sc2=sum(1 for q in qs if ans.get(str(q.get("n","")))==q.get("c",""))
            tot=len(qs); pct=int(sc2/tot*100) if tot else 0
            grade=("Excellent 🌟" if pct>=90 else "Very Good ✅" if pct>=75
                   else "Good 👍" if pct>=60 else "Needs Review 📚")
            st.markdown(f'<div class="scrd"><div class="snum">{pct}%</div><div class="slbl">{sc2}/{tot} · {grade}</div></div>', unsafe_allow_html=True)
            save_session(u["id"],sub["id"],"quiz",sc2,tot)
            for q in qs:
                n2=str(q.get("n","")); o2=q.get("o",{}); c2=q.get("c","")
                ch=ans.get(n2,""); e2=q.get("e",""); ok2=ch==c2
                bd="rgba(16,185,129,.3)" if ok2 else "rgba(239,68,68,.3)"
                st.markdown(f'<div style="border:1px solid {bd};border-radius:10px;padding:.75rem;margin-bottom:.45rem">', unsafe_allow_html=True)
                st.markdown(f'{"✅" if ok2 else "❌"} **Q{n2}.** {q.get("q","")}')
                for k,v in o2.items():
                    if k==c2:              col2,tag="#34d399"," ✓"
                    elif k==ch and k!=c2:  col2,tag="#f87171"," ✗ yours"
                    else:                  col2,tag="#475569",""
                    st.markdown(f'<div style="color:{col2};font-size:.8rem;padding:.15rem .45rem"><b>{k})</b> {v}{tag}</div>', unsafe_allow_html=True)
                if e2: st.markdown(f'<div class="exp-l">💡 {e2}</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            ra,rb = st.columns(2)
            with ra:
                if st.button("🔄 Try Again", use_container_width=True):
                    st.session_state.qans={}; st.session_state.qsub=False; st.rerun()
            with rb:
                if st.button("🆕 New Quiz", use_container_width=True):
                    st.session_state.qdata=None; st.session_state.qans={}
                    st.session_state.qsub=False; st.rerun()

    # ── FLASHCARDS ────────────────────────────────────────────
    elif tool == "flash":
        nf = st.slider("Cards",5,25,12,key="fn")
        if st.button("🃏 Generate", type="primary", use_container_width=True):
            if not ok(): st.stop()
            with st.spinner("Generating…"):
                r = ask(
                    f"Create {nf} study flashcards on {ctx} for Form {form} {sname}.\n"
                    f"Front: key term. Back: definition. Tip: example or hint.\n"
                    f'JSON only: {{"cards":[{{"n":1,"f":"Term","b":"Definition","t":"Tip"}}]}}',
                    tokens=2500, jm=True)
                if r: st.session_state.result = jparse(r)
        if st.session_state.result and isinstance(st.session_state.result,dict):
            cards = st.session_state.result.get("cards",[])
            cols  = st.columns(3)
            for i,c in enumerate(cards):
                with cols[i%3]:
                    with st.expander(f"🃏 {c.get('f','')}"):
                        st.markdown(f"**{c.get('b','')}**")
                        if c.get('t'): st.caption(f"💡 {c['t']}")

    # ── SUMMARY ───────────────────────────────────────────────
    elif tool == "summary":
        c1,c2 = st.columns(2)
        with c1: ln = st.selectbox("Length",["Brief","Standard","Detailed"],key="sl")
        with c2: st2= st.selectbox("Style",["Bullets","Paragraphs","Mixed"],key="ss")
        if st.button("✏️ Generate Summary", type="primary", use_container_width=True):
            if not ok(): st.stop()
            with st.spinner("Generating…"):
                r = ask(
                    f"Summarise {ctx} from {sname} for Form {form} students.\n"
                    f"Length: {ln}. Style: {st2}.\n"
                    f"Cover key concepts, definitions, formulas, and exam points.", tokens=2500)
                if r: st.session_state.result = r
        if st.session_state.result:
            st.markdown(f'<div class="rbox">{st.session_state.result}</div>', unsafe_allow_html=True)
            st.download_button("📥 Download",st.session_state.result,
                file_name=f"summary_{sname.replace(' ','_')}.txt", use_container_width=True)

    # ── TUTOR ─────────────────────────────────────────────────
    elif tool == "tutor":
        QQ=["Explain main concepts","List all formulas","Worked examples",
            "Key definitions","Practice questions","Exam tips"]
        qcc=st.columns(3)
        for i,q in enumerate(QQ):
            with qcc[i%3]:
                if st.button(q, key=f"tq{i}", use_container_width=True):
                    if api_key:
                        st.session_state.chat.append({"r":"u","m":q}); st.rerun()

        for msg in st.session_state.chat:
            if msg["r"]=="u":
                st.markdown(f'<div class="mu"><div class="mlbl">You</div>{msg["m"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="ma"><div class="mlbl">🎓 Tutor</div>{msg["m"]}</div>', unsafe_allow_html=True)

        if st.session_state.chat and st.session_state.chat[-1]["r"]=="u" and api_key:
            with st.spinner("Thinking…"):
                try:
                    hist = "\n".join([
                        f"{'Student' if m['r']=='u' else 'Tutor'}: {m['m']}"
                        for m in st.session_state.chat[-6:]
                    ])
                    prompt = build_prompt(
                        f"You are a friendly secondary school teacher.\n"
                        f"Answer clearly at secondary school level.\n"
                        f"Conversation history:\n{hist}\n"
                        f"Answer the student's last question."
                    )
                    resp = ask_claude(api_key, prompt, tokens=1200)
                    st.session_state.chat.append({"r":"a","m":resp})
                    save_session(u["id"],sub["id"],"tutor")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        ci,cs = st.columns([5,1])
        with ci:
            inp = st.text_input("","",placeholder="Ask anything…",
                               label_visibility="collapsed",key="ti")
        with cs:
            if st.button("📨",type="primary",use_container_width=True,key="ts"):
                if inp.strip():
                    if not api_key: st.warning("Add Claude API key in Settings.")
                    else:
                        st.session_state.chat.append({"r":"u","m":inp.strip()}); st.rerun()
        if st.session_state.chat:
            if st.button("🗑️ Clear",key="tc"):
                st.session_state.chat=[]; st.rerun()

# ─────────────────────────────────────────────
# PAGE: SETTINGS
# ─────────────────────────────────────────────
def page_settings():
    u = st.session_state.user
    hdr()
    if st.button("← Back", key="sb"):
        st.session_state.page="dash"; st.rerun()
    st.markdown('<div class="shdr">⚙️ Settings</div>', unsafe_allow_html=True)
    c1,c2 = st.columns(2)
    with c1:
        st.markdown('<div class="acard"><div class="atitle">🔑 Claude API Key</div>', unsafe_allow_html=True)
        st.markdown('<div style="font-size:.73rem;color:#475569;margin-bottom:.6rem">Get your key at <a href="https://console.anthropic.com/settings/keys" target="_blank" style="color:#f59e0b">console.anthropic.com</a></div>', unsafe_allow_html=True)
        nk = st.text_input("Key",value=u.get("api_key",""),type="password",
                           placeholder="sk-ant-…",label_visibility="collapsed",key="sk")
        if st.button("💾 Save",type="primary",use_container_width=True):
            db_w("UPDATE users SET api_key=? WHERE id=?", (nk.strip(), u["id"]))
            st.session_state.user["api_key"] = nk.strip()
            st.success("✅ Saved!")
        st.markdown('</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="acard"><div class="atitle">👤 Profile</div>', unsafe_allow_html=True)
        for lbl,val in [("Name",u["full_name"]),("Username",f"@{u['username']}"),("Form",f"Form {u['form']}")]:
            st.markdown(f'<div class="chip"><b>{val}</b>{lbl}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# ROUTER
# ─────────────────────────────────────────────
if st.session_state.admin:
    page_admin()
elif st.session_state.user:
    p = st.session_state.page
    if   p == "settings": page_settings()
    elif p == "subject":  page_subject()
    elif p == "dash":     page_dash()
    else:
        st.session_state.page = "dash"
        st.rerun()
else:
    page_home()
