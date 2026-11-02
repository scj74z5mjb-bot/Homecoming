"""_textos780.py · las tablas de textos de 6u.3 (los que cambian) y 6u.5 (los nuevos), copiadas tal cual del spec. No es una prueba.
Lo usa c12-textos para exigir que el diccionario de la app diga EXACTAMENTE esto, y la maqueta (pruebas/v780/maqueta) para llenar su diccionario.
v7.89 · 6ac: bg_edit, bg_split_b, bg_color_t y bg_color_b cambiaron a propósito en la tabla 6ac.1 (el emoji de cada grupo); aquí van con el texto de 6ac.1."""

NUEVOS_ES = {
    'bg_title': 'Lo básico hasta tu día de pago',
    'bg_of': 'te quedan de {amount}',
    'bg_over_of': 'te pasaste de {amount}',
    'bg_hint': 'Lo que te queda en cada grupo. Tocá uno para anotar ahí.',
    'bg_over': 'te pasaste',
    'bg_edit': 'Cambiar montos, colores y emojis',   # v7.89 · 6ac.1 (antes «Cambiar montos y colores», 6u.5)
    'bg_log': 'Anotar en {group}',
    'bg_left_of': 'Te quedan {left} de {amount}',
    'bg_last': 'Lo último',
    'bg_all': 'Ver los {n} gastos',
    'bg_split_t': 'Cuánto va a cada grupo',
    'bg_split_b': 'Al mes. Tocá el círculo para cambiarlo.',   # v7.89 · 6ac.1 (antes «… Tocá el color …»)
    'bg_color_t': 'Color y emoji de {group}',   # v7.89 · 6ac.1 (antes «Color de {group}»)
    'bg_color_b': 'El emoji va junto al nombre. El color, en la barrita.',   # v7.89 · 6ac.1 (antes «Se ve en su cajita y en su barrita.»)
    'bg_none': 'sin monto',
    'bg_other': 'Otros',
    'bg_other_row': 'Otros, hasta tu día de pago',
    'bg_now': 'Hoy tenés {amount} de lo básico.',
    'bg_start': 'Repartí lo básico en grupos',
    'bg_more_row': 'Otros y lo que te pasaste',
    'bg_over_row': 'Lo que te pasaste',   # 6u.5 (3B, 29 oct)
    'bg_de': 'de {amount}',
    'g_casa': 'Casa',
    'g_familia': 'Familia y salud',
    'c_dorado': 'Dorado',
    'c_verde': 'Verde',
    'c_celeste': 'Celeste',
    'c_rosado': 'Rosado',
    'c_violeta': 'Violeta',
}
NUEVOS_EN = {
    'bg_title': 'Basics until payday',
    'bg_of': 'left out of {amount}',
    'bg_over_of': 'over your {amount}',
    'bg_hint': 'What you have left in each group. Tap one to log there.',
    'bg_over': 'over',
    'bg_edit': 'Change amounts, colors and emojis',   # v7.89 · 6ac.1 (antes «Change amounts and colors»)
    'bg_log': 'Log in {group}',
    'bg_left_of': '{left} left out of {amount}',
    'bg_last': 'Latest',
    'bg_all': 'See all {n} expenses',
    'bg_split_t': 'How much goes to each group',
    'bg_split_b': 'Per month. Tap the circle to change it.',   # v7.89 · 6ac.1 (antes «… Tap the color …»)
    'bg_color_t': '{group} color and emoji',   # v7.89 · 6ac.1 (antes «{group} color»)
    'bg_color_b': 'The emoji goes next to the name. The color, on the bar.',   # v7.89 · 6ac.1 (antes «It shows on its box and its bar.»)
    'bg_none': 'no amount',
    'bg_other': 'Other',
    'bg_other_row': 'Other until payday',
    'bg_now': 'Right now your basics are {amount}.',
    'bg_start': 'Split your basics into groups',
    'bg_more_row': 'Other and what you went over',
    'bg_over_row': 'What you went over',
    'bg_de': 'of {amount}',
    'g_casa': 'Home',
    'g_familia': 'Family and health',
    'c_dorado': 'Gold',
    'c_verde': 'Green',
    'c_celeste': 'Sky blue',
    'c_rosado': 'Pink',
    'c_violeta': 'Violet',
}
CAMBIAN_ES = {
    'pp_off_1': 'Repartí lo básico en grupos y mirá cuánto te queda en cada uno.',   # 6ad.5 (v7.87): antes «Anotá lo que gastás y mirá cuánto te queda en cada grupo.» (6u.3)
    'pp_ct_mn1_b': 'Es lo que te queda del mes para lo que no está en lo básico, menos lo que anotaste en «Otros» y lo que te pasaste. Tu ahorro de emergencia está en Progreso.',   # v7.83.1 · spec 6z.3 (tarjeta de Wilmer 31 oct 01:49:09Z): «está en Progreso.»
    'pf_a_hint': 'Si no elegís grupo, va a «Otros».',
}
CAMBIAN_EN = {
    'pp_off_1': "Split your basics into groups and see what's left in each.",   # 6ad.5 (v7.87): antes «Log what you spend and see what's left in each group.» (6u.3)
    'pp_ct_mn1_b': 'It is what is left of the month for what is not in your essentials, minus what you logged in Other and what you went over. Your emergency savings are in Progress.',   # v7.83.1 · spec 6z.3 (tarjeta de Wilmer 31 oct 01:49:09Z): «está en Progreso.»
    'pf_a_hint': "If you don't pick a group, it goes to Other.",
}
# 6ad.5 (v7.87, «anotar gratis»; regla 7): los otros textos que cambian y el nuevo, copiados tal cual de la tabla del spec. pp_off_1 está arriba, en CAMBIAN.
CAMBIAN_6AD_ES = {
    'pf_row': 'Presupuesto por grupo',                                        # antes «Anotá lo que gastás»
    'pp_off_price': 'US$4,99 al mes o US$29,99 al año. En la beta es gratis.',  # antes «Precio en colones: por definir»
    'pp_off_t': 'Presupuesto PRO',                                            # «(igual)»
}
CAMBIAN_6AD_EN = {
    'pf_row': 'Budget by group',
    'pp_off_price': 'US$4.99 a month or US$29.99 a year. Free during the beta.',
}
NUEVOS_6AD_ES = {'bg_all_row': 'Lo que anotaste'}
NUEVOS_6AD_EN = {'bg_all_row': 'What you logged'}
# 6u.3 · «Textos que salen (se borran en ES y EN): pp_s2a_n, pf_g_rec, «Sin grupo», y los de «Por semana» y «Esta semana»». Solo dos tienen clave en el spec.
# 6u.1, última línea de «Decidido» (1A, 29 oct 08:14:42Z): `bg_all_one` sale del diccionario, en ES y EN
SALEN_CLAVES = ['pp_s2a_n', 'pf_g_rec', 'bg_all_one']
# los otros se nombran por lo que dicen (ES y EN de la v7.70.4)
SALEN_FRASES_ES = ['Sin grupo', 'Esta semana', 'Por semana']
SALEN_FRASES_EN = ['No group', 'This week', 'Per week']
# «Ya existen y se usan igual»: Listo, Guardar, f_ess, pf_g_com, pf_g_pas, pf_g_gus (D1 da los nombres en español)
EXISTEN_ES = {'pf_g_com': 'Comida', 'pf_g_pas': 'Pasajes o gasolina', 'pf_g_gus': 'Gustitos', 'f_ess': 'Lo básico al mes'}
