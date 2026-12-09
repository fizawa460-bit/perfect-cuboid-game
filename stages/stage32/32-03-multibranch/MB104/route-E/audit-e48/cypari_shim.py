import cypari, sys, runpy
class _P:
    def __init__(s): s._p=cypari.pari
    def __call__(s,*a): return s._p(*a)
    def __getattr__(s,n):
        if n=='allocatemem': return lambda *a: cypari.pari.allocatemem(4*10**9)
        return getattr(s._p,n)
import types
m=types.ModuleType('cypari2'); m.Pari=lambda: _P(); sys.modules['cypari2']=m
sys.argv=sys.argv[1:]
runpy.run_path(sys.argv[0],run_name='__main__')
