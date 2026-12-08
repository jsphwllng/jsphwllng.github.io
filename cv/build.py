import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}


def esc(text):
    return "".join(SPECIAL.get(c, c) for c in str(text))


def jobs(entries):
    out = []
    for job in entries:
        out.append(rf"\begin{{joblong}}{{{esc(job['role'])} — {esc(job['org'])}}}{{{esc(job['dates']).replace('–', '--')}}}")
        out += [rf"\item {esc(b)}" for b in job["bullets"]]
        out.append(r"\end{joblong}")
    return out


def body(cv):
    links = " \\ $|$ \\ \n".join(
        rf"\href{{{l['url']}}}{{\raisebox{{-0.05\height}}\{l['icon']}\ {esc(l['text'])}}}" for l in cv["links"]
    )
    out = [
        r"\begin{tabularx}{\linewidth}{@{} C @{}}",
        rf"\Huge{{{esc(cv['name'])}}} \\[7.5pt]",
        links + r" \\",
        r"\end{tabularx}",
        "",
        r"\section{Summary}",
        esc(cv["summary"]),
        "",
        r"\section{Work Experience}",
        *jobs(cv["work"]),
        "",
        r"\section{Projects \& Writing}",
    ]
    for p in cv["projects"]:
        out += [rf"\href{{{p['url']}}}{{\textbf{{{esc(p['name'])}}}}} --- {esc(p['text'])}", ""]
    out += [r"\section{Volunteering}", *jobs(cv["volunteering"]), "", r"\section{Skills}", r"\begin{tabularx}{\linewidth}{@{}l X@{}}"]
    out += [rf"{esc(s['name'])} & {esc(s['items'])} \\" for s in cv["skills"]]
    out.append(r"\end{tabularx}")
    return "\n".join(out)


def main():
    src = (ROOT / "pages/cv.md").read_text()
    cv = yaml.safe_load(re.match(r"---\n(.*?)\n---", src, re.S).group(1))
    template = (ROOT / "cv/template.tex").read_text()
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "cv/build/cv.tex"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(template.replace("%%BODY%%", body(cv)))


if __name__ == "__main__":
    main()
