# =============================================================================
#  Worker Interface — UGI HR Intelligence Dashboard
#  Streamlit · Gaussian Glass · Swiggy Design System
#  Install : pip install streamlit plotly
#  Run     : streamlit run "worker interface.py"
# =============================================================================
import streamlit as st
import streamlit.components.v1 as components
import plotly.graph_objects as go
from datetime import datetime
import random

st.set_page_config(page_title="Worker Interface — UGI HR", page_icon="🚴",
                   layout="wide", initial_sidebar_state="expanded")

# ── PALETTE ───────────────────────────────────────────────────────────────────
OR="#FF5200"; OR_G="rgba(255,82,0,0.16)"; OR_B="rgba(255,82,0,0.38)"
GN="#00C46A"; GN_G="rgba(0,196,106,0.15)"
YW="#FFB800"; YW_G="rgba(255,184,0,0.15)"
RD="#FF4040"; RD_G="rgba(255,64,64,0.15)"
BL="#3B8BD4"; BL_G="rgba(59,139,212,0.15)"
PU="#A855F7"; PU_G="rgba(168,85,247,0.15)"
TL="#06B6D4"; TL_G="rgba(6,182,212,0.15)"
G1="rgba(255,255,255,0.07)"; RIM="rgba(255,255,255,0.14)"
TP="#FFFFFF"; TS="#CBD5E1"; TM="#94A3B8"
BLUR="blur(28px) saturate(180%)"
GLOW="inset 0 1px 0 rgba(255,255,255,0.20)"
MONTHS=["Oct","Nov","Dec","Jan","Feb","Mar"]

# ── SESSION STATE ─────────────────────────────────────────────────────────────
if "surge" not in st.session_state:
    st.session_state.surge={"heatwave":False,"rain":False,"storm":False}

# ── CSS ───────────────────────────────────────────────────────────────────────
components.html("""<script>(function(){var css=`
@import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@300;400;500;600&family=DM+Mono:wght@400;500&display=swap');
html,body,[data-testid="stApp"],.stApp,[data-testid="stAppViewContainer"]{background:linear-gradient(145deg,#080808 0%,#111111 100%)!important;font-family:'Archivo',sans-serif!important;color:#CBD5E1!important;}
[data-testid="stSidebar"],[data-testid="stSidebarContent"],section[data-testid="stSidebar"]>div{background:rgba(8,8,8,0.94)!important;backdrop-filter:blur(40px) saturate(200%)!important;-webkit-backdrop-filter:blur(40px) saturate(200%)!important;border-right:1px solid rgba(255,82,0,0.22)!important;}
[data-testid="stHeader"]{background:rgba(8,8,8,0.80)!important;backdrop-filter:blur(24px)!important;border-bottom:1px solid rgba(255,82,0,0.18)!important;}
p,span,div,label,h1,h2,h3,h4,li{font-family:'Archivo',sans-serif!important;color:#CBD5E1!important;}
[data-testid="metric-container"]{background:rgba(255,255,255,0.06)!important;backdrop-filter:blur(28px) saturate(180%)!important;-webkit-backdrop-filter:blur(28px) saturate(180%)!important;border:1px solid rgba(255,82,0,0.22)!important;border-radius:16px!important;padding:16px 20px!important;box-shadow:0 4px 28px rgba(0,0,0,0.50),inset 0 1px 0 rgba(255,255,255,0.20)!important;}
[data-testid="metric-container"] label{font-family:'DM Mono',monospace!important;font-size:10px!important;letter-spacing:0.12em!important;text-transform:uppercase!important;color:#94A3B8!important;font-weight:600!important;}
[data-testid="stMetricValue"]>div{font-family:'Archivo Black',sans-serif!important;font-size:24px!important;color:#FFFFFF!important;letter-spacing:-0.02em!important;}
[data-testid="stMetricDelta"] span{font-family:'DM Mono',monospace!important;font-size:11px!important;font-weight:600!important;}
.stTabs [data-baseweb="tab-list"]{background:rgba(255,255,255,0.05)!important;backdrop-filter:blur(24px) saturate(180%)!important;border:1px solid rgba(255,255,255,0.14)!important;border-radius:999px!important;padding:5px!important;gap:3px!important;box-shadow:inset 0 1px 0 rgba(255,255,255,0.18),0 4px 24px rgba(0,0,0,0.40)!important;width:fit-content!important;}
.stTabs [data-baseweb="tab"]{background:transparent!important;color:#64748B!important;border-radius:999px!important;font-family:'Archivo',sans-serif!important;font-size:12px!important;padding:7px 22px!important;border:1px solid transparent!important;white-space:nowrap!important;}
.stTabs [data-baseweb="tab"]:hover{color:#CBD5E1!important;background:rgba(255,255,255,0.08)!important;}
.stTabs [aria-selected="true"]{background:rgba(255,82,0,0.18)!important;color:#FF5200!important;font-weight:700!important;font-family:'Archivo Black',sans-serif!important;border:1px solid rgba(255,82,0,0.45)!important;border-radius:999px!important;box-shadow:0 0 18px rgba(255,82,0,0.25),inset 0 1px 0 rgba(255,255,255,0.18)!important;}
.stTabs [data-baseweb="tab-border"]{display:none!important;}
.stTabs [data-baseweb="tab-highlight"]{display:none!important;}
.stTabs [data-baseweb="tab-panel"]{padding-top:20px!important;}
.stButton>button{background:rgba(255,82,0,0.12)!important;border:1px solid rgba(255,82,0,0.35)!important;color:#FF5200!important;border-radius:999px!important;font-family:'DM Mono',monospace!important;font-size:11px!important;font-weight:700!important;padding:6px 20px!important;width:100%!important;}
.stButton>button:hover{background:rgba(255,82,0,0.28)!important;color:#FFFFFF!important;box-shadow:0 0 16px rgba(255,82,0,0.35)!important;}
[data-testid="stRadio"] label{color:#CBD5E1!important;font-family:'DM Mono',monospace!important;font-size:11px!important;}
#MainMenu,footer,[data-testid="stDecoration"],[data-testid="stStatusWidget"]{display:none!important;}
.block-container{padding-top:0.6rem!important;padding-bottom:1rem!important;max-width:100%!important;}
::-webkit-scrollbar{width:4px;height:4px;}
::-webkit-scrollbar-track{background:rgba(0,0,0,0.4);}
::-webkit-scrollbar-thumb{background:rgba(255,82,0,0.45);border-radius:4px;}
hr{border-color:rgba(255,82,0,0.20)!important;}
`;try{var s=window.parent.document.createElement('style');s.textContent=css;window.parent.document.head.appendChild(s);}catch(e){var s=document.createElement('style');s.textContent=css;document.head.appendChild(s);}})();</script>""",height=0,scrolling=False)

