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
    .stApp h1,.stApp h2,.stApp h3 {margin:16px 0 10px!important;padding-top:5px!important;padding-bottom:10px!important;}
    .stApp h1 {margin-top:5px!important;}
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
    [data-testid="stSidebar"] {background:#d4d0c8!important;border-right:2px solid #808080!important; min-width:185px!important;max-width:205px!important;}
    [data-testid="stSidebar"] [data-testid="stSidebarContent"] {background:#d4d0c8!important;}
    [data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {padding:12px 8px!important;}
    [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {gap:3px!important;}
    .fp-tree-title {font:12px Tahoma,Arial,sans-serif;background:#e7e4dc;border:1px solid #888;padding:5px 7px;color:#111;}
    .fp-tree-root {font:bold 12px Tahoma,Arial,sans-serif;padding:7px 4px 5px;color:#000080;}
    .st-key-folder_tree button {width:100%;justify-content:flex-start!important;min-height:30px!important;padding:3px 5px!important;background:#f7f6ef!important;border:1px solid #d4d0c8!important;gap:6px!important;}
    .st-key-folder_tree button p {font-size:12px!important;white-space:normal!important;text-align:left!important;}
    .st-key-folder_tree button[kind="primary"] {background:#000080!important;}
    .st-key-folder_tree button[kind="primary"] p {color:white!important;}
    .st-key-folder_tree button::before {content:"";display:inline-block;flex:0 0 24px;height:24px;background-position:center;background-repeat:no-repeat;image-rendering:pixelated;}
    .st-key-frontpage_menu button {min-height:29px!important;}
    .block-container {margin-top:16px!important;padding-top:72px!important;}
    .retro-title {position:relative;z-index:1;}
    .retro-status {background:#f5f2d9!important;}
    [data-testid="stVerticalBlockBorderWrapper"] {background:#fffdf5!important;}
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


ICON_DATA = ['data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAIAAABvFaqvAAABPUlEQVR4nK3Vr27DMBAG8O+mobKxSaOJFrTwEN8D7D0qdWzSwEaSkQZMKhvYe/QBzsQ8rFJxpbI+wg2kilrHaf4ox2InP9n+HJv2uwpz1F36+jcPNIsyDoqTNE7Srt77gQQAVSWiiVCcpKqqqk1L9PxCRO2IwlOLk/RwPB2OJxHxusqyvHQHjcgY47UEiX7IWguAhetHYWnTTfWkxmwAIFfkymxqegp0nso3ibUoyDnX9WZPagRCDpBy0Rn8IEisOOe+ABQqYm+sUf+GzLJsvS4BGPM5fUSNBYAI3ekPg+rsVG9ZPvSz+fUIkXPk1loRAOFluoI8BYCIvbTqCv5r/VNrFGYGsN9VwUP1akN+vL8FLWZ+enzoIgJQ22JmZh5yrtMiWlXbpddan2Sj7oXwGk24WmgRrcZ+065qu/wHugl+ehl4q9QAAAAASUVORK5CYII=', 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABIAAAATCAIAAAAS8MqlAAAA60lEQVR4nJWSu3HEMAxEHz1OXIbLQKp23IQCXFsOobLWAfg98cb2BhwMhdVbkiiS+L/egFIoj8ertWvxScJdUkS4O+4gd48ISSBJEvlVTeS3iAClp68RQWvNv3RnpSVHk5LZac8Bs4PRUbs7swfOqJOtdfQYq5OPz690rrYpT9Zzcsg4bGh5+qdbqfeEcLzd9kIbD7CeB3fa3kI7z/POWdZXtK72LEQETvWM1x+0993EyYwgvr0O1HEcZgaCK3e2tgIyMzPLetqPMcp3Wmva1jvadV2tjB5prQHKPHCllB38FkZabH/X9my/6we7Y2B5msBVxwAAAABJRU5ErkJggg==', 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABcAAAAYCAIAAACeHvEiAAABa0lEQVR4nLWUIW7EMBBF/1ZeXqlniBQWMMTnWRAyoKxST1CprCAkoOcx+cAsUlSp99iCgkm8TuLd7rbqgMh29J//d5zZjUPEn8sBcM5dL6jqBsBq77ub9qzq5ng8bNevpVR1Y4i+75OjVFdlSRb6vld1Nv78+IlS1U0ItpsA7Lqv/f49hEPbtiIAQOLh/jzFrIZwAAgI2as6wIVjIwRJEQEgct6LWSBBUjUCMYQ2BAIAQYHYcGaVKV1nKajq5kS0UICYGoSIkLyQiN47ICGwBAHk/Fh4WXxpVdd107lyypGDrAT5my1lUhAkREBCZtwskyXxDMVObULIaSVLhy1oTeEp+claDkBptr11AlBELFfylZvyPgIYhxLl5fUtuc1lKZoNvI/bZuIy/bpWXlTNQqEfXfgbp2vivTNxHmFVdwCenx43+gmh6sahEKFAKYGgGg1xWW+1G4eYOmbqPbc248W5/LqT39Z3/5fyDZ0Eto8WAXXOAAAAAElFTkSuQmCC', 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABcAAAAYCAIAAACeHvEiAAAB9UlEQVR4nM1VvWobQRD+zpEKdYG8QA4sEKhQMVeoMKQIBNyrSOVyDkLAnSBPIFARsAqL3cKB1H4Do07FFTvgM0hcOIXzW6S4g02xyln346DgJsNx7O43883P7ux6aRLjxXLycor/kKVztHz8GjUX/y2WyepKRPzVhT8f1qDOkRSz1ZqJQgBCkDraztIfjNygPAciIppBAbRp6rdk1B+M8j9S0t1OL0UIYJD0/G81Ey9NYlchZ5Dn+SHc7XbzPH/8uXVT//Qi230/9JcmcVEUlVhaKeB55UpJ0R+MnFf3r7CIiMi+dJ6HvCgAwNrnUm6vCxERURiGe9uGfU0Wi4XjaolFKQUgDEMRcYxN0SLL5fL+/tV+niZxtttku02n07HWGmOY2VrLzBZofk5TKQMyxhhrbZrElT2KoujJm9ZuoJQq96isSxRFIiQiStHux0PLeSntmVkpVda7mjtEAJADW1iYGYDWioJARIioqUMEIrm56b55vYXrgNn8qhYLMxsjAkNBsLy+Pv/wrsYyHo9x0B8tfcTMpdLjbnN+AE3m69vpWfOSPQHwZXpZ85Mm8aHq29MhgMlqDWh/PpxUY0ezj567zGerNRHCECD07h62d59KqCiKp4z+/hhowIKFA63Vr4yByt4fe9dl78+8AFoASM//XEN/A8kxDfWFJjPBAAAAAElFTkSuQmCC', 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAIAAABvFaqvAAABbUlEQVR4nK2UsWrDMBCGf4VmKATyEjHxFA93Q1+ni0PoVij0HUpLl9bUj1R0QzaD36FQ6NZBHS6RZVlOTIkGc5atT99/wjZts8clxuwilEuCrsYeZHmhxcTsaVCWF845rY0xU3C9aFlerNab1XoTUrRerTeh5lQjL+KJpymxUUhxzoUUr6a4IfTMqXkvD3XOJWPGIBGBdHVSyhNDVsJISSJCIBFBql8AqqoKZxLNJiK9iojWQ2trbfQoAVILpUQsAZi3AAHkbG/VqWZ7Fo69q+u6LAlU+z7GRk8vb2MsLZQogNS4/rp5fv8EetFmJyg49svbfRAR4fXxdrfb+T06o4f7uzFc+PYhY11uAaJD6uVi3ovmBzOP2QFgJmuFQIbJ2p5R12z1apt92+zLskyCrBVmMgylhAdqkv+HLC90/vvnVzWt7U6bAMMcLUx//eFLUVi9HW5/5qNdLuZ+DTPrbTLE1H82D7JEI92jf4w/cu3J8xTuzasAAAAASUVORK5CYII=', 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABcAAAAYCAIAAACeHvEiAAABoUlEQVR4nK1VK27DQBB9qRweqSeIFEtWChYMWdDTGIQsCIuUE1QqK1iQgtykfMgAEytSIuUEPYEHFIztNI7dup9BXu++N2/ezNqT46HAn+Pu7xT/xpIASJJkzNE0cwBuHVDVUVrSzKWZ46hfafk2P0cFyIfBPvRrseTvbw8cHQCiHWjFHH+shaMSaBoK5igACDQseZDFh4R5xSz1WiBDR7/SwjkguCgQ7/dDIzrcIyHL7n24nz3ez9aq1XyxtE1zzbzv0fL0/FI/kRiFagWU88XyfCpx3TWg6LJc8DAJ++OhOB7W8wUAnE9lmjmOropOAB8KrlYI4cLSwQPI8xyA6Tc8AI4OkGlIADBH+uR2v7uvr7vzqdxuyjRzaQaj8KFg3jGDIIKrlvW4u92sWwts6mAlcDSsgDqzMzkeis5tbMBiU2cvmXOA2t57H9quq2q3ojZ/PbhV9NPQbApA3gfc3OyLlhbfiK/DYDHmIfRPnapesdwq74jvjbqittPMebM1lsKi4wtBABLv91b8yG/7HYDtZt0sxSjG4y26vvzix6KqH8qY26JPZu7wAAAAAElFTkSuQmCC', 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABQAAAAYCAIAAAB1KUohAAABZUlEQVR4nMWUsWrDMBCGf5fzexRag2kHD5fBz+NBHjp0C/gJAt06NGANHrL1TULwDR4CBgfyIDGogxwnRFZS0qGHEYd1n/67E7qgaxvcaw93k/8KEwAimtyL4mTsSBQnAM4b1Pe9V9lGPz69RHESxclXlrkxN9IWEeu8VdVvYSu7Xq83m03maC6eXweva5v9bjt+RERESikiWi6XRGSMMcbY/2BwDQMoW78LK6WMY0SkGKZGXQKM/W7btc1k2kOdeZ7b1TplCRFojf331gZMX5KIaK3LsgQwrEpbsjiS3oYdExAIwjAEJM+hRZ2TXpiZATBYhhIYrCrntqZhe70iwsyHw0FEXBK+mi9O8dkJXnx8jghsn4JA6voK/OCQAJhnMwQBAPC1vCbTllEwDdMsS6zvzpxBuZi/X2ykaar1DEAxXxXz1eS0Crq2OX/PUZxkWQ+gquj6ePO+55vkSflmkM/+NMN+AEW8vpmIQf/EAAAAAElFTkSuQmCC', 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABIAAAATCAIAAAAS8MqlAAAA7ElEQVR4nJ2TuXHFMAxEHz1OXIbLQKp23ISC/W05hMqCA/DUMfPHCDgghdUuFwQxhaRpxzV3dyAiPlnjOI6WOtzmACUixqYU3oiIWGDvx8c/MBVWCuX1elp7nIUipUuSkCAkuXtEUC0kvy7OQjobiemru9NK8y8dWdmSZ+5hcna2s8CsYFTU6s7ZBafUCdYquowVydf3TyJX2KQn81k5pBxu2PL2J1eqTwRCze2FbTRgvQ8S7Wxh2/f9yrOsT2yXwcHdERUzus/j4GRjzHD8V/VBbdtmZhB9fG5hBcLMzCzz6dzHU76ytaLbHOAP+5+MLvjX3ysAAAAASUVORK5CYII=', 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABIAAAASCAIAAADZrBkAAAAA50lEQVR4nJWSu20EMQxEnwwnLsNlMN123MQGvLYccsuaC6jvrQ6wGQgExdEbSSyS+H98AKVQHo93a49FJwl3SRHh7riD3D0iJIEkSeSuWpB7EQFKTV8jgtaap3RlpSVHUySz014NZgejo3Z3ZjecVidZ6+g2ViVf3z+pXGWTn8xn55B22NDy9i+vUt8J4Xh77YU2PmC9D+602kI7z/POWdZ3tB7tW4gInKoZvz9on7uJkxlB/HodqOM4zAwEV1a2sgIyMzPLfKrHGOU7rTVt8x3tuq6WRre05gBlHrhSyg5+MyMtsr/HEwA4YHeOO7xYAAAAAElFTkSuQmCC']

def display_source(value):
    return {'existing unverified':'Manually Classified','model':'Model-Predicted'}.get(value,value)

def folder_panel(modes, current):
    labels=['Overview','Project notes','Browse posts','Search index','Collection','Classification','Evaluation','Compare methods','Help']
    rules=''.join(f'.st-key-tree_{i} button::before {{background-image:url("{url}");}}' for i,url in enumerate(ICON_DATA))
    st.html('<style>'+rules+'</style>')
    with st.sidebar:
        st.html('<div class="fp-tree-title">Folder List</div><div class="fp-tree-root"><img width="18" style="vertical-align:middle;image-rendering:pixelated" src="'+ICON_DATA[2]+'"> &nbsp; StudyTok Explorer</div>')
        with st.container(key='folder_tree'):
            for i,(target,label) in enumerate(zip(modes,labels)):
                st.button(label,key=f'tree_{i}',type='primary' if target==current else 'secondary',use_container_width=True,on_click=lambda t=target:st.session_state.update(mode=t))
        st.html('<div class="fp-tree-title">307 records · INFO 202</div>')
