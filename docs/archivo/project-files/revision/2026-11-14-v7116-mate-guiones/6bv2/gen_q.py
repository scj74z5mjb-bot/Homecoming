# Saca estados del generador de rev761/ronda5/quitadas_azar.py sin cambiarlo (ast: solo r0, NOMBRES y generar) y los guarda con el formato de C.estado
import ast, json, random, sys, os
R5 = '<revisor>/v116/tree/pruebas/rev761/ronda5'
sys.path.insert(0, R5); import modelo as M
sys.path.insert(0, '<revisor>/v116/tree/pruebas/v7116'); import _c116 as C
src = open(os.path.join(R5, 'quitadas_azar.py'), encoding='utf-8').read(); tree = ast.parse(src)
keep = [n for n in tree.body if (isinstance(n, ast.FunctionDef) and n.name in ('r0', 'generar')) or (isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'NOMBRES' for t in n.targets))]
ns = {'M': M, 'D': __import__('decimal').Decimal, 'random': random}
exec(compile(ast.Module(body=keep, type_ignores=[]), 'gen', 'exec'), ns)
def estados(semilla, n, solo=None):
    rng = random.Random(semilla); out = {}
    for k in range(n):
        c = ns['generar'](rng)
        if solo is None or k in solo:
            out[f's{semilla}_{k}'] = c
    return out
def a_estado(c):
    return C.estado(c['hoy'], c['ps'], budget=c['bud'], method=c['met'], salary=900000, essentials=400000, payday=30)
if __name__ == '__main__':
    pedidos = json.loads(sys.argv[1]); sal = sys.argv[2]
    todo = {}
    for s, (n, solo) in pedidos.items():
        for k, c in estados(int(s), n, set(solo) if solo else None).items():
            todo[k] = a_estado(c)
    json.dump(todo, open(sal, 'w'), ensure_ascii=False, indent=1); print(len(todo), list(todo)[:10])