# ── DATA ──────────────────────────────────────────────────────────────────────
PLATFORMS=[
    {"name":"Swiggy",  "color":"#FF5200","workers":8420,"active":3210},
    {"name":"Zomato",  "color":"#FF4040","workers":7650,"active":2980},
    {"name":"Blinkit", "color":"#C8E600","workers":4320,"active":1870},
    {"name":"Zepto",   "color":"#3B8BD4","workers":3180,"active":1240},
    {"name":"Dunzo",   "color":"#A855F7","workers":2640,"active":980},
]
CITIES=[
    {"name":"Bengaluru","ret":58.1,"status":"Critical","color":RD},
    {"name":"Mumbai",   "ret":72.4,"status":"Healthy", "color":GN},
    {"name":"Delhi NCR","ret":65.8,"status":"Watch",   "color":YW},
    {"name":"Hyderabad","ret":63.3,"status":"Watch",   "color":YW},
    {"name":"Chennai",  "ret":70.1,"status":"Healthy", "color":GN},
    {"name":"Pune",     "ret":66.7,"status":"Stable",  "color":OR},
]
COHORTS=[
    {"name":"Jan 2026","vals":[78,61,52,47,44,41]},
    {"name":"Dec 2025","vals":[74,58,49,44,41,38]},
    {"name":"Nov 2025","vals":[71,55,47,42,39,37]},
    {"name":"Oct 2025","vals":[69,53,45,40,37,35]},
    {"name":"Sep 2025","vals":[73,57,48,43,40,38]},
]
ALERTS=[
    ("crit","Bengaluru: 42% new partner drop-off within 15 days","Today 9:14 AM"),
    ("crit","Hyderabad ratings below 4.1 — escalation triggered","Today 8:02 AM"),
    ("crit","342 workers nearing 90-day SS benefit eligibility","Mar 21"),
    ("crit","23 women on night shift without group delivery assignment","Mar 21"),
    ("warn","3,200 partners inactive >7 days across Tier-2 cities","Yesterday"),
    ("warn","Attrition spiking in 25-30 age cohort","Mar 20"),
    ("info","Q1 incentive update pending — affects 84,000 partners","Mar 18"),
    ("ok",  "Mumbai retention hit 72.4% — highest in 6 quarters","Mar 17"),
]
FUNNEL=[
    {"nm":"Applications",        "n":24800,"color":BL},
    {"nm":"Background Verified", "n":19840,"color":PU},
    {"nm":"Training Completed",  "n":17060,"color":YW},
    {"nm":"Kit Collected",       "n":15640,"color":OR},
    {"nm":"First Delivery",      "n":14000,"color":GN},
]
MONTHS=["Oct","Nov","Dec","Jan","Feb","Mar"]

# ── CHART DEFAULTS ─────────────────────────────────────────────────────────────
CB=dict(paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Archivo",color="#CBD5E1",size=11),
        margin=dict(l=8,r=8,t=8,b=8),showlegend=False)
GRID="rgba(255,255,255,0.08)"
TCFG={"displayModeBar":False}
AXX=dict(showgrid=False,tickfont=dict(family="DM Mono",size=10,color="#94A3B8"),color="#94A3B8")
AXY=dict(showgrid=True,gridcolor=GRID,tickfont=dict(family="DM Mono",size=10,color="#94A3B8"),color="#94A3B8")
LEG=dict(orientation="h",y=-0.28,x=0,bgcolor="rgba(0,0,0,0)",font=dict(family="DM Mono",size=10,color="#CBD5E1"))

# ── HTML HELPERS ───────────────────────────────────────────────────────────────
def G(inner,extra=""):
    return ('<div style="background:rgba(255,255,255,0.07);backdrop-filter:'+BLUR+';'
            '-webkit-backdrop-filter:'+BLUR+';border:1px solid rgba(255,255,255,0.14);'
            'border-radius:16px;padding:18px 20px;margin-bottom:14px;'
            'box-shadow:0 8px 36px rgba(0,0,0,0.55),'+GLOW+';'+extra+'">'+inner+'</div>')

def CHDR(title,bt=None,bc=BL,bg=BL_G):
    b=('<span style="background:'+bg+';color:'+bc+';font-size:9px;font-family:DM Mono,monospace;'
       'padding:2px 9px;border-radius:999px;border:1px solid '+bc+'55;letter-spacing:.07em;">'+bt+'</span>') if bt else ""
    return ('<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:14px;">'
            '<span style="font-size:10px;font-weight:700;color:#94A3B8;text-transform:uppercase;'
            'letter-spacing:1px;font-family:DM Mono,monospace;">'+title+'</span>'+b+'</div>')

def PROG(lbl,val_s,pct,col):
    return ('<div style="margin-bottom:11px;">'
            '<div style="display:flex;justify-content:space-between;margin-bottom:4px;">'
            '<span style="color:#E2E8F0;font-size:11px;">'+lbl+'</span>'
            '<span style="color:'+col+';font-size:11px;font-family:DM Mono,monospace;font-weight:700;">'+val_s+'</span>'
            '</div><div style="height:5px;background:rgba(255,255,255,0.08);border-radius:999px;overflow:hidden;">'
            '<div style="height:100%;width:'+str(pct)+'%;background:'+col+';border-radius:999px;'
            'box-shadow:0 0 8px '+col+'77;"></div></div></div>')

def ALERT(kind,msg,t):
    cm={"crit":RD,"warn":YW,"info":BL,"ok":GN}
    bm={"crit":RD_G,"warn":YW_G,"info":BL_G,"ok":GN_G}
    col=cm.get(kind,BL); bg=bm.get(kind,BL_G)
    return ('<div style="display:flex;gap:9px;padding:9px 11px;border-radius:10px;margin-bottom:7px;'
            'background:'+bg+';border-left:3px solid '+col+';">'
            '<div style="width:6px;height:6px;border-radius:50%;background:'+col+';'
            'flex-shrink:0;margin-top:4px;box-shadow:0 0 6px '+col+';"></div>'
            '<div><div style="color:#FFFFFF;font-size:11px;line-height:1.5;font-weight:500;">'+msg+'</div>'
            '<div style="color:#64748B;font-size:10px;font-family:DM Mono,monospace;margin-top:2px;">'+t+'</div>'
            '</div></div>')

def KPI(lbl,val,sub,col,ico=""):
    return ('<div style="background:rgba(255,255,255,0.06);backdrop-filter:'+BLUR+';'
            'border:1px solid rgba(255,82,0,0.20);border-radius:16px;padding:18px 20px;'
            'position:relative;overflow:hidden;'
            'box-shadow:0 4px 24px rgba(0,0,0,0.50),'+GLOW+';">'
            '<div style="position:absolute;top:0;left:0;right:0;height:2px;background:'+col+';'
            'border-radius:16px 16px 0 0;box-shadow:0 0 12px '+col+'88;"></div>'
            '<div style="font-size:9px;color:#94A3B8;text-transform:uppercase;letter-spacing:1.2px;'
            'margin-bottom:8px;font-family:DM Mono,monospace;font-weight:600;">'+lbl+'</div>'
            '<div style="font-size:26px;font-family:Archivo Black,sans-serif;color:'+col+';'
            'letter-spacing:-0.02em;margin-bottom:5px;text-shadow:0 0 20px '+col+'55;">'+val+'</div>'
            '<div style="font-size:11px;color:#CBD5E1;font-family:DM Mono,monospace;">'+sub+'</div>'
            '<div style="position:absolute;top:14px;right:14px;font-size:20px;opacity:.18;">'+ico+'</div>'
            '</div>')

def OPROW(ico,nm,sub,val,vc):
    return ('<div style="display:flex;align-items:center;justify-content:space-between;'
            'padding:11px 13px;background:rgba(255,255,255,0.04);border-radius:12px;'
            'margin-bottom:8px;border:1px solid rgba(255,255,255,0.10);">'
            '<div style="display:flex;align-items:center;gap:10px;">'
            '<div style="width:34px;height:34px;border-radius:10px;background:rgba(255,255,255,0.06);'
            'display:flex;align-items:center;justify-content:center;font-size:16px;">'+ico+'</div>'
            '<div><div style="font-size:12px;font-weight:600;color:#FFFFFF;font-family:Archivo Black,sans-serif;">'+nm+'</div>'
            '<div style="font-size:10px;color:#94A3B8;font-family:DM Mono,monospace;margin-top:1px;">'+sub+'</div>'
            '</div></div>'
            '<div style="font-size:16px;font-weight:700;font-family:Archivo Black,sans-serif;color:'+vc+';'
            'text-align:right;text-shadow:0 0 12px '+vc+'66;">'+val+'</div></div>')

def FINROW(nm,val,vc,pct,note):
    return ('<div style="padding:12px;border-radius:12px;background:rgba(255,255,255,0.04);'
            'border:1px solid rgba(255,255,255,0.10);margin-bottom:8px;">'
            '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;">'
            '<span style="font-size:10px;color:#94A3B8;text-transform:uppercase;letter-spacing:.8px;'
            'font-family:DM Mono,monospace;font-weight:600;">'+nm+'</span>'
            '<span style="font-size:17px;font-weight:700;font-family:Archivo Black,sans-serif;color:'+vc+';'
            'text-shadow:0 0 12px '+vc+'66;">'+val+'</span>'
            '</div><div style="height:3px;background:rgba(255,255,255,0.08);border-radius:999px;overflow:hidden;margin-bottom:5px;">'
            '<div style="height:100%;width:'+str(pct)+'%;background:'+vc+';border-radius:999px;'
            'box-shadow:0 0 6px '+vc+'88;"></div></div>'
            '<div style="font-size:10px;color:#64748B;font-family:DM Mono,monospace;">'+note+'</div></div>')

