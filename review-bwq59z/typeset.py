"""Build the typeset review note locally with Pandoc and pdfLaTeX."""
import re
import subprocess
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
dest = Path(sys.argv[1] if len(sys.argv)>1 else 'typeset').resolve()
dest.mkdir(parents=True,exist_ok=True)
for fn, rel in [('directions','DIRECTIONS.md'),('geometry','GEOMETRY.md'),
                ('arithmetic','../PROOF.md'),('scope','SCOPE.md')]:
    data = (root/rel).read_text()
    if fn == 'arithmetic':
        data = '## 5. The arithmetic height lemma' + data.split('## 5. The arithmetic height lemma',1)[1]
        data = data.replace('This proves Lemma B once (3) is certified. Sections 2–4 and Lemma B give Theorem A.', 'This proves Lemma B once (3) is certified. The geometric implication in this revision is stated in Part II.')
    # Internal links in the online text refer to the accompanying source files.
    data = re.sub(r'\[([^\]\n]*)\]\((?!https?://|#)[^)]+\)', r'\1',data)
    data = re.sub(r'^\*\*Ivaj .*?\*\*\s*\n', '', data,flags=re.M)
    res = subprocess.run(['pandoc','-f','markdown+tex_math_dollars','-t','latex','--wrap=none'],
                         input=data,text=True,check=True,capture_output=True)
    tex = res.stdout
    if fn=='directions':
        tex = tex.replace('\\subsection{8. Avoiding','\\clearpage\n\\subsection{8. Avoiding')
    if fn=='arithmetic':
        tex=tex.replace('\\begin{longtable}', '\\clearpage\\begingroup\\footnotesize\\setlength{\\tabcolsep}{4pt}\n\\begin{longtable}').replace('\\end{longtable}', '\\end{longtable}\\endgroup')
    (dest/(fn+'.tex')).write_text(tex)
(dest/'Review634.tex').write_bytes((root/'Review634.tex').read_bytes())
for j in range(2):
    subprocess.run(['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error',
                    'Review634.tex'],cwd=dest,check=True)
print(dest/'Review634.pdf')
