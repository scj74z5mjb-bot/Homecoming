"""Carga las funciones de referencia de mathcheck.py (cents, rank, rank_x, due_min, sim, split) sin correr su main."""
import math, os
K='<trabajo>/k29/wt/pruebas/mathcheck.py'
src=open(K,encoding='utf-8').read()
a=src.index('def cents('); b=src.index('random.seed(7); cases=[]')
NS={'math':math}
exec(src[a:b],NS)
cents=NS['cents']; sim=NS['sim']; due_min=NS['due_min']; rank=NS['rank']; split=NS['split']