def heat_color(v):
    if v>=70: return ("rgba(0,196,106,0.18)",GN)
    if v>=55: return ("rgba(255,184,0,0.18)",YW)
    if v>=40: return ("rgba(255,82,0,0.18)",OR)
    return ("rgba(255,64,64,0.20)",RD)

def hex_rgba(c,a=0.12):
    h=c.lstrip("#"); r,g,b=int(h[0:2],16),int(h[2:4],16),int(h[4:6],16)
    return f"rgba({r},{g},{b},{a})"

# ── CHART BUILDERS ─────────────────────────────────────────────────────────────
def line_fig(x,y,col,h=180,fill=True):
    fig=go.Figure(go.Scatter(x=x,y=y,mode="lines+markers",
        line=dict(color=col,width=2.5),marker=dict(size=5,color=col),
        fill="tozeroy" if fill else "none",fillcolor=hex_rgba(col,0.12),
        hovertemplate="<b>%{x}</b><br>%{y}<extra></extra>"))
    fig.update_layout(**CB,height=h,xaxis=AXX,yaxis=AXY)
    return fig

def bar_fig(x,y,cols,h=200,horiz=False,text=None):
    if horiz:
        fig=go.Figure(go.Bar(y=x,x=y,orientation="h",marker_color=cols,marker_opacity=0.88,
            text=text or y,textposition="outside",
            textfont=dict(family="DM Mono",size=10,color="#CBD5E1")))
        fig.update_layout(**CB,height=h,bargap=0.3,xaxis=AXY,yaxis=AXX)
    else:
        fig=go.Figure(go.Bar(x=x,y=y,marker_color=cols,marker_opacity=0.88,
            marker=dict(cornerradius=6),text=text or y,textposition="outside",
            textfont=dict(family="DM Mono",size=10,color="#CBD5E1")))
        fig.update_layout(**CB,height=h,bargap=0.3,xaxis=AXX,yaxis=AXY)
    return fig

def stacked_fig(x,datasets,h=240):
    fig=go.Figure()
    for d in datasets:
        fig.add_trace(go.Bar(name=d["name"],x=x,y=d["y"],
                             marker_color=d["color"],opacity=0.88,
                             marker=dict(cornerradius=4)))
    cb2={k:v for k,v in CB.items() if k!="showlegend"}
    fig.update_layout(**cb2,height=h,barmode="stack",showlegend=True,legend=LEG,xaxis=AXX,yaxis=AXY)
    return fig

def donut_fig(labels,values,colors,h=220):
    fig=go.Figure(go.Pie(labels=labels,values=values,
        marker=dict(colors=colors,line=dict(width=0)),hole=0.6,
        hovertemplate="<b>%{label}</b><br>%{value}%<extra></extra>"))
    cb2={k:v for k,v in CB.items() if k!="showlegend"}
    fig.update_layout(**cb2,height=h,showlegend=True,
        legend=dict(orientation="v",x=1.02,y=0.5,bgcolor="rgba(0,0,0,0)",
                    font=dict(family="DM Mono",size=10,color="#CBD5E1")))
    return fig

def grouped_fig(x,datasets,h=250):
    fig=go.Figure()
    for d in datasets:
        col=d["color"]
        if isinstance(col,list):
            for i,(xi,yi) in enumerate(zip(x,d["y"])):
                fig.add_trace(go.Bar(name=xi if i==0 else "",x=[xi],y=[yi],
                    marker_color=col[i],opacity=0.88,marker=dict(cornerradius=4),
                    showlegend=(i==0 and d.get("show_legend",False))))
        else:
            fig.add_trace(go.Bar(name=d["name"],x=x,y=d["y"],
                marker_color=col,opacity=0.88,marker=dict(cornerradius=4)))
    cb2={k:v for k,v in CB.items() if k!="showlegend"}
    fig.update_layout(**cb2,height=h,barmode="group",showlegend=True,legend=LEG,
        xaxis=dict(**AXX,tickangle=-15),yaxis=AXY,bargap=0.25,bargroupgap=0.05)
    return fig

def cohort_table():
    th=('<table style="width:100%;border-collapse:collapse;font-size:11px;">'
        '<thead><tr>'+
        ''.join('<th style="color:#64748B;font-size:9px;font-family:DM Mono,monospace;text-align:left;'
                'padding:7px 8px;border-bottom:1px solid rgba(255,255,255,0.08);text-transform:uppercase;'
                'letter-spacing:.8px;">'+h+'</th>' for h in ["Cohort","M1","M2","M3","M4","M5","M6"])+
        '</tr></thead><tbody>')
    for c in COHORTS:
        th+='<tr style="border-bottom:1px solid rgba(255,255,255,0.05);">'
        th+=('<td style="padding:8px;color:#FFFFFF;font-weight:700;font-family:DM Mono,monospace;font-size:11px;">'+c["name"]+'</td>')
        for v in c["vals"]:
            bg,col=heat_color(v)
            th+=('<td style="padding:8px;"><span style="background:'+bg+';color:'+col+';font-size:10px;'
                 'padding:2px 8px;border-radius:999px;font-weight:700;font-family:DM Mono,monospace;'
                 'box-shadow:0 0 6px '+col+'55;">'+str(v)+'%</span></td>')
        th+='</tr>'
    th+='</tbody></table>'
    return th

