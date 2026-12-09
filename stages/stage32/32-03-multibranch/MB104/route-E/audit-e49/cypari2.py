from cypari import pari as _p
class _W:
    def __getattr__(self,name):
        try: return getattr(_p,name)
        except AttributeError:
            return lambda x,*a,**k: getattr(_p(x),name)(*a,**k)
    def __call__(self,*a): return _p(*a)
_w=_W()
def Pari(): return _w
