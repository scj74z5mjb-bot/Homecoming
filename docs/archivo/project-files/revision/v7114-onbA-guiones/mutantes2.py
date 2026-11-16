# mutantes2.py · mutantes de una línea sobre la versión 98e321b6 (dropOnb con L = o0 − lo pagado con pre:1), en mut2/m_<nombre>/, y dos arreglos candidatos de «la cola».
# No toca la app original (/tmp/claude-0/wonb/app); copia la carpeta y cambia solo esa línea.
import os, shutil, sys
SRC = '/tmp/claude-0/wonb/app'; OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mut2')
R = "(S.cur&&S.cur!=='₡'?cents:Math.round)"
LPRE = "o.o0-(S.payments||[]).filter(p=>p&&p.debt===o.id&&p.pre).reduce((a,p)=>a+principalOf(p),0)"
F = lambda R=R, num="Math.max(0,o.m0||0)*Math.max(0,L0-got-paidGone(o.id))/L0", L=LPRE: f"{R}((L0=>({num}))({L}))"
LINEA = "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + F() + ")"
INI = "cents(rem+monthRegular(o).reduce((t,p)=>t+principalOf(p),advP(o,localISO().slice(0,7))))"
M = {
    'sin_pre':       "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + F(L="o.o0") + ")",
    'vieja':         "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + R + "(Math.max(0,o.m0||0)*rem/left))",
    'pre_total':     "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + F(L="o.o0-(S.payments||[]).filter(p=>p&&p.debt===o.id&&p.pre).reduce((a,p)=>a+p.total,0)") + ")",
    'pre_todos':     "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + F(L="o.o0-(S.payments||[]).filter(p=>p&&p.debt===o.id).reduce((a,p)=>a+principalOf(p),0)") + ")",
    'pre_y_extra':   "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + F(L="o.o0-(S.payments||[]).filter(p=>p&&p.debt===o.id&&(p.pre||p.extra)).reduce((a,p)=>a+principalOf(p),0)") + ")",
    'den_o0':        "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + F(num="Math.max(0,o.m0||0)*Math.max(0,L0-got-paidGone(o.id))/o.o0") + ")",
    'sin_paidGone':  "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + F(num="Math.max(0,o.m0||0)*Math.max(0,L0-got)/L0") + ")",
    'sin_tope':      "const mn=o.minFix?Math.min(o.min,rem):(" + F() + ")",
    'sin_minFix':    "const mn=Math.min(rem," + F() + ")",
    'siempre_round': "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + F(R="(Math.round)") + ")",
    'floor':         "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + F(R="(S.cur&&S.cur!=='₡'?cents:Math.floor)") + ")",
    'min_en_vez_m0': "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem," + F(num="Math.max(0,o.min||0)*Math.max(0,L0-got-paidGone(o.id))/L0") + ")",
    # arreglos candidatos de «la cola» (se prueban contra su propia referencia)
    'f2_inicio':     "const ini=" + INI + ",mn=o.minFix?Math.min(o.min,ini):Math.min(ini," + F() + ")",
    'f2_sincap':     "const mn=o.minFix?o.min:(" + F() + ")",
}
src = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()
assert src.count(LINEA) == 1, 'la línea no aparece una sola vez'
os.makedirs(OUT, exist_ok=True)
for k, v in M.items():
    d = os.path.join(OUT, 'm_' + k)
    if not os.path.isdir(d): shutil.copytree(SRC, d)
    out = src.replace(LINEA, v); assert out != src
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)
    print(k)