# ── SIDEBAR ────────────────────────────────────────────────────────────────────
with st.sidebar:
    now_s=datetime.now().strftime("%H:%M")
    st.markdown(
        '<div style="display:flex;align-items:center;gap:10px;padding:4px 0 18px;'
        'border-bottom:1px solid rgba(255,82,0,0.18);margin-bottom:18px;">'
        '<div style="width:36px;height:36px;border-radius:10px;background:'+OR+';'
        'display:flex;align-items:center;justify-content:center;'
        'box-shadow:0 0 18px rgba(255,82,0,0.50);">'
        '<span style="color:#fff;font-size:13px;font-family:Archivo Black,sans-serif;">W</span></div>'
        '<div><div style="color:#FFFFFF;font-size:14px;font-family:Archivo Black,sans-serif;letter-spacing:-0.3px;">Worker Interface</div>'
        '<div style="color:#64748B;font-size:10px;font-family:DM Mono,monospace;margin-top:2px;">'
        '<span style="color:'+GN+';">●</span> LIVE · '+now_s+' IST</div></div></div>',
        unsafe_allow_html=True)

    # Platforms
    st.markdown('<div style="color:#64748B;font-size:9px;font-family:DM Mono,monospace;'
                'letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px;">Platforms</div>',
                unsafe_allow_html=True)
    ph=""
    for p in PLATFORMS:
        ph+=('<div style="display:flex;align-items:center;justify-content:space-between;'
             'padding:7px 9px;border-radius:9px;margin-bottom:3px;background:rgba(255,255,255,0.04);'
             'border:1px solid rgba(255,255,255,0.07);">'
             '<div style="display:flex;align-items:center;gap:8px;">'
             '<div style="width:7px;height:7px;border-radius:50%;background:'+p["color"]+';'
             'box-shadow:0 0 7px '+p["color"]+'99;"></div>'
             '<span style="color:#FFFFFF;font-size:12px;font-weight:600;">'+p["name"]+'</span></div>'
             '<span style="color:#64748B;font-size:10px;font-family:DM Mono,monospace;">'+f"{p['active']:,}"+'</span></div>')
    st.markdown(ph,unsafe_allow_html=True)

    st.markdown('<hr style="border:none;border-top:1px solid rgba(255,82,0,0.15);margin:16px 0;">',unsafe_allow_html=True)

    # Quick stats
    st.markdown('<div style="color:#64748B;font-size:9px;font-family:DM Mono,monospace;'
                'letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px;">Quick Stats</div>',
                unsafe_allow_html=True)
    for lbl,val,col in [("Total Workers","26,210",BL),("Active Now","10,280",GN),
                         ("Flagged","318",RD),("Compliant %","94.2%",TL)]:
        st.markdown('<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:9px;">'
                    '<span style="color:#94A3B8;font-size:11px;">'+lbl+'</span>'
                    '<span style="color:'+col+';font-size:12px;font-family:DM Mono,monospace;font-weight:700;'
                    'text-shadow:0 0 8px '+col+'55;">'+val+'</span></div>',unsafe_allow_html=True)

    st.markdown('<hr style="border:none;border-top:1px solid rgba(255,82,0,0.15);margin:16px 0;">',unsafe_allow_html=True)

    # HR Alerts
    st.markdown(
        '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">'
        '<span style="color:#FFFFFF;font-size:12px;font-family:Archivo Black,sans-serif;">HR Alerts</span>'
        '<span style="background:rgba(255,64,64,0.18);color:'+RD+';font-size:9px;'
        'font-family:DM Mono,monospace;padding:2px 9px;border-radius:999px;'
        'border:1px solid rgba(255,64,64,0.35);">4 CRITICAL</span></div>',
        unsafe_allow_html=True)
    ah=""
    nb_map={"crit":"rgba(255,64,64,0.70)","warn":"rgba(255,184,0,0.70)","info":"rgba(59,139,212,0.55)","ok":"rgba(0,196,106,0.55)"}
    for kind,msg,t in ALERTS[:5]:
        bc=nb_map.get(kind,"rgba(59,139,212,0.55)")
        ah+=('<div style="background:rgba(255,255,255,0.03);border-left:2px solid '+bc+';'
             'border-radius:0 9px 9px 0;padding:8px 10px;margin-bottom:5px;">'
             '<div style="color:#E2E8F0;font-size:10px;line-height:1.4;font-weight:500;">'+msg[:70]+('...' if len(msg)>70 else '')+'</div>'
             '<div style="color:#475569;font-size:9px;font-family:DM Mono,monospace;margin-top:2px;">'+t+'</div></div>')
    st.markdown(ah,unsafe_allow_html=True)

    st.markdown('<hr style="border:none;border-top:1px solid rgba(255,82,0,0.15);margin:14px 0;">',unsafe_allow_html=True)

    # System status
    st.markdown('<div style="color:#64748B;font-size:9px;font-family:DM Mono,monospace;'
                'letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px;">System Status</div>',
                unsafe_allow_html=True)
    for svc,ok in [("SSFW Sync",True),("e-Shram API",True),("Aadhaar Bridge",True),("Algo Audit",False)]:
        dot=GN if ok else RD; lcol="#00C46A" if ok else "#FF4040"; lbl="OK" if ok else "WARN"
        st.markdown('<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;">'
                    '<span style="color:#94A3B8;font-size:11px;">'+svc+'</span>'
                    '<div style="display:flex;align-items:center;gap:5px;">'
                    '<div style="width:6px;height:6px;border-radius:50%;background:'+dot+';'
                    'box-shadow:0 0 6px '+dot+'99;"></div>'
                    '<span style="color:'+lcol+';font-size:10px;font-family:DM Mono,monospace;font-weight:700;">'+lbl+'</span>'
                    '</div></div>',unsafe_allow_html=True)

# ── TOP HEADER ──────────────────────────────────────────────────────────────────
date_s=datetime.now().strftime("%d %b %Y  %H:%M")
st.markdown(
    '<div style="background:rgba(255,255,255,0.07);backdrop-filter:'+BLUR+';'
    '-webkit-backdrop-filter:'+BLUR+';border:1px solid rgba(255,82,0,0.28);'
    'border-radius:16px;padding:13px 22px;margin-bottom:18px;'
    'display:flex;justify-content:space-between;align-items:center;'
    'box-shadow:0 6px 32px rgba(0,0,0,0.55),'+GLOW+';">'
    '<div style="display:flex;align-items:center;gap:14px;">'
    '<span style="color:#FFFFFF;font-size:17px;font-family:Archivo Black,sans-serif;">'
    'Worker Interface <span style="color:'+OR+';">— UGI HR Intelligence</span></span>'
    '<span style="color:#64748B;font-size:12px;">· All India · March 2026</span>'
    '<span style="background:rgba(0,196,106,0.14);color:'+GN+';font-size:10px;'
    'font-family:DM Mono,monospace;padding:3px 11px;border-radius:999px;'
    'border:1px solid rgba(0,196,106,0.32);display:flex;align-items:center;gap:5px;">'
    '<span style="width:6px;height:6px;border-radius:50%;background:'+GN+';'
    'box-shadow:0 0 6px '+GN+';display:inline-block;"></span>LIVE</span>'
    '</div>'
    '<div style="display:flex;align-items:center;gap:10px;">'
    '<span style="background:rgba(255,82,0,0.14);border:1px solid rgba(255,82,0,0.38);color:'+OR+';'
    'font-size:10px;font-family:DM Mono,monospace;padding:3px 11px;border-radius:999px;">Q1 2026</span>'
    '<span style="background:rgba(255,64,64,0.14);border:1px solid rgba(255,64,64,0.32);color:'+RD+';'
    'font-size:10px;font-family:DM Mono,monospace;padding:3px 12px;border-radius:999px;">4 CRITICAL</span>'
    '<span style="color:#64748B;font-size:11px;font-family:DM Mono,monospace;">'+date_s+'</span>'
    '</div></div>',unsafe_allow_html=True)

