# Uso: python3 piezas.py archivo.pdf PAGINA            -> lamina.png con cada trozo numerado
#      python3 piezas.py archivo.pdf PAGINA clave "11,12;13,14;17"  -> pz/clave0.webp... y la fila para Z
# Requiere: pip install pikepdf pymupdf opencv-python-headless ; ImageMagick con webp
import pikepdf, fitz, io, sys, os, subprocess, json, numpy as np, cv2
INICIO = .4253  # fracción del ancho donde termina el panel de color y empieza el mockup
STATE = set('gs cs CS sc SC scn SCN g G rg RG k K w J j M d ri i Tc Tw Tz TL Tf Tr Ts cm'.split())
FIN = set('Q f F f* S s B B* b b* n Do ET sh INLINE'.split())
pdf = pikepdf.open(sys.argv[1]); p = int(sys.argv[2])
def trozos(pg):
    out, cur, dep = [], [], 0
    for o in pikepdf.parse_content_stream(pg):
        n = str(o.operator)
        if n in ('BDC', 'BMC', 'EMC', 'DP', 'MP'): continue
        cur.append(o); dep += (n == 'q') - (n == 'Q')
        if dep == 0 and n in FIN: out.append(cur); cur = []
    return out
def dibuja(cs, sel, dpi):  # solo los trozos sel, sobre fondo transparente
    ops = []
    for i in range(max(sel) + 1):
        if i in sel: ops += cs[i]; continue
        d = 0
        for o in cs[i]:
            n = str(o.operator)
            if n == 'q': d += 1
            elif n == 'Q': d -= 1
            elif d == 0 and n in STATE: ops.append(o)
    q = pikepdf.new(); q.pages.append(pdf.pages[p-1]); pg = q.pages[0]
    pg.Contents = q.make_stream(pikepdf.unparse_content_stream(ops))
    if '/Group' in pg: del pg['/Group']
    b = io.BytesIO(); q.save(b)
    x = fitz.open('pdf', b.getvalue())[0].get_pixmap(dpi=dpi, alpha=True)
    a = np.frombuffer(x.samples, np.uint8).reshape(x.h, x.w, 4)
    A = a[..., 3:].astype(np.float32)
    rgb = np.where(A > 0, a[..., :3] * 255. / np.maximum(A, 1), 0).clip(0, 255).astype(np.uint8)
    return np.dstack([rgb[..., ::-1], a[..., 3]])
cs = trozos(pdf.pages[p-1])
if len(sys.argv) < 5:
    T = []
    for i in range(len(cs)):
        a = dibuja(cs, {i}, 50); f = a[..., 3:] / 255.
        if not (a[..., 3] > 12).any(): continue
        im = (a[..., :3] * f + np.array([200, 170, 140]) * (1 - f)).astype(np.uint8)
        cv2.putText(im, str(i), (6, 24), 0, .8, (0, 0, 255), 2); T.append(im)
    while len(T) % 5: T.append(np.full_like(T[0], 255))
    cv2.imwrite('lamina.png', np.vstack([np.hstack(T[k:k+5]) for k in range(0, len(T), 5)]))
else:
    k = sys.argv[3]; os.makedirs('pz', exist_ok=True); fila = []
    for j, g in enumerate(sys.argv[4].split(';')):
        a = dibuja(cs, {int(v) for v in g.split(',')}, 170).copy(); H, W = a.shape[:2]
        a[-4:] = 0; a[:2] = 0; x0 = W * INICIO
        a[:, :int(x0)] = 0
        n, lab, st, _ = cv2.connectedComponentsWithStats((a[..., 3] > 6).astype(np.uint8)); mayor = st[1:, 4].max()
        for q in range(1, n):  # quita rayitas sueltas que agrandan la pieza
            w, h, area = st[q, 2], st[q, 3], st[q, 4]
            if area < .03*mayor and (min(w, h) <= 8 or max(w, h)/min(w, h) > 12 or area < .002*mayor): a[lab == q] = 0
        ys, xs = np.where(a[..., 3] > 6); X0, X1, Y0, Y1 = max(xs.min(), int(x0)), xs.max()+1, ys.min(), ys.max()+1
        c = a[Y0:Y1, X0:X1]; cv2.imwrite('_t.png', c)
        subprocess.run(['convert', '_t.png', '-define', 'webp:alpha-quality=85', '-quality', '84', f'pz/{k}{j}.webp'], check=True)
        fila.append([round(float(X0-x0)/(W-x0)*100, 2), round(float(Y0)/H*100, 2), round(float(X1-X0)/(W-x0)*100, 2), int(X1-X0), int(Y1-Y0), 0])
    os.remove('_t.png'); print(f'{k}:{json.dumps(fila)},  // cambia el último número por el renglón de la lista')
