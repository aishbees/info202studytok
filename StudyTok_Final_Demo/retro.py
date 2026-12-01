import streamlit as st

def style():
    st.html('''<style>
    :root {color-scheme:light;}
    .stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"] {background:#d4d0c8!important;color:#111!important;}
    [data-testid="stHeader"] {background:#d4d0c8!important;height:0;}
    .block-container {max-width:1080px;padding:0 24px 26px!important;margin:16px auto!important;background:#fff!important;border:2px solid;border-color:#fff #808080 #808080 #fff;box-shadow:1px 1px 0 #404040;}
    .stApp p,.stApp label,.stApp li,.stApp button,.stApp input,.stApp [data-baseweb="select"],.stApp [data-testid="stMetricLabel"] {font-family:Tahoma,"Microsoft Sans Serif",Arial,sans-serif!important;color:#111;}
    .stMarkdown p,.stMarkdown li {font-size:13px!important;line-height:1.48!important;}
    .stApp h1,.stApp h2,.stApp h3,.stApp h4 {font-family:Georgia,"Times New Roman",serif!important;color:#111!important;letter-spacing:0!important;}
    .stApp h1 {font-size:29px!important;line-height:1.15!important;padding-top:10px!important;}
    .stApp h2 {font-size:20px!important;line-height:1.3!important;border-bottom:1px solid #d4d0c8;padding-bottom:7px!important;}
    .stApp h3 {font-size:16px!important;}
    [data-testid="stCaptionContainer"] p,.stCaption p {font-size:12px!important;color:#555!important;}
    [data-testid="stMetricValue"],[data-testid="stMetricValue"] * {font-family:Georgia,"Times New Roman",serif!important;font-size:24px!important;color:#000080!important;}
    [data-testid="stMetric"] {background:#f4f3ef!important;padding:8px;border:1px solid #aaa79f;border-radius:0!important;}
    [data-testid="stVerticalBlockBorderWrapper"] {border-radius:0!important;border:1px solid #aaa79f!important;background:#fff!important;}
    .stButton button,.stDownloadButton button,.stLinkButton a {background:#d4d0c8!important;color:#000!important;border:2px solid!important;border-color:#fff #777 #777 #fff!important;border-radius:0!important;box-shadow:none!important;min-height:30px;}
    .stButton button:hover,.stDownloadButton button:hover {background:#e6e3dc!important;}
    .stButton button:active {border-color:#777 #fff #fff #777!important;}
    [data-baseweb="select"] > div,[data-baseweb="input"] {border-radius:0!important;background:#fff!important;color:#111!important;}
    [data-testid="stExpander"] details {border-radius:0!important;background:#f4f3ef!important;}
    .stAlert {border-radius:0!important;}
    .retro-title {background:#000080!important;color:#fff!important;font:bold 13px/22px Tahoma,Arial,sans-serif!important;min-height:24px;padding:2px 6px;display:flex;align-items:center;justify-content:space-between;margin:0 -24px;}
    .retro-title span {color:#fff!important;}
    .retro-title .controls {display:flex;gap:3px;}
    .retro-title .controls b {display:inline-block;color:#111;background:#d4d0c8;border:1px solid;border-color:white #444 #444 white;width:17px;height:17px;text-align:center;line-height:14px;font-size:12px;}
    .st-key-frontpage_menu {background:#d4d0c8!important;margin:-8px -24px 0!important;padding:4px 9px!important;border-bottom:1px solid #808080;}
    .st-key-frontpage_menu [data-testid="stHorizontalBlock"] {gap:2px!important;flex-wrap:wrap!important;}
    .st-key-frontpage_menu button {min-height:25px!important;padding:2px 3px!important;border:1px solid transparent!important;background:transparent!important;white-space:nowrap;}
    .st-key-frontpage_menu button p {font-size:13px!important;line-height:1.25!important;}
    .st-key-frontpage_menu button[kind="primary"] {background:#000080!important;border:1px solid #000080!important;}
    .st-key-frontpage_menu button[kind="primary"] p {color:#fff!important;}
    .st-key-frontpage_menu button:hover {border-color:white #808080 #808080 white!important;}
    .retro-status {font:12px/19px Tahoma,Arial,sans-serif;background:#f5f4f0;border:1px solid #aaa79f;padding:4px 9px;margin-top:-5px;color:#222;}
    .retro-status span {float:right;color:#444;}
    .retro-note {background:#f4f3ef;border:1px solid #aaa79f;border-left:3px solid #000080;padding:9px 12px;margin:4px 0 8px;font:13px/1.48 Tahoma,Arial,sans-serif;color:#111;}
    .stApp [data-testid="stVerticalBlock"] {gap:0.65rem;}
    .stApp h1,.stApp h2,.stApp h3 {margin:0!important;padding-top:5px!important;padding-bottom:4px!important;}
    .stApp [data-testid="stMetricLabel"] p,.stApp label p,.stApp button p {font-size:12px!important;line-height:1.35!important;}
    .stApp table {font-size:12px!important;line-height:1.4!important;}
    .stApp table th,.stApp table td {padding:6px 8px!important;}
    .stApp [data-testid="stMarkdownContainer"] p {margin-bottom:0.5em!important;}
    @media(max-width:700px){.block-container{margin:8px auto!important;padding:0 14px 24px!important;}.retro-title,.st-key-frontpage_menu{margin-left:-14px!important;margin-right:-14px!important;}.stApp h1{font-size:25px!important;}.st-key-frontpage_menu [data-testid="stColumn"]{min-width:80px!important;}}
    </style>''')

def titlebar():
    st.html('<div class="retro-title"><span>StudyTok Explorer — INFO 202</span><span class="controls" aria-hidden="true"><b>_</b><b>□</b><b>×</b></span></div>')

def note(text):
    st.html('<div class="retro-note">'+text+'</div>')
