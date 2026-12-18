"""sub-cap.md table: refined cap forcing g(c) + dirty caps free, C'' row (disk start), various G models; c scanned."""
import cap_chain as K
W = dict(T1=17.0, T2=19.0)
def best_c(model, cs=(1.5, 1.6, 1.7, 1.8, 1.8936, 2.0, 2.1)):
    res = []
    for c in cs:
        ch = K.CapChain(c=c, model=model); b, T = ch.bound(start='disk', **W); res.append((b, c, T))
    return min(res)
print("Y only:", K.CapChain().bound(start='disk', **W))
for model in ['rig', ('tree', 0.5, 2), ('tree', 0.53, 2), ('tree', 0.55, 2), ('tree', 0.5713, 2), ('tree', 0.5713, 4),
              ('tree', 0.6143, 2), ('tree', 0.7, 2), ('tree', 1.0, 2), 'ann']:
    b, c, T = best_c(model)
    print("%-22s best c=%.4f  C'' %.3f (T*=%.2f)" % (str(model), c, b, T), flush=True)
