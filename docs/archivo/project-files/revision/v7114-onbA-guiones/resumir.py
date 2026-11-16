# resumir.py · una línea por corrida del barrido (outm/*.json y out_*.json)
import json, sys, glob, os
for f in sorted(sys.argv[1:] or glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outm', '*.json'))):
    try:
        d = json.loads(open(f).read().strip().splitlines()[-1])
    except Exception:
        print(os.path.basename(f).ljust(30), '(en curso o vacío)'); continue
    print(os.path.basename(f).ljust(30), 'fórmula', d['formula'].ljust(9), 'estados', d['n'], '| C1', d['c1_bad'], '| C2', d['c2_bad'], '| C3', d['c3_bad'],
          '| M', d['m_bad'], '(pagando la onb', d['m_bad_onb'], '; con el plan sin armar', d.get('m_bad_onb_pre', 0), '; con el plan armado', d.get('m_bad_onb_plan', 0), '; pagos a la onb en la cola', d['con_cola'], ') | U', d['u_bad'], '| pagos', d['pagos'], '| errores', len(d['errs']))
