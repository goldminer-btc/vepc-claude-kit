#!/usr/bin/env python3
"""tarjetas_vepc.py - Carruseles y piezas con el diseño oficial VEPC
(azul marino, amarillo #E9CA00, Poppins, logo arriba a la izquierda, contador y "Desliza ->").

Uso:
    python tarjetas_vepc.py carrusel.json
Sale una carpeta con PNG numerados. Formatos: "cuadrado" 1080x1080 (por defecto, como los carruseles VEPC),
"vertical" 1080x1350, "historia" 1080x1920.
En cualquier texto, lo que va entre *asteriscos* sale en amarillo.
Tipos de lámina: portada, lista, texto, tarjetas, cintas, cita, foto, cierre (ver ../ejemplos/carrusel.json).
Requisitos: pip install pillow
"""
import json, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
MARCA = os.path.normpath(os.path.join(AQUI, '..', '..', 'vepc-marca', 'assets'))
FDIR = os.path.join(MARCA, 'fonts')
MARINO, MARINO2, AMARILLO, BLANCO, GRIS, LINEA = (37, 51, 104), (24, 36, 74), (233, 202, 0), (255, 255, 255), (214, 220, 236), (255, 255, 255, 26)
CINTAS = [('Blanca', (245, 245, 245)), ('Amarilla', (246, 214, 74)), ('Naranja', (240, 140, 50)), ('Verde', (76, 160, 90)),
          ('Azul', (52, 110, 200)), ('Marrón', (125, 80, 50)), ('Negra', (18, 18, 18))]
TAM = {'cuadrado': (1080, 1080), 'vertical': (1080, 1350), 'historia': (1080, 1920), 'carrusel': (1080, 1080)}
PESOS = {'Regular': 'Poppins-Regular.ttf', 'Medium': 'Poppins-Medium.ttf', 'SemiBold': 'Poppins-SemiBold.ttf', 'Bold': 'Poppins-Bold.ttf',
         'ExtraBold': 'Poppins-ExtraBold.ttf', 'Italic': 'Poppins-MediumItalic.ttf'}

def asegurar_fuentes():
    os.makedirs(FDIR, exist_ok=True)
    for f in PESOS.values():
        p = os.path.join(FDIR, f)
        if not os.path.exists(p):
            try: urllib.request.urlretrieve('https://github.com/google/fonts/raw/main/ofl/poppins/' + f, p)
            except Exception as e: print('Aviso: no pude descargar', f, e)
_fc = {}
def fuente(size, peso='Bold'):
    if (size, peso) not in _fc:
        try: _fc[(size, peso)] = ImageFont.truetype(os.path.join(FDIR, PESOS[peso]), size)
        except Exception: _fc[(size, peso)] = ImageFont.load_default(size)
    return _fc[(size, peso)]

def tokens(s):   # "hola *mundo bonito*:" -> [(texto, amarillo, pegado_al_anterior)]; respeta saltos de línea
    out, amar = [], False
    for parrafo in s.split('\n'):
        for w in parrafo.split(' '):
            if not w: continue
            partes = w.split('*')
            for j, seg in enumerate(partes):
                if j > 0: amar = not amar
                if seg: out.append((seg, amar, any(partes[:j])))
        out.append(('\n', False, False))
    return out[:-1]

def rico(d, x, y, s, size, peso='Bold', color=BLANCO, ancho=920, interl=1.25, centro=False, W=1080, acento=AMARILLO):
    f = fuente(size, peso); sp = d.textlength(' ', font=f); lineas, cur, cw = [], [], 0
    for w, a, pegado in tokens(s):
        if w == '\n': lineas.append(cur); cur, cw = [], 0; continue
        wl = d.textlength(w, font=f); gap = 0 if (pegado or not cur) else sp
        if cur and not pegado and cw + gap + wl > ancho: lineas.append(cur); cur, cw, gap = [], 0, 0
        cw += gap + wl; cur.append((w, a, wl, gap))
    lineas.append(cur)
    for ln in lineas:
        tot = sum(t[2] + t[3] for t in ln); xx = (W - tot) / 2 if centro else x
        for w, a, wl, gap in ln:
            xx += gap; d.text((xx, y), w, font=f, fill=acento if a else color); xx += wl
        y += int(size * interl)
    return y

