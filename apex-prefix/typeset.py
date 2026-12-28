"""Build the separate review note using Pandoc and pdfLaTeX."""
import re
import subprocess
import sys
from pathlib import Path

src = Path(__file__).resolve().parent
dest = Path(sys.argv[1] if len(sys.argv)>1 else 'typeset').resolve()
dest.mkdir(parents=True,exist_ok=True)
for fn, path in [('prefix','PREFIX.md'),('directions','../review-bwq59z/DIRECTIONS.md'),
                 ('depth','../review-bwq59z/GEOMETRY.md'),('arithmetic','../PROOF.md'),
                 ('scope','COUNTS.md')]:
    data = (src/path).read_text(encoding='utf8')
    if fn == 'depth':
        data = '## 1. An obstruction' + data.split('## 1. An obstruction',1)[1].split('## 2. A shorter',1)[0]
    if fn == 'arithmetic':
        data = '## 5. The arithmetic height lemma' + data.split('## 5. The arithmetic height lemma',1)[1]
        data = data.replace('Sections 2–4 and Lemma B give Theorem A.', 'Parts I and II, the depth lemma and Lemma B give Theorem A.')
        data = data.replace('With $J$ as in Section 3','With $J$ as specified above')
        data = data.replace('See [the reproduction instructions](README.md#reproduction).','See the reproduction instructions at the root of the repository.')
    data = re.sub(r'\[([^\]\n]*)\]\((?!https?://)[^)]+\)',r'\1',data)
    data = re.sub(r'^\*\*Ivaj .*?\*\*\s*\n','',data,flags=re.M)
    res = subprocess.run(['pandoc','-f','markdown+tex_math_dollars','-t','latex','--wrap=none'],
                         input=data,text=True,check=True,capture_output=True)
    tex = res.stdout
    tex = tex.replace('\\begin{longtable}', '\\begingroup\\small\\setlength{\\tabcolsep}{3pt}\n\\begin{longtable}').replace('\\end{longtable}', '\\end{longtable}\\endgroup')
    if fn=='directions':
        tex=tex.replace('\\subsection{8. Avoiding', '\\clearpage\n\\subsection{8. Avoiding')
        tex=tex.replace(r'{AXIS\_CLUSTERS ',r'{AXIS\_\allowbreak{}CLUSTERS ')
    if fn=='scope':
        tex=tex.replace('\\textbf{Example.} At', '\\clearpage\n\\textbf{Example.} At')
    if fn=='arithmetic':
        tex=tex.replace('\\begingroup\\small','\\begingroup\\footnotesize')
    (dest/(fn+'.tex')).write_text(tex,encoding='utf8')
(dest/'Apex634.tex').write_bytes((src/'Apex634.tex').read_bytes())
for j in range(2):
    subprocess.run(['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error',
                    'Apex634.tex'],cwd=dest,check=True)
print(dest/'Apex634.pdf')
