"""Lector propio del .ics (Revisión, 12 nov): junta TODOS los avisos de una deuda (el de siempre con RRULE y los aparte de un mes, sin RRULE).
Reemplaza K.leer_ics en mis guiones de la vuelta C1, para no depender de la versión que Fable puso al día."""
import re
def leer_ics(ics, id='t'):
    plano = re.sub(r'\r\n[ \t]', '', ics or '')
    meses, starts, n_ev = [], [], 0
    for ev in plano.split('BEGIN:VEVENT')[1:]:
        if not re.search(r'UID:homecoming-' + re.escape(id) + r'(-\d{6})?@', ev):
            continue
        n_ev += 1
        ds = re.search(r'DTSTART:(\d{4})(\d{2})(\d{2})', ev)
        rr = re.search(r'RRULE:([^\r\n]*)', ev)
        y, m = int(ds.group(1)), int(ds.group(2))
        n = int(re.search(r'COUNT=(\d+)', rr.group(1)).group(1)) if rr and 'COUNT=' in rr.group(1) else (None if rr else 1)
        starts.append(''.join(ds.groups()))
        meses += [f'{y + (m - 1 + i) // 12}-{(m - 1 + i) % 12 + 1:02d}' for i in range(n or 0)]
    if not n_ev:
        return None
    return {'dtstart': min(starts), 'count': len(meses), 'meses': sorted(meses), 'avisos': n_ev}
