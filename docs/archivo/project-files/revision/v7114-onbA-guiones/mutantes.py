# mutantes.py · copias de la app nueva con una línea cambiada (la de dropOnb), en <dir>/m_<nombre>/. No toca la app original.
# También arma dos arreglos candidatos para «la cola» (f_inicio: el tope es el saldo al empezar el mes; f_sincap: sin tope).
import os, shutil, sys
SRC = '/tmp/claude-0/wonb/app'; OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mut')
LINEA = "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,(S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got-paidGone(o.id))/o.o0))"
M = {
    'vieja':        "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,(S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*rem/left))",
    'sin_paidGone': "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,(S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got)/o.o0))",
    'con_left':     "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,(S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got-paidGone(o.id))/left))",
    'rem_sobre_o0': "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,(S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*rem/o.o0))",
    'siempre_round':"const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,(Math.round)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got-paidGone(o.id))/o.o0))",
    'floor':        "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,(S.cur&&S.cur!=='₡'?cents:Math.floor)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got-paidGone(o.id))/o.o0))",
    'sin_tope':     "const mn=o.minFix?Math.min(o.min,rem):((S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got-paidGone(o.id))/o.o0))",
    'sin_minFix':   "const mn=Math.min(rem,(S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got-paidGone(o.id))/o.o0))",
    'min_en_vez_m0':"const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,(S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.min||0)*Math.max(0,o.o0-got-paidGone(o.id))/o.o0))",
    'sin_max0':     "const mn=o.minFix?Math.min(o.min,rem):Math.min(rem,(S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*(o.o0-got-paidGone(o.id))/o.o0))",
    # arreglos candidatos para la cola (no son mutantes: se prueban contra su propia referencia)
    'f_inicio':     "const mn=o.minFix?Math.min(o.min,rem):Math.min(cents(rem+monthRegular(o).reduce((t,p)=>t+principalOf(p),advP(o,localISO().slice(0,7)))),(S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got-paidGone(o.id))/o.o0))",
    'f_inicio2':    "const ini=cents(rem+monthRegular(o).reduce((t,p)=>t+principalOf(p),advP(o,localISO().slice(0,7)))),mn=o.minFix?Math.min(o.min,ini):Math.min(ini,(S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got-paidGone(o.id))/o.o0))",
    'f_sincap2':    "const mn=o.minFix?o.min:((S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got-paidGone(o.id))/o.o0))",
    'f_sincap':     "const mn=o.minFix?Math.min(o.min,rem):((S.cur&&S.cur!=='₡'?cents:Math.round)(Math.max(0,o.m0||0)*Math.max(0,o.o0-got-paidGone(o.id))/o.o0))",
}
src = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()
assert src.count(LINEA) == 1, 'la línea no aparece una sola vez'
os.makedirs(OUT, exist_ok=True)
for k, v in [(k, v) for k, v in M.items() if not os.path.isdir(os.path.join(OUT, 'm_' + k)) or os.environ.get('TODAS')]:
    d = os.path.join(OUT, 'm_' + k)
    if not os.path.isdir(d): shutil.copytree(SRC, d)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(src.replace(LINEA, v))
    print(k, d)
