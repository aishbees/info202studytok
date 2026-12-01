import streamlit as st

def style():
    st.markdown('''<style>
    :root {color-scheme:light;}
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {background:#c0c0c0;color:#000;}
    [data-testid="stHeader"] {background:#c0c0c0; height:0;}
    .block-container {max-width:1100px;padding:1.1rem 2rem 3rem;}
    .stApp p,.stApp label,.stApp h1,.stApp h2,.stApp h3,.stApp h4,.stApp li,.stApp button,.stApp input,.stApp [data-baseweb="select"],.stApp [data-testid="stMetricValue"],.stApp [data-testid="stMetricLabel"] {font-family:"MS Sans Serif","Microsoft Sans Serif",Tahoma,Arial,sans-serif!important;color:#000;}
    .stMarkdown p,.stMarkdown li {font-size:17px;line-height:1.55;}
    .stApp h1 {font-family:Georgia,"Times New Roman",serif!important;font-size:3rem!important;letter-spacing:0!important;line-height:1.12!important;}
    .stApp h2 {font-family:Georgia,"Times New Roman",serif!important;font-size:28px!important;line-height:1.25!important;border-bottom:1px solid #808080;padding-bottom:5px;}
    .stApp h3 {font-family:Georgia,"Times New Roman",serif!important;font-size:22px!important;}
    .stCaption p {font-size:14px!important;color:#333!important;}
    .stApp [data-testid="stMetricValue"],.stApp [data-testid="stMetricValue"] * {font-family:Georgia,"Times New Roman",serif!important;font-size:32px!important;}
    [data-testid="stMetric"] {background:#ffffcc;padding:12px;border:1px solid #808080;border-top-color:white;border-left-color:white;}
    [data-testid="stVerticalBlockBorderWrapper"] {border-radius:0!important;border:2px solid!important;border-color:#fff #808080 #808080 #fff!important;background:#ffffcc;}
    [data-testid="stSidebar"] {background:#c0c0c0;border-right:2px solid #808080;}
    .stButton button,.stDownloadButton button,.stLinkButton a {background:#c0c0c0!important;color:#000!important;border:2px solid!important;border-color:#fff #404040 #404040 #fff!important;border-radius:0!important;box-shadow:none!important;min-height:30px;}
    .stButton button:hover,.stButton button:focus {background:#d4d0c8!important;color:#000!important;}
    .stButton button:active {border-color:#404040 #fff #fff #404040!important;}
    [data-baseweb="select"] > div,[data-baseweb="input"] {border-radius:0!important;background:white!important;color:black!important;}
    [data-testid="stExpander"] details {border-radius:0!important;background:#e0e0e0;}
    .stAlert {border-radius:0!important;}
    .retro-title {background:#000080;color:white;font:bold 15px Tahoma,Arial,sans-serif;padding:7px 10px;border:1px solid #fff;display:flex;justify-content:space-between;}
    .retro-status {font:13px Tahoma,Arial,sans-serif;border:2px solid;border-color:#808080 white white #808080;padding:5px 9px;background:#c0c0c0;}
    .retro-note {background:#ffffcc;border:2px solid;border-color:#808080 white white #808080;padding:20px 24px;margin:6px 0 16px;font:17px/1.55 Tahoma,Arial,sans-serif;}
    div[data-testid="stRadio"] > div[role="radiogroup"] {gap:3px;flex-wrap:wrap;background:#c0c0c0;border-bottom:1px solid #808080;padding:3px;}
    div[data-testid="stRadio"] > div[role="radiogroup"] > label {padding:5px 10px;margin:0!important;border:1px solid transparent;}
    div[data-testid="stRadio"] > div[role="radiogroup"] > label:has(input:checked) {background:#000080;color:white!important;}
    div[data-testid="stRadio"] > div[role="radiogroup"] > label:has(input:checked) p {color:white!important;}
    div[data-testid="stRadio"] > div[role="radiogroup"] > label > div:first-child {display:none;}
    </style>''',unsafe_allow_html=True)

def titlebar():
    st.markdown('<div class="retro-title"><span>▣ StudyTok Explorer - INFO 202</span><span>_ &nbsp; □ &nbsp; ×</span></div>',unsafe_allow_html=True)

def note(text):
    st.markdown('<div class="retro-note">'+text+'</div>',unsafe_allow_html=True)
