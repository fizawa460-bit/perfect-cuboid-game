import sys, pickle, numpy as np
S = '/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0'
sys.path.insert(0, S + '/degree9-20261121')
_mp = None
class U(pickle.Unpickler):
    def find_class(self, mod, name):
        global _mp
        if mod == '__main__':
            if _mp is None:
                import importlib; _mp = importlib.import_module('mono_par')
            return getattr(_mp, name)
        return super().find_class(mod, name)
def load_ckpt(path, n):
    d = U(open(path, 'rb')).load()
    sols = d['sols'].array() if hasattr(d['sols'], 'array') else np.asarray(d['sols'])
    ys = np.asarray(d['ys']); out = []
    for u in sols:
        out.append((u[:n + 1], u[n + 1:2 * n + 2], np.concatenate([d['fixed'], u[2 * n + 2:]]), ys))
    return out