# TICKER
st.markdown(
    '<div style="background:rgba(255,255,255,0.04);border:1px solid rgba(255,82,0,0.18);'
    'border-radius:12px;padding:9px 16px;display:flex;align-items:center;gap:12px;'
    'overflow:hidden;margin-bottom:6px;">'
    '<span style="font-size:9px;font-weight:700;color:'+OR+';white-space:nowrap;'
    'background:rgba(255,82,0,0.14);padding:2px 9px;border-radius:999px;'
    'border:1px solid rgba(255,82,0,0.38);font-family:DM Mono,monospace;'
    'letter-spacing:.8px;box-shadow:0 0 10px rgba(255,82,0,0.20);">LIVE</span>'
    '<marquee style="color:#64748B;font-size:11px;font-family:DM Mono,monospace;">'
    'Active riders: <b style="color:#FFFFFF;">48,320</b> ↑ &nbsp;|&nbsp; '
    'Bengaluru drop-off: <b style="color:'+RD+';">42%</b> ↓ Critical &nbsp;|&nbsp; '
    'New onboards today: <b style="color:#FFFFFF;">1,240</b> &nbsp;|&nbsp; '
    'Avg rating: <b style="color:'+YW+';">4.22★</b> Watch &nbsp;|&nbsp; '
    'Pending grievances: <b style="color:'+RD+';">3,842</b> ↑18% &nbsp;|&nbsp; '
    'Incentive payout due: <b style="color:#FFFFFF;">₹12.4Cr</b> &nbsp;|&nbsp; '
    'Mumbai retention: <b style="color:'+GN+';">72.4%</b> ↑ Healthy &nbsp;|&nbsp; '
    'SS Fund: <b style="color:'+YW+';">₹14.2L due in 3 days</b>'
    '</marquee></div>',unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# PILL TABS
# ══════════════════════════════════════════════════════════════════════════════
T=st.tabs(["  📊  Overview  ","  🔄  Retention  ","  🚀  Operations  ",
           "  💰  Financials  ","  📋  Compliance  ","  📈  Measuring Success  "])
tab1,tab2,tab3,tab4,tab5,tab6=T

# ═══════════════════ TAB 1 — OVERVIEW ═════════════════════════════════════════
with tab1:
    c=st.columns(4)
    for i,(col,lbl,val,sub,ico) in enumerate([
        (OR,"Active Delivery Partners","1,84,320","↑ 8.4% vs last month","🚴"),
        (GN,"30-Day Retention Rate",  "68.2%",   "↑ 2.1% QoQ","📈"),
        (YW,"Order Completion Rate",  "96.7%",   "↑ 0.3% above target","✅"),
        (RD,"Attrition (30-day)",     "31.8%",   "↑ 1.2% — needs action","⚠️"),
    ]):
        c[i].markdown(KPI(lbl,val,sub,col,ico),unsafe_allow_html=True)
    st.markdown("<div style='margin-top:6px;'></div>",unsafe_allow_html=True)

    # Row 1: Retention bars + Satisfaction + Alerts
    r1a,r1b,r1c=st.columns([1.5,1,1])
    with r1a:
        mode=st.radio("Retention view",["%","#"],horizontal=True,key="r1",label_visibility="collapsed")
        rd={"%" :([38,55,65,72,81,90],[RD,RD,YW,YW,GN,GN]),
            "#":([52,76,90,100,112,125],[RD,RD,YW,YW,GN,GN])}
        d,cols2=rd[mode]
        labs=["0-1m","1-3m","3-6m","6-12m","1-2yr","2yr+"]
        fig=bar_fig(labs,d,cols2,180,text=[str(v)+("%" if mode=="%" else "K") for v in d])
        st.markdown(G(CHDR("Retention by Tenure")),unsafe_allow_html=True)
        st.plotly_chart(fig,use_container_width=True,config=TCFG)
        st.markdown('<div style="background:rgba(255,184,0,0.10);border-left:3px solid '+YW+';'
                    'border-radius:0 9px 9px 0;padding:9px 11px;font-size:11px;color:#E2E8F0;">'
                    '⚠ First 90-day drop-off critical — consider buddy program + early lock-in'
                    '</div>',unsafe_allow_html=True)

    with r1b:
        sat_h=(CHDR("Partner Satisfaction","NPS",YW,YW_G)+
            '<div style="text-align:center;padding:6px 0 12px;">'
            '<div style="font-size:46px;font-family:Archivo Black,sans-serif;color:'+GN+';line-height:1;'
            'text-shadow:0 0 24px rgba(0,196,106,0.4);">7.4</div>'
            '<div style="font-size:11px;color:#64748B;margin-top:4px;margin-bottom:14px;font-family:DM Mono,monospace;">Overall NPS / 10</div>'
            '<div style="height:6px;background:rgba(255,255,255,0.08);border-radius:999px;overflow:hidden;margin-bottom:4px;">'
            '<div style="height:100%;width:74%;border-radius:999px;'
            'background:linear-gradient(90deg,'+OR+','+GN+');box-shadow:0 0 12px rgba(0,196,106,0.3);"></div></div>'
            '<div style="display:flex;justify-content:space-between;font-size:9px;color:#475569;'
            'font-family:DM Mono,monospace;margin-bottom:14px;"><span>0</span><span>5</span><span>10</span></div></div>'+
            PROG("Pay satisfaction","6.2",62,YW)+PROG("App experience","7.8",78,GN)+
            PROG("Support quality","6.9",69,OR)+PROG("Physical safety","8.3",83,GN)+
            PROG("Earning stability","5.9",59,RD))
        st.markdown(G(sat_h),unsafe_allow_html=True)

    with r1c:
        ah2=CHDR("HR Alerts","4 Critical",RD,RD_G)
        for kind,msg,t in ALERTS: ah2+=ALERT(kind,msg,t)
        st.markdown(G(ah2),unsafe_allow_html=True)

    # Row 2: Trend + Funnel
    r2a,r2b=st.columns([3,2])
    with r2a:
        met=st.radio("Metric",["Retention","Attrition","Onboards"],horizontal=True,key="trend1",label_visibility="collapsed")
        td2={"Retention":([62,63.8,65.2,66,67.1,68.2],GN),
             "Attrition":([36,34.8,33.2,33.8,32.6,31.8],RD),
             "Onboards":([11200,12400,14800,13200,15600,14000],OR)}
        d2,c2=td2[met]
        st.markdown(G(CHDR("Monthly Partner Trend")),unsafe_allow_html=True)
        st.plotly_chart(line_fig(MONTHS,d2,c2,160),use_container_width=True,config=TCFG)
    with r2b:
        maxf=FUNNEL[0]["n"]; fh=CHDR("Onboarding Funnel","This Month",BL,BL_G)
        for f in FUNNEL:
            w=round((f["n"]/maxf)*100)
            fh+=('<div style="display:flex;align-items:center;gap:8px;margin-bottom:5px;">'
                 '<div style="font-size:10px;color:#64748B;width:125px;text-align:right;'
                 'font-family:DM Mono,monospace;flex-shrink:0;">'+f["nm"]+'</div>'
                 '<div style="height:28px;border-radius:999px;background:'+f["color"]+';'
                 'width:'+str(w)+'%;min-width:50px;display:flex;align-items:center;padding:0 12px;'
                 'opacity:0.88;box-shadow:0 0 10px '+f["color"]+'44;">'
                 '<span style="font-size:11px;font-weight:700;color:#fff;white-space:nowrap;">'+str(round(f["n"]/1000,1))+'K</span></div>'
                 '<div style="font-size:10px;color:#64748B;font-family:DM Mono,monospace;">'+str(w)+'%</div></div>')
        st.markdown(G(fh),unsafe_allow_html=True)

    # Row 3: Ops + Financials
    r3a,r3b=st.columns(2)
    with r3a:
        oh=CHDR("Operational Metrics","Live",GN,GN_G)
        oh+=OPROW("🚀","Order Completion Rate","All cities · Active partners","96.7%",GN)
        oh+=OPROW("⭐","Avg Customer Rating","Last 30 days","4.22★",YW)
        oh+=OPROW("⏱","Avg Delivery Time","Peak: 12-2PM, 7-9PM","28.4 min",OR)
        oh+=OPROW("📍","Partner Utilisation","Hrs active / hrs logged","71.3%",GN)
        st.markdown(G(oh),unsafe_allow_html=True)
    with r3b:
        fh2=CHDR("Financial Metrics")
        fh2+=FINROW("Cost Per Delivery","₹38.60",OR,62,"Target ₹35.00 · 10.3% over budget")
        fh2+=FINROW("Platform Growth","+8.4% MoM",GN,78,"Target +7.0% · Exceeding Q1 goals")
        fh2+=FINROW("Onboarding Cost","₹1,240",YW,48,"14K onboards · Kit + training + BGV")
        fh2+=FINROW("Grievance Resolution","₹84L/mo","#94A3B8",55,"Support + escalations + comp.")
        st.markdown(G(fh2),unsafe_allow_html=True)

    # Row 4: City grid + Cohort
    r4a,r4b=st.columns(2)
    with r4a:
        ch=CHDR("City-wise Partner Health","6 Cities",OR,OR_G)
        ch+='<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;">'
        for city in CITIES:
            ch+=('<div style="padding:12px 14px;border-radius:12px;background:rgba(255,255,255,0.04);'
                 'border:1px solid rgba(255,255,255,0.10);cursor:pointer;'
                 'transition:border-color 0.2s;">'
                 '<div style="font-size:9px;font-weight:700;letter-spacing:1.4px;color:#475569;'
                 'font-family:DM Mono,monospace;margin-bottom:5px;">'+city["name"].upper()+'</div>'
                 '<div style="font-size:24px;font-weight:700;font-family:Archivo Black,sans-serif;'
                 'color:'+city["color"]+';line-height:1;text-shadow:0 0 16px '+city["color"]+'55;">'+str(city["ret"])+'%</div>'
                 '<div style="font-size:10px;color:#64748B;margin-top:3px;font-family:DM Mono,monospace;">'+city["status"]+'</div>'
                 '<div style="height:2px;background:rgba(255,255,255,0.08);border-radius:999px;margin-top:8px;overflow:hidden;">'
                 '<div style="height:100%;width:'+str(city["ret"])+'%;background:'+city["color"]+';'
                 'border-radius:999px;box-shadow:0 0 6px '+city["color"]+'88;"></div>'
                 '</div></div>')
        ch+='</div>'
        st.markdown(G(ch),unsafe_allow_html=True)
    with r4b:
        st.markdown(G(CHDR("Cohort Retention Heatmap","M1-M6",BL,BL_G)+cohort_table()),unsafe_allow_html=True)

    # Row 5: Attrition heatmap + Risk matrix
    r5a,r5b=st.columns(2)
    with r5a:
        random.seed(42)
        hm=CHDR("Attrition Activity — Last 12 Weeks")
        hm+='<div style="display:flex;gap:6px;margin-bottom:7px;">'
        for day in ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]:
            hm+='<div style="flex:1;text-align:center;font-size:9px;color:#475569;font-family:DM Mono,monospace;">'+day+'</div>'
        hm+='</div><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:3px;">'
        for _ in range(84):
            v=random.random()
            op=0.08 if v<.2 else 0.22 if v<.4 else 0.42 if v<.6 else 0.65 if v<.8 else 0.88
            hm+='<div style="height:18px;border-radius:4px;background:rgba(255,82,0,'+str(op)+');cursor:pointer;"></div>'
        hm+='</div>'
        hm+=('<div style="display:flex;align-items:center;gap:6px;margin-top:10px;'
             'font-size:10px;color:#475569;font-family:DM Mono,monospace;">'
             '<span>Low</span>'+
             ''.join('<div style="width:14px;height:14px;border-radius:3px;background:rgba(255,82,0,'+str(o)+');"></div>' for o in [.08,.22,.42,.65,.88])+
             '<span>High</span></div>')
        st.markdown(G(hm),unsafe_allow_html=True)
    with r5b:
        rm=CHDR("Partner Risk Matrix","Real-time",YW,YW_G)
        rm+='<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin-top:4px;">'
        for val,lbl,col,bg in [
            ("12,840","At-Risk",      RD,  RD_G),
            ("28,310","Watch Zone",   YW,  YW_G),
            ("1,43,170","Stable",     GN,  GN_G),
            ("6,240","Top Performers",PU,  PU_G),
            ("3,842","Open Grievances",BL, BL_G),
            ("1,240","New Today",     OR,  OR_G),
        ]:
            rm+=('<div style="padding:13px;border-radius:12px;text-align:center;background:'+bg+';'
                 'border:1px solid '+col+'44;cursor:pointer;">'
                 '<div style="font-size:19px;font-weight:700;font-family:Archivo Black,sans-serif;color:'+col+';'
                 'text-shadow:0 0 14px '+col+'66;">'+val+'</div>'
                 '<div style="font-size:9px;color:#64748B;margin-top:4px;font-family:DM Mono,monospace;">'+lbl+'</div></div>')
        rm+='</div>'
        rm+=('<div style="background:'+PU_G+';border-left:3px solid '+PU+';border-radius:0 10px 10px 0;'
             'padding:10px 13px;margin-top:12px;">'
             '<div style="color:'+PU+';font-size:9px;font-family:DM Mono,monospace;letter-spacing:.8px;font-weight:700;">AI INSIGHT</div>'
             '<div style="color:#E2E8F0;font-size:11px;margin-top:3px;">Top performers (6,240) show 3.4× higher retention. Fast-track to Platinum tier.</div>'
             '</div>')
        st.markdown(G(rm),unsafe_allow_html=True)

