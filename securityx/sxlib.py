"""Shared helpers for SecurityX lesson files (keeps each lesson to its content)."""
from lib import *

def mk(mod, n, obj, title, src, slides, minutes=25):
    return {"id": f"sx-{mod}-l{n}", "module": mod, "n": n, "obj": obj, "title": title, "minutes": minutes, "sources": src, "slides": slides}

def head(intro_title, intro_ps, real, objectives, exam):
    return [S("intro", "Introduction", intro_title, [*[P(p) for p in intro_ps], C("real", real[0], real[1])], "Ask the learner what they already know about this topic."),
            S("objectives", "Learning objectives", "By the end of this lesson you can", [UL(*objectives), C("exam", exam[0], exam[1])], "Keep this brief.")]

def tail(misc, mistake, summary, qs, note=""):
    return [S("misconceptions", "Common misconceptions", "Watch out for these", [UL(*misc), C("mistake", mistake[0], mistake[1])], "Ask which of these the learner believed."),
            S("summary", "Lesson summary", "Key points", [UL(*summary)], note or "Recap the worked example."),
            S("assess", "Knowledge assessment", "Lesson assessment", [AS(*[AQ(*q) for q in qs])], "Aim for at least 4 of 5.")]
