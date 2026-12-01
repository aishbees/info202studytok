import streamlit as st

def style():
    st.html('''<style>
    :root {color-scheme:light;}
    .stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"] {background:#d4d0c8!important;color:#111!important;}
    [data-testid="stHeader"] {background:#d4d0c8!important;}
    .block-container {max-width:1080px;padding:10px 24px 26px!important;margin:76px auto 24px!important;background:#fff!important;border:2px solid;border-color:#fff #808080 #808080 #fff;box-shadow:1px 1px 0 #404040;}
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
    .st-key-frontpage_menu {background:#d4d0c8!important;margin:0 -24px 0!important;padding:4px 9px!important;border-bottom:1px solid #808080;}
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
    @media(max-width:700px){.block-container{margin:76px auto 12px!important;padding:8px 14px 24px!important;}.retro-title,.st-key-frontpage_menu{margin-left:-14px!important;margin-right:-14px!important;}.stApp h1{font-size:25px!important;}.st-key-frontpage_menu [data-testid="stColumn"]{min-width:80px!important;}}
    
    .stApp h1,.stApp h2,.stApp h3 {scroll-margin-top:85px;}
    .retro-title {margin:0!important;min-height:26px!important;overflow:visible!important;}
    .st-key-frontpage_menu {margin:0!important;padding:5px 3px!important;}
    .st-key-frontpage_menu button {white-space:normal!important;min-height:42px!important;}
    .retro-status {margin-top:0!important;background:#e8e5dc;}
    [data-testid="stMetric"] {background:#fffbdc!important;}
    .retro-note {background:#e9eef8!important;}
    [data-baseweb="tag"] {background:#dce5f4!important;color:#000080!important;border:1px solid #9aaac2!important;border-radius:0!important;}
    [data-baseweb="tag"] span {color:#000080!important;}
    .retro-chart {border:1px solid #a39e91;background:#faf9f4;padding:8px 10px;margin:0 0 8px;font:12px/1.3 Tahoma,Arial,sans-serif;}
    .retro-chart-row {display:grid;grid-template-columns:minmax(110px, 40%) minmax(40px,1fr) 42px;gap:7px;align-items:center;margin:4px 0;}
    .retro-chart-label {overflow-wrap:anywhere;}
    .retro-track {height:12px;background:#e3e0d7;border:1px inset #ddd;}
    .retro-bar {height:100%;background:#315d9b;}
    .retro-chart-row.residual .retro-bar {background:#a69f89;}
    .retro-chart-value {text-align:right;font-variant-numeric:tabular-nums;}
    .retro-chart-title {font-weight:bold;color:#000080;margin-bottom:6px;}
    .retro-icon {display:inline-block;vertical-align:middle;margin-right:5px;image-rendering:pixelated;}
    .retro-table {border-collapse:collapse;width:100%;table-layout:fixed;font:12px/1.4 Tahoma,Arial,sans-serif;}
    .retro-table th {background:#e4e6ef;text-align:left;color:#000080;}
    .retro-table td,.retro-table th {border:1px solid #b6b2a8;padding:5px 7px;overflow-wrap:anywhere;white-space:normal;vertical-align:top;}
    .retro-table tr:nth-child(even) td {background:#faf9f1;}
    </style>''')

def titlebar():
    st.html('<div class="retro-title"><span>StudyTok Explorer — INFO 202</span><span class="controls" aria-hidden="true"><b>_</b><b>□</b><b>×</b></span></div>')

def note(text):
    st.html('<div class="retro-note">'+text+'</div>')

from html import escape

def chart(title, counts, percent=False):
    items=list(counts.items()); maximum=100 if percent else max([float(v) for _,v in items]+[1]); rows=[]
    for k,v in items:
        val=float(v); residual=any(x in str(k).lower() for x in ('unclear','mixed','other','unreviewed'))
        label=f'{val:.0f}%' if percent else f'{val:g}'
        rows.append(f'<div class="retro-chart-row {"residual" if residual else ""}"><div class="retro-chart-label">{escape(str(k))}</div><div class="retro-track"><div class="retro-bar" style="width:{100*val/maximum:.3f}%"></div></div><div class="retro-chart-value">{label}</div></div>')
    st.html('<div class="retro-chart"><div class="retro-chart-title">'+escape(title)+'</div>'+''.join(rows)+'</div>')

def readable_table(frame):
    st.html(frame.to_html(index=False,escape=True,classes='retro-table',border=0))
