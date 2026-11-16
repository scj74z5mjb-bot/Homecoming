"""Control: el modelo de ics.py tiene que marcar como malas una regla sin el último día del mes y un DTSTART corrido un mes."""
import datetime as dt, calendar
src = open('/tmp/claude-0/p059/c/ics.py').read().split('RELOJES')[0].split('from _comun import deuda, estado')[1]
exec(src)
hoy = dt.date(2026, 11, 2)
print('regla buena da igual:', occ_rule('FREQ=MONTHLY;BYMONTHDAY=28,29,30,31;BYSETPOS=-1', dt.date(2026, 11, 30), 5) == esperado(hoy, 31, 5))
print('regla sin fin de mes da distinto:', occ_rule('FREQ=MONTHLY;BYMONTHDAY=31', dt.date(2026, 12, 31), 5) != esperado(hoy, 31, 5))
print('inicio corrido da distinto:', occ_rule('FREQ=MONTHLY;BYMONTHDAY=15', dt.date(2026, 12, 15), 5) != esperado(hoy, 15, 5))
