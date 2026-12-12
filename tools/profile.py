"""Assemble the profile and its accessible text companion without changing the data plots."""
from pathlib import Path
from html import escape
from random import Random
import math

root = Path(__file__).resolve().parents[1]
folder = root / "assets/folio"
github = "https://github.com/AmjadAAYD/"
volt = github+"Voltgeist"
site = "https://voltgeist.app/"
sky = "#09091c"
warm = "#ff9f70"
paper = "#fff7e6"
ice = "#a4ddff"
out, doc = [], ["# Amjad AAYD", "Independent data scientist in Morocco. I work with time series, machine learning and controller software."]


def link(file, alt, url, w=1200):
    src = 'https://voltgeist.app/api/figures.svg' if file=='metrics.svg' else 'assets/folio/'+file
    assert (folder/file).exists()
    out.append(f'<a href="{url}"><img src="{src}" alt="{escape(alt)}" width="{math.floor(10000*w/12)/10000:g}%" align="top"></a>')


def text(x,y,t,n=33,c=paper,b=False,anchor="start"):
    spacing=-1.9 if n>42 else -.5
    return f'<text font-family="Arial,Helvetica,sans-serif" font-size="{n}" fill="{c}" text-anchor="{anchor}" font-weight="{700 if b else 400}" x="{x}" y="{y}" letter-spacing="{spacing}">{escape(t)}</text>'


def art(name,h,url,alt,body,bg=sky,end=sky,w=1200):
    rng=Random(name)
    dots="".join(f'<circle cx="{rng.randrange(w)}" cy="{rng.randrange(h)}" r="1" fill="#fff" opacity=".23"/>' for i in range(w*h//2100))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(alt)}</title><defs><linearGradient id="b" x2="0" y2="1"><stop stop-color="{bg}"/><stop offset="1" stop-color="{end}"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#b)"/>{dots}{body}</svg>'
    (folder/(name+".svg")).write_text(svg,encoding="utf-8")
    link(name+".svg",alt,url,w)


def row(name,items,bg=sky,accent=warm):
    for i,(title,url) in enumerate(items):
        w=1200//len(items)
        a=f'<path d="M24 0H{w-24}" stroke="{accent}" stroke-opacity=".55" stroke-width="2"/>'+text(w//2,70,title+" ↗",34,accent,True,"middle")
        art(name+str(i),116,url,title,a,bg,bg,w)
    doc.append(" · ".join(f"[{s}]({url})" for s,url in items))


def paragraph(name,title,lines,url,bg=sky,end=sky,accent=warm):
    a=text(51,80,title,55,accent,True)
    for j,s in enumerate(lines):
        a+=text(53,147+j*47,s,34)
    art(name,160+47*len(lines),url,title+". "+" ".join(lines),a,bg,end)
    doc.append(f"## [{title}]({url})\n\n"+" ".join(lines))


link("eclipse.svg","Amjad AAYD. Data science, AI and hardware. Morocco.","PROFILE.md")
paragraph("intro","I like finding out what changed.",[
    "A tiny dip in a star’s light. A forecast that misses a hot day.",
    "A stick that moves too far when I barely touch it.",
    "I’m an independent data scientist in Morocco. I spend my",
    "free time building software for the hardware I use."],"PROFILE.md",sky,"#160e16")
link("feature.webp","Voltgeist. The controller studio I wanted for my own EasySMX.",volt)
doc.append("## [Voltgeist]("+volt+")\n\nMy open-source controller studio for EasySMX, GameSir and Xbox on Windows and Linux. I started out as a customer, then built tools for mapping buttons, tuning stick curves and designing screen animations. The figures below the project artwork count public release file downloads, repository stars and forks, alongside the latest release version.")
link("metrics.svg","Voltgeist release file downloads, GitHub stars, forks and latest version. Check repository activity.",volt+"/releases")
row("links",[("Website",site),("Download",volt+"/releases"),("Workshop","https://workshop.voltgeist.app/")],"#0a081b")
paragraph("signals","Two signals I keep coming back to",[
    "I use a simple baseline first. It gives me a way to tell whether",
    "a more complicated model is actually helping."],"PROFILE.md","#0a081b","#0b0d20",ice)
exo=github+"exoplanet-transit-detection"
link("transit.svg","TRAPPIST-1. Measured relative flux over the transit from the ExoDetect project.",exo)
paragraph("planets","Finding planets in NASA data ↗",[
    "I searched raw light curves for repeating dips. For TRAPPIST-1,",
    "the search recovered six of seven known planets. I checked",
    "the periods against published values before trying a CNN."],exo,"#0b0d20","#0b0d20")
rabat=github+"arima-vs-lstm-forecasting"
link("rabat.svg","Daily mean temperature from 43,848 hourly readings in Rabat, 2020–2024.",rabat)
paragraph("forecast","Does the neural network earn its keep? ↗",[
    "I compared ARIMA and an LSTM on the same test period.",
    "The chart shows daily averages from my hourly Rabat data.",
    "I used MAE and RMSE to compare the forecast errors."],rabat,"#0b0d20","#111831",ice)
art("other",148,"PROFILE.md","More projects",text(52,94,"More projects",66,paper,True),"#111831","#181d38")
for i,(title,lines,slug,c) in enumerate([
    ("Weather data pipeline",["From raw records to a Power BI dashboard with Airflow,","MinIO and Docker."],"weather-data-pipeline",ice),
    ("Daily technology brief",["A LangGraph workflow retrieves material from Qdrant","and assembles a daily report with n8n."],"sma-veille-technologique",warm),
    ("Comparing spam filters",["TF-IDF, Word2Vec and a zero-shot model on the same","1,160 test emails."],"spam-detection-nlp",ice),
    ("Chest X-ray classification",["A PyTorch study with a VGG-style CNN. It reached","87.5% accuracy on 624 held-out images."],"pneumonia-detection-pytorch",warm)]):
    x=1070
    artmark='<g fill="none" stroke="'+c+'" stroke-width="3">'
    for j in range(8):
        artmark+=f'<ellipse cx="{x}" cy="111" rx="{77-j*3}" ry="{21+i*5}" transform="rotate({j*(15+i*4)} {x} 111)" />'
    a=artmark+'</g>'+text(53,74,title+" ↗",47,c,True)+text(53,133,lines[0],32)+text(53,177,lines[1],32)
    bg=["#181d38","#101b30","#17152b","#131329",sky]
    art("project"+str(i),235,github+slug,title+". "+" ".join(lines),a,bg[i],bg[i+1])
    doc.append(f"### [{title}]({github+slug})\n\n"+" ".join(lines))
paragraph("tools","What I build with",[
    "Python, PyTorch and scikit-learn for experiments. Airflow",
    "and Docker for pipelines. Rust, Tauri, React and TypeScript",
    "for the desktop tools I work on after hours."],"PROFILE.md",sky,sky,ice)
row("footer",[("All projects","https://github.com/AmjadAAYD?tab=repositories"),("Text profile","PROFILE.md"),("Support","https://ko-fi.com/x20ctl")])
link("end.svg","If it has a baseline, it can be beaten.",github+"arima-vs-lstm-forecasting")
doc.append("[Source of the folded flux](https://github.com/AmjadAAYD/exoplanet-transit-detection/blob/main/site/public/data/trappist1.json) · [Source of the daily averages](https://github.com/AmjadAAYD/arima-vs-lstm-forecasting/blob/master/rabat_temperature.csv)")
(root/"README.md").write_text('<p align="center">'+''.join(out)+'</p>\n',encoding="utf-8")
(root/"PROFILE.md").write_text("\n\n".join(doc)+"\n",encoding="utf-8")
