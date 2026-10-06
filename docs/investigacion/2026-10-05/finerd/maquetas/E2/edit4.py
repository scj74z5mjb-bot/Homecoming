import sys
P='/tmp/claude-0/-home-user-Homecoming/8abb48eb-2946-53e9-a508-ca3b46e3a957/scratchpad/maq-E2/app/index.html'
s=open(P,encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    if n!=1: sys.exit(f'ERROR {n} veces: {old[:80]!r}')
    s=s.replace(old,new)
rep('''<section id="fundCard"><div class="lsec">${t('eb_fund')}</div><div class="lst">''','''<section id="fundCard"><div class="lst" style="margin-top:22px">''')
rep('''${t('due_day',{day:ordDay(d.due)})} · ${t('per_mo_amt',{amount:money(mo)})}`''','''${t('due_day',{day:ordDay(d.due)})} · <span class="nw">${t('per_mo_amt',{amount:money(mo)})}</span>`''')
rep('.lstv .add{margin-top:12px}','.lstv .add{margin-top:12px}.lt .nw{white-space:nowrap}')
open(P,'w',encoding='utf-8').write(s); print('ok')