# ═══════════════════ TAB 2 — RETENTION ════════════════════════════════════════
with tab2:
    c=st.columns(4)
    for i,(lbl,val,sub) in enumerate([("30-Day Retention","68.2%","↑ 2.1% QoQ"),
        ("90-Day Retention","54.8%","Target 60%"),("Attrition Rate","31.8%","↓ Improving"),
        ("New Onboards","14,000","↑ 12.9%")]):
        c[i].metric(lbl,val,sub)
    st.markdown("<div style='margin-top:8px;'></div>",unsafe_allow_html=True)
    rc1,rc2=st.columns(2)
    with rc1:
        met2=st.radio("Trend",["Retention","Attrition","Onboards"],horizontal=True,key="ret2",label_visibility="collapsed")
        td3={"Retention":([62,63.8,65.2,66,67.1,68.2],GN),
             "Attrition":([36,34.8,33.2,33.8,32.6,31.8],RD),
             "Onboards":([11200,12400,14800,13200,15600,14000],OR)}
        d3,c3=td3[met2]
        st.markdown(G(CHDR("Retention Trend — 6 Months")),unsafe_allow_html=True)
        st.plotly_chart(line_fig(MONTHS,d3,c3,210),use_container_width=True,config=TCFG)
    with rc2:
        st.markdown(G(CHDR("Cohort Retention Heatmap","M1-M6",BL,BL_G)+cohort_table()),unsafe_allow_html=True)
    rc3,rc4=st.columns(2)
    with rc3:
        cn=[c["name"] for c in CITIES]; cv=[c["ret"] for c in CITIES]; cc=[c["color"] for c in CITIES]
        st.markdown(G(CHDR("Retention by City")),unsafe_allow_html=True)
        st.plotly_chart(bar_fig(cn,cv,cc,230,text=[str(v)+"%" for v in cv]),use_container_width=True,config=TCFG)
    with rc4:
        st.markdown(G(CHDR("Exit Reason Analysis","Exit Surveys",YW,YW_G)),unsafe_allow_html=True)
        st.plotly_chart(donut_fig(["Low Earnings","Long Hours","App Issues","No Benefits","Competition"],
                                  [35,25,18,12,10],[RD,OR,YW,GN,BL],230),use_container_width=True,config=TCFG)