def fondo(W, H):
    col = Image.new('RGBA', (1, H)); px = col.load()
    for yy in range(H):
        k = yy / H * .35; px[0, yy] = tuple(int(MARINO[i] * (1 - k) + MARINO2[i] * k) for i in range(3)) + (255,)
    im = col.resize((W, H))
    capa = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    for (cx, cy, r) in [(W * 1.02, H * .08, W * .42), (W * .9, H * 1.0, W * .36), (-W * .05, H * .7, W * .22)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=LINEA, width=3)
    im.alpha_composite(capa); return im

def logo(s):
    p = os.path.join(MARCA, 'logo-vepc.jpg')
    if not os.path.exists(p): return None
    lg = Image.open(p).convert('RGB'); m = Image.new('L', lg.size, 0)
    ImageDraw.Draw(m).ellipse([lg.width * .1, lg.height * .1, lg.width * .9, lg.height * .9], fill=255)
    lg.putalpha(m.filter(ImageFilter.GaussianBlur(lg.width // 40))); return lg.resize((s, s), Image.LANCZOS)

def circulo_foto(ruta, s):
    ph = Image.open(ruta).convert('RGB'); c = min(ph.size); ph = ph.crop(((ph.width - c) // 2, 0, (ph.width - c) // 2 + c, c)).resize((s, s), Image.LANCZOS)
    m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).ellipse([0, 0, s - 1, s - 1], fill=255); ph.putalpha(m)
    out = Image.new('RGBA', (s + 24, s + 24), (0, 0, 0, 0)); ImageDraw.Draw(out).ellipse([0, 0, s + 23, s + 23], fill=AMARILLO + (255,))
    out.alpha_composite(ph, (12, 12)); return out

def check(d, x, y, s=30):
    d.line([(x, y + s * .55), (x + s * .38, y + s * .9), (x + s, y + s * .1)], fill=AMARILLO, width=6, joint='curve')

def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    ruta = os.path.abspath(sys.argv[1]); base = os.path.dirname(ruta); G = json.load(open(ruta, encoding='utf-8'))
    W, H = TAM.get(G.get('formato', 'cuadrado'), TAM['cuadrado']); asegurar_fuentes()
    salida = os.path.join(base, G.get('carpeta', os.path.splitext(os.path.basename(ruta))[0])); os.makedirs(salida, exist_ok=True)
    n = len(G['laminas']); LG = logo(70); M = 80; AN = W - 2 * M; url = G.get('web', 'viveelpoderdelcambio.lovable.app')
    def ruta_rel(p): return p if os.path.isabs(p) else os.path.join(base, p)
    for i, L in enumerate(G['laminas'], 1):
        im = fondo(W, H); d = ImageDraw.Draw(im); t = L['tipo']; top = int(H * .2) if H > W else 200
        if LG: im.alpha_composite(LG, (M - 10, 60))
        if i == 1 and G.get('marca_portada', True): d.text((M + 76, 82), 'VIVE EL PODER DEL CAMBIO', font=fuente(20, 'SemiBold'), fill=GRIS)
        if n > 1:
            s = f'{i:02d}/{n:02d}'; f = fuente(22, 'Medium'); d.text((W - M - d.textlength(s, font=f), 82), s, font=f, fill=AMARILLO)
        if t == 'portada':
            lg2 = logo(170) if L.get('logo_grande', True) else None
            if lg2: im.alpha_composite(lg2, (M - 14, 170))
            y = 390 if H <= W else H * .3
            y = rico(d, M, y, L['titulo'], 76, 'ExtraBold', ancho=AN, interl=1.12)
            if L.get('sub'): rico(d, M, y + 26, L['sub'], 32, 'Regular', GRIS, ancho=AN)
        elif t == 'lista':
            y = rico(d, M, top, L['titulo'], 58, 'Bold', ancho=AN, interl=1.15) + 40
            for it in L['items']:
                check(d, M, y + 6); y = rico(d, M + 56, y, it, 32, 'Regular', ancho=AN - 56, interl=1.35) + 18
            if L.get('remate'): rico(d, M, y + 30, L['remate'], 36, 'Bold', AMARILLO, ancho=AN, interl=1.3)
        elif t == 'texto':
            y = rico(d, M, H * .3 if H <= W else H * .3, L['titulo'], 64, 'Bold', ancho=AN, interl=1.15)
            rico(d, M, y + 34, L['cuerpo'], 32, 'Regular', GRIS, ancho=AN, interl=1.5)
        elif t == 'tarjetas':
            y = rico(d, M, top, L['titulo'], 58, 'Bold', ancho=AN, interl=1.15)
            if L.get('cuerpo'): y = rico(d, M, y + 20, L['cuerpo'], 30, 'Regular', GRIS, ancho=AN, interl=1.45)
            k = len(L['items']); gap = 24; bw = (AN - gap * (k - 1)) / k; y += 50; bh = 260
            for j, it in enumerate(L['items']):
                x0 = M + j * (bw + gap); d.rectangle([x0, y, x0 + bw, y + bh], fill=(46, 61, 118), outline=(96, 110, 158), width=2)
                rico(d, x0, y + 90, it, 28, 'SemiBold', ancho=bw - 30, centro=True, W=int(2 * x0 + bw), interl=1.3)
        elif t == 'cintas':
            y = rico(d, M, top, L.get('titulo', 'Avanza como en artes marciales: *por cintas*'), 58, 'Bold', ancho=AN, interl=1.15) + 40
            for j, (nom, col) in enumerate(CINTAS):
                w = AN * (.62 + j * .045); d.rectangle([M, y, M + w, y + 44], fill=col, outline=(255, 255, 255, 90) if nom == 'Negra' else None, width=2)
                d.text((M + w + 18, y + 6), nom, font=fuente(24, 'Bold' if nom == 'Negra' else 'Regular'), fill=AMARILLO if nom == 'Negra' else GRIS); y += 62
            if L.get('cuerpo'): rico(d, M, y + 24, L['cuerpo'], 28, 'Regular', GRIS, ancho=AN, interl=1.45)
        elif t == 'cita':
            y = rico(d, M, top, L.get('titulo', ''), 56, 'Bold', ancho=AN, interl=1.15) if L.get('titulo') else top
            d.text((M, y + 10), '”', font=fuente(150, 'ExtraBold'), fill=AMARILLO)
            y = rico(d, M, y + 150, L['cita'], 40, 'Italic', ancho=AN, interl=1.4)
            if L.get('autor'): d.text((M, y + 26), '— ' + L['autor'], font=fuente(26, 'Medium'), fill=AMARILLO)
        elif t == 'foto':
            s = 380; fy = int(H / 2 - s / 2)
            if L.get('imagen') and os.path.exists(ruta_rel(L['imagen'])): im.alpha_composite(circulo_foto(ruta_rel(L['imagen']), s), (M - 12, fy - 12))
            else: d.ellipse([M - 12, fy - 12, M + s + 12, fy + s + 12], outline=AMARILLO, width=12)
            x2 = M + s + 60; y = rico(d, x2, H * .3, L['titulo'], 52, 'Bold', ancho=W - x2 - M, interl=1.15)
            rico(d, x2, y + 24, L.get('cuerpo', ''), 26, 'Regular', GRIS, ancho=W - x2 - M, interl=1.5)
        elif t == 'cierre':
            lg3 = logo(200)
            if lg3: im.alpha_composite(lg3, (int(W / 2 - 100), int(H * .2)))
            y = rico(d, M, H * .2 + 230, L.get('titulo', 'Tu Próximo Paso'), 64, 'Bold', centro=True, W=W, ancho=AN)
            if L.get('cuerpo'): y = rico(d, M, y + 16, L['cuerpo'], 30, 'Regular', GRIS, centro=True, W=W, ancho=AN - 120, interl=1.45)
            if L.get('boton'):
                f = fuente(28, 'Bold'); bw = d.textlength(L['boton'], font=f) + 100; bx = (W - bw) / 2; y += 40
                sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle([bx, y + 10, bx + bw, y + 100], fill=(0, 0, 0, 120))
                im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(im)
                d.rectangle([bx, y, bx + bw, y + 92], fill=AMARILLO); d.text((bx + 50, y + 26), L['boton'], font=f, fill=MARINO2); y += 130
            fs = fuente(24, 'Regular'); d.text(((W - d.textlength(url, font=fs)) / 2, y + 10), url, font=fs, fill=GRIS)
        if i < n and t != 'cierre':
            f = fuente(22, 'Medium'); s = 'Desliza'; ax = W - M - 34; d.text((ax - 12 - d.textlength(s, font=f), H - 90), s, font=f, fill=AMARILLO)
            ay = H - 74; d.line([(ax, ay), (ax + 32, ay)], fill=AMARILLO, width=3); d.line([(ax + 22, ay - 8), (ax + 32, ay), (ax + 22, ay + 8)], fill=AMARILLO, width=3)
        p = os.path.join(salida, f'{i:02d}.png'); im.convert('RGB').save(p); print('ok', p)

if __name__ == '__main__':
    main()
