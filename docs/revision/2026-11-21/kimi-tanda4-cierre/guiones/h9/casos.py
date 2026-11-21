import json, sys, importlib.util, os
S=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('regla',os.path.join(S,'regla.py')); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
def fmt(cur,n): return f"{cur}{n:,}"
kimi=[('crc_impar','₡',1000010,'10'),('crc_cuarto','₡',1450000,'12,125'),('crc_impar_2','₡',1000030,'10'),('crc_exacto','₡',1450000,'12,5'),
      ('usd_medio','$',1010,'10'),('usd_chico','$',500,'1'),('crc_par_tras_redondeo','₡',500050,'3')]
mios=[('m_crc_frac04','₡',1000004,'10'),('m_crc_centimos','₡',450000.5,'3'),('m_usd_centavos','$',1000.12,'10'),('m_usd_medio2','$',1005,'10'),
      ('m_usd_cero','$',20,'1'),('m_usd_15','$',30,'5'),('m_usd_coma','$',20,'7,5'),('m_usd_medio_dolar','$',50,'1'),
      ('m_crc_cuarto_mas1','₡',1450001,'12,125'),('m_crc_min','₡',10000,'1'),('m_crc_min1','₡',10001,'1'),('m_crc_tercios','₡',333333,'33,333'),
      ('m_crc_tope','₡',50000000,'100'),('m_crc_casi_tope','₡',49999999.99,'99,99'),('m_crc_muchos_dec','₡',987654.32,'12.3456789'),
      ('m_crc_pct_espacio','₡',1000010,'10 %'),('m_usd_tope','$',100000,'99.999'),('m_crc_049','₡',1000049,'1')]
out=[]
for grupo,L in (('kimi',kimi),('mio',mios)):
    for nom,cur,sal,pct in L:
        amt=R.amt_de(sal,pct); D,p,v=R.mia(amt)
        out.append(dict(grupo=grupo,nom=nom,cur=cur,sal=sal,pct=pct,amt=amt,mas=fmt(cur,D),plan=fmt(cur,p),vos=fmt(cur,v)))
json.dump(out,open(os.path.join(S,'casos.json'),'w'),ensure_ascii=False,indent=0)
for o in out: print(o['grupo'],o['nom'],o['amt'],o['mas'],o['plan'],o['vos'])