# ═══════════════════ TAB 3 — OPERATIONS ═══════════════════════════════════════
with tab3:
    c=st.columns(4)
    for i,(lbl,val,sub) in enumerate([("Order Completion","96.7%","↑ 0.3% above target"),
        ("Customer Rating","4.22★","↓ below 4.3 target"),
        ("Avg Delivery Time","28.4m","↑ 3.4m over target"),
        ("Utilisation Rate","71.3%","↑ 3.3% above target")]):
        c[i].metric(lbl,val,sub)
    st.markdown("<div style='margin-top:8px;'></div>",unsafe_allow_html=True)
    oc1,oc2=st.columns(2)
    with oc1:
        st.markdown(G(CHDR("Weekly Delivery Performance")),unsafe_allow_html=True)
        st.plotly_chart(line_fig(["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],
                                 [95.2,96.8,97.1,96.4,97.3,94.8,93.6],GN,210),use_container_width=True,config=TCFG)
    with oc2:
        hrs=["8","9","10","11","12","13","14","15","16","17","18","19","20","21","22"]
        vol=[120,180,240,280,420,460,380,220,180,260,380,480,420,320,180]
        hc=[OR if v>=400 else YW if v>=300 else GN for v in vol]
        st.markdown(G(CHDR("Peak Hour Analysis","Today",OR,OR_G)),unsafe_allow_html=True)
        st.plotly_chart(bar_fig(hrs,vol,hc,210),use_container_width=True,config=TCFG)
    oc3,oc4=st.columns(2)
    with oc3:
        pn=[p["name"] for p in PLATFORMS]; pc=[96.7,94.2,97.8,95.1,92.4]; pcols=[p["color"] for p in PLATFORMS]
        st.markdown(G(CHDR("Platform Completion Comparison")),unsafe_allow_html=True)
        st.plotly_chart(bar_fig(pc,pn,pcols,230,horiz=True,text=[str(v)+"%" for v in pc]),use_container_width=True,config=TCFG)
    with oc4:
        fh3=CHDR("Fatigue & Safety Monitor","Priority",RD,RD_G)
        for lbl2,val2,col2,bg2 in [
            ("Partners 10h+ combined today","197",RD,RD_G),
            ("Approaching 8h threshold","842",YW,YW_G),
            ("Women in group delivery (night)","819",GN,GN_G),
            ("Night shift unassigned women","23",RD,RD_G)]:
            fh3+=('<div style="display:flex;align-items:center;justify-content:space-between;'
                  'padding:10px 13px;background:'+bg2+';border-radius:12px;margin-bottom:8px;'
                  'border:1px solid '+col2+'44;">'
                  '<span style="color:#E2E8F0;font-size:12px;font-weight:500;">'+lbl2+'</span>'
                  '<span style="color:'+col2+';font-family:DM Mono,monospace;font-weight:700;font-size:17px;'
                  'text-shadow:0 0 12px '+col2+'77;">'+val2+'</span></div>')
        fh3+=('<div style="background:rgba(255,82,0,0.12);border-left:3px solid '+OR+';'
              'border-radius:0 9px 9px 0;padding:10px 13px;margin-top:4px;">'
              '<div style="color:'+OR+';font-size:9px;font-family:DM Mono,monospace;letter-spacing:.8px;font-weight:700;">SAFETY FLAG</div>'
              '<div style="color:#E2E8F0;font-size:11px;margin-top:3px;">Surge override active for Heatwave — 847 workers on base rate.</div>'
              '</div>')
        st.markdown(G(fh3),unsafe_allow_html=True)

# ═══════════════════ TAB 4 — FINANCIALS ═══════════════════════════════════════
with tab4:
    c=st.columns(4)
    for i,(lbl,val,sub) in enumerate([("Cost Per Delivery","₹38.60","↑ 10.3% over budget"),
        ("Platform Growth","+8.4% MoM","↑ above 7% target"),
        ("Incentive Payout","₹12.4Cr","Due this month"),
        ("SS Fund Contribution","₹14.2L","Due in 3 days")]):
        c[i].metric(lbl,val,sub)
    st.markdown("<div style='margin-top:8px;'></div>",unsafe_allow_html=True)
    fc1,fc2=st.columns(2)
    with fc1:
        st.markdown(G(CHDR("Payout Breakdown by Platform")),unsafe_allow_html=True)
        st.plotly_chart(stacked_fig(["Swiggy","Zomato","Blinkit","Zepto","Dunzo"],
            [{"name":"Base Pay","y":[58,52,63,60,55],"color":BL},
             {"name":"Incentive","y":[27,32,24,28,30],"color":GN},
             {"name":"Fuel","y":[15,16,13,12,15],"color":TL}],250),use_container_width=True,config=TCFG)
    with fc2:
        st.markdown(G(CHDR("Monthly Cost Trend")),unsafe_allow_html=True)
        st.plotly_chart(line_fig(MONTHS,[36.2,37.1,38.0,38.4,38.8,38.6],OR,250),use_container_width=True,config=TCFG)
    wc=st.columns(5)
    wage_data=[(58,27,15),(52,32,16),(63,24,13),(60,28,12),(55,30,15)]
    for i,p in enumerate(PLATFORMS):
        with wc[i]:
            wh=('<div style="background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.12);'
                'border-radius:14px;padding:14px;">'
                '<div style="font-size:9px;font-weight:700;color:#64748B;text-transform:uppercase;'
                'letter-spacing:1.2px;font-family:DM Mono,monospace;margin-bottom:13px;'
                'display:flex;align-items:center;gap:7px;">'
                '<div style="width:6px;height:6px;border-radius:50%;background:'+p["color"]+';'
                'box-shadow:0 0 7px '+p["color"]+'99;"></div>'+p["name"]+'</div>')
            b,inc,fuel=wage_data[i]
            wh+=PROG("Base",str(b)+"%",b,BL)+PROG("Incentive",str(inc)+"%",inc,GN)+PROG("Fuel",str(fuel)+"%",fuel,TL)
            wh+='</div>'
            st.markdown(wh,unsafe_allow_html=True)

# ═══════════════════ TAB 5 — COMPLIANCE ═══════════════════════════════════════
with tab5:
    c=st.columns(4)
    for i,(lbl,val,sub) in enumerate([("e-Shram Verified","23,847","↑ 312 this week"),
        ("Aadhaar Linked","22,190","84.7% of total"),
        ("Pending KYC","2,363","18 flagged today"),
        ("Benefit Eligible","4,810","342 near threshold")]):
        c[i].metric(lbl,val,sub)
    st.markdown("<div style='margin-top:8px;'></div>",unsafe_allow_html=True)
    cc1,cc2=st.columns(2)
    with cc1:
        random.seed(42)
        th2=("".join('<th style="color:#64748B;font-size:9px;font-family:DM Mono,monospace;'
                     'text-align:left;padding:7px 8px;border-bottom:1px solid rgba(255,255,255,0.08);'
                     'text-transform:uppercase;letter-spacing:.8px;">'+h+'</th>'
                     for h in ["Platform","Total","e-Shram","Aadhaar","Pending"]))
        rows2=""
        for p in PLATFORMS:
            e=int(p["workers"]*(0.91+random.random()*0.07))
            a=int(e*(0.88+random.random()*0.10)); pn=p["workers"]-e
            pbg=RD_G if pn>200 else YW_G; pfc=RD if pn>200 else YW
            rows2+=('<tr style="border-bottom:1px solid rgba(255,255,255,0.05);">'
                    '<td style="padding:9px 8px;font-size:12px;">'
                    '<span style="display:inline-block;width:7px;height:7px;border-radius:50%;background:'+p["color"]+';'
                    'margin-right:8px;box-shadow:0 0 6px '+p["color"]+'99;"></span>'
                    '<span style="color:#FFFFFF;font-weight:600;">'+p["name"]+'</span></td>'
                    '<td style="padding:9px 8px;color:#94A3B8;font-size:11px;font-family:DM Mono,monospace;">'+str(p["workers"])+'</td>'
                    '<td style="padding:9px 8px;color:'+GN+';font-size:11px;font-family:DM Mono,monospace;">'+str(e)+'</td>'
                    '<td style="padding:9px 8px;color:'+BL+';font-size:11px;font-family:DM Mono,monospace;">'+str(a)+'</td>'
                    '<td style="padding:9px 8px;"><span style="background:'+pbg+';color:'+pfc+';font-size:10px;'
                    'padding:2px 8px;border-radius:999px;font-family:DM Mono,monospace;font-weight:700;">'+str(pn)+'</span></td>'
                    '</tr>')
        et=(CHDR("e-Shram & Aadhaar Verification","Live",GN,GN_G)+
            '<div style="overflow-x:auto;"><table style="width:100%;border-collapse:collapse;">'
            '<thead><tr>'+th2+'</tr></thead><tbody>'+rows2+'</tbody></table></div>')
        st.markdown(G(et),unsafe_allow_html=True)
    with cc2:
        st.markdown(G(CHDR("Benefit Eligibility Timeline","90-Day",BL,BL_G)),unsafe_allow_html=True)
        st.plotly_chart(bar_fig(["1,820","1,648","1,000","342"],
                                ["0-30 days","31-60 days","61-89 days","90+ DUE"],
                                [GN,YW,OR,RD],210,horiz=True),use_container_width=True,config=TCFG)
        st.markdown('<div style="background:rgba(255,64,64,0.12);border:1px solid rgba(255,64,64,0.32);'
                    'border-radius:12px;padding:12px 14px;display:flex;gap:9px;align-items:flex-start;">'
                    '<span style="font-size:18px;">⚠️</span><div>'
                    '<div style="color:'+RD+';font-size:12px;font-weight:700;font-family:Archivo Black,sans-serif;">'
                    '342 workers overdue for benefit processing</div>'
                    '<div style="color:#94A3B8;font-size:11px;margin-top:3px;">Action required within 7 days — SSFW Act 2026</div>'
                    '</div></div>',unsafe_allow_html=True)
    cc3,cc4=st.columns(2)
    with cc3:
        sh2=CHDR("Surge Override Controls","Safety Override",RD,RD_G)
        surge_items=[
            ("heatwave","🌡️","Heatwave Alert","Temp >42°C — 847 workers exposed",OR,OR_G),
            ("rain","🌧️","Heavy Rainfall","Red alert — 23 zones affected",BL,BL_G),
            ("storm","⛈️","Cyclone Warning","NDRF advisory active",PU,PU_G)]
        for key,ico,lbl2,sub2,col2,bg2 in surge_items:
            active=st.session_state.surge[key]
            s_bg=bg2 if active else "rgba(255,255,255,0.03)"
            s_bc=col2 if active else "rgba(255,255,255,0.10)"
            logged=('<div style="margin-top:8px;background:rgba(0,0,0,0.20);border-radius:8px;'
                    'padding:7px 11px;color:#94A3B8;font-size:11px;font-family:DM Mono,monospace;">'
                    '✓ Surge suspended — base rate enforced · '+datetime.now().strftime("%H:%M")+' IST</div>') if active else ""
            sh2+=('<div style="background:'+s_bg+';border:1px solid '+s_bc+';'
                  'border-radius:12px;padding:13px 15px;margin-bottom:8px;">'
                  '<div style="display:flex;justify-content:space-between;align-items:center;">'
                  '<div style="display:flex;gap:11px;align-items:center;">'
                  '<span style="font-size:20px;">'+ico+'</span>'
                  '<div><div style="color:#FFFFFF;font-size:13px;font-weight:700;font-family:Archivo Black,sans-serif;">'+lbl2+'</div>'
                  '<div style="color:#64748B;font-size:11px;margin-top:2px;font-family:DM Mono,monospace;">'+sub2+'</div></div></div>'
                  '<span style="background:'+(GN_G if active else OR_G)+';color:'+(GN if active else OR)+';'
                  'font-size:9px;font-family:DM Mono,monospace;padding:3px 10px;border-radius:999px;font-weight:700;'
                  'border:1px solid '+(GN if active else OR)+'55;">'+("ACTIVE" if active else "OVERRIDE")+'</span>'
                  '</div>'+logged+'</div>')
        st.markdown(G(sh2),unsafe_allow_html=True)
        for key,ico,lbl2,sub2,col2,bg2 in surge_items:
            active=st.session_state.surge[key]
            if st.button(("DEACTIVATE — " if active else "ACTIVATE — ")+lbl2,key="s_"+key):
                st.session_state.surge[key]=not active
                st.rerun()
    with cc4:
        st.markdown(G(CHDR("Algorithm Transparency Score","TPRCA 2025",BL,BL_G)),unsafe_allow_html=True)
        st.plotly_chart(bar_fig(["Explainability","Fairness","Override Rate","Audit Freq.","Consent"],
                                [72,61,88,94,79],[YW,RD,GN,GN,YW],240),use_container_width=True,config=TCFG)

# ═══════════════════ TAB 6 — MEASURING SUCCESS ════════════════════════════════
with tab6:
    st.markdown('<div style="background:rgba(59,139,212,0.10);border:1px solid rgba(59,139,212,0.24);'
                'border-radius:14px;padding:14px 20px;margin-bottom:18px;">'
                '<span style="color:#CBD5E1;font-size:13px;">Effectiveness measured through '
                '<b style="color:#FFFFFF;">Workforce</b>, <b style="color:#FFFFFF;">Operational</b>, and '
                '<b style="color:#FFFFFF;">Financial</b> indicators — ensuring '
                '<b style="color:'+BL+';">continuous improvement in HR practices</b>.</span></div>',
                unsafe_allow_html=True)
    c=st.columns(6)
    for i,(lbl,val,sub) in enumerate([("Worker Retention","87.4%","↑ 3.2% QoQ"),
        ("Satisfaction","4.1/5","↑ 0.3 pts"),("Order Completion","92.8%","↑ 1.4% MoM"),
        ("Customer Rating","4.3/5","Avg platforms"),("Cost/Service","₹28","↓ 2.1% eff."),
        ("Platform Growth","+18.4%","YoY workers")]):
        c[i].metric(lbl,val,sub)
    st.markdown("<div style='margin-top:10px;'></div>",unsafe_allow_html=True)
    sw,so,sf=st.columns(3)
    with sw:
        wh2=(CHDR("Workforce Metrics","People",GN,GN_G)+
             PROG("Worker Retention Rate","87.4%",87,GN)+
             PROG("Satisfaction Score","4.1/5",82,BL)+
             PROG("Avg Tenure","8.5 mo",68,PU))
        st.markdown(G(wh2),unsafe_allow_html=True)
        st.plotly_chart(line_fig(MONTHS,[78,81,83,85,87,87.4],GN,155),use_container_width=True,config=TCFG)
    with so:
        oh2=(CHDR("Operational Metrics","Delivery",YW,YW_G)+
             PROG("Order Completion","92.8%",93,YW)+
             PROG("Customer Rating","4.3/5",86,TL)+
             PROG("On-Time Delivery","89.3%",89,OR)+
             PROG("Dispute Resolution","94.1%",94,BL))
        st.markdown(G(oh2),unsafe_allow_html=True)
        st.plotly_chart(line_fig(MONTHS,[88.2,89.5,90.1,91.4,92.0,92.8],YW,155),use_container_width=True,config=TCFG)
    with sf:
        fh4=(CHDR("Financial Metrics","Economics",OR,OR_G)+
             PROG("Cost per Service","₹28",72,RD)+
             PROG("Platform Growth","+18.4%",74,GN)+
             PROG("Revenue/Worker","₹1,240",68,BL)+
             PROG("SS Fund Util.","91%",91,PU))
        st.markdown(G(fh4),unsafe_allow_html=True)
        st.plotly_chart(line_fig(MONTHS,[31,30,29.5,29,28.5,28],RD,155),use_container_width=True,config=TCFG)
    st.markdown(G(CHDR("Continuous Improvement — Oct 2025 → Mar 2026","QoQ Delta",BL,BL_G)),unsafe_allow_html=True)
    names_i=["Retention %","Satisfaction","Order Compl.","Cust. Rating","Cost/Svc","Plat. Growth","SS Fund","Dispute Res."]
    base_i=[78.0,72.0,88.2,80.0,62.0,32.8,84.0,88.0]
    curr_i=[87.4,82.0,92.8,86.0,71.8,73.6,91.0,94.1]
    ic_cols=[GN,BL,YW,TL,RD,GN,PU,BL]
    st.plotly_chart(grouped_fig(names_i,[
        {"name":"Baseline (Oct)","y":base_i,"color":"rgba(255,255,255,0.10)"},
        {"name":"Current (Mar)", "y":curr_i,"color":ic_cols,"show_legend":True}],260),
        use_container_width=True,config=TCFG)
    fams=["Workforce","Workforce","Operational","Operational","Financial","Financial","Financial","Operational"]
    pills='<div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:6px;">'
    for fam,nm,b,cu,col in zip(fams,names_i,base_i,curr_i,ic_cols):
        d=round(cu-b,1); arrow="▲" if d>0 else "▼"; sign="+" if d>0 else ""
        pills+=('<div style="background:rgba(255,255,255,0.06);backdrop-filter:'+BLUR+';'
                'border:1px solid rgba(255,255,255,0.14);border-radius:12px;'
                'padding:11px 15px;min-width:158px;flex:1;">'
                '<div style="color:#475569;font-size:9px;font-family:DM Mono,monospace;'
                'letter-spacing:.08em;text-transform:uppercase;margin-bottom:4px;">'+fam+'</div>'
                '<div style="color:#CBD5E1;font-size:11px;margin-bottom:7px;font-weight:500;">'+nm+'</div>'
                '<div style="display:flex;justify-content:space-between;align-items:baseline;">'
                '<span style="color:#475569;font-size:10px;font-family:DM Mono,monospace;">'+str(b)+' → '+str(cu)+'</span>'
                '<span style="color:'+col+';font-size:14px;font-family:DM Mono,monospace;font-weight:700;'
                'text-shadow:0 0 10px '+col+'77;">'+arrow+' '+sign+str(d)+'</span>'
                '</div></div>')
    pills+='</div>'
    st.markdown(pills,unsafe_allow_html=True)
