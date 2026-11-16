# arreglos_f.py · arma los arreglos candidatos sobre 98e321b6 en mut2/ (no toca la app original):
#   m_f3 = m_f2_inicio (línea 1: el tope es el saldo de inicio de mes; lo arma mutantes2.py) + línea 3 («Me cayó plata extra» con pre:1 antes de armar el plan)
#   m_f4 = m_f3 + con el plan sin armar, L cuenta todo lo pagado a ella (sin marcar los pagos) — descartado: el pago salta al armar el plan (armar.py)
#   m_f5 = m_f3 + línea 2: con el plan sin armar, todo pago a ella queda con pre:1 (se guarda) — el recomendado
# Uso: python3 mutantes2.py && python3 arreglos_f.py
import os, shutil
AQUI = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(AQUI, 'mut2')
def arma(de, a, viejo, nuevo):
    s = open(os.path.join(M, de, 'index.html'), encoding='utf-8').read()
    assert s.count(viejo) == 1, (a, 'el texto no aparece una sola vez')
    d = os.path.join(M, a)
    if not os.path.isdir(d): shutil.copytree(os.path.join(M, de), d)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(s.replace(viejo, nuevo)); print(a)
arma('m_f2_inicio', 'm_f3', "extra:true,...(gid?{grp:gid}:{})", "extra:true,...(isOnbDebt(x.d)&&needsPlan()?{pre:1}:{}),...(gid?{grp:gid}:{})")
arma('m_f3', 'm_f4', "(S.payments||[]).filter(p=>p&&p.debt===o.id&&p.pre).reduce((a,p)=>a+principalOf(p),0)",
     "(S.payments||[]).filter(p=>p&&p.debt===o.id&&(p.pre||needsPlan())).reduce((a,p)=>a+principalOf(p),0)")
arma('m_f3', 'm_f5', "const O=S.debts.filter(isOnbDebt);if(!O.length||",
     "const O=S.debts.filter(isOnbDebt);if(needsPlan())(S.payments||[]).forEach(p=>{if(p&&O.some(o=>o.id===p.debt)&&!p.pre){p.pre=1;ch=true;}});if(!O.length||")
