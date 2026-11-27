#!/usr/bin/env python3
"""tarjetas_vepc.py - Carruseles, frases y portadas con la identidad VEPC (azul real, oro, plata).

Uso:
    python tarjetas_vepc.py carrusel.json
Sale una carpeta con PNG numerados (01.png, 02.png...). Formatos: "carrusel" 1080x1350 (Instagram/Facebook),
"historia" 1080x1920 (Stories/Reels/TikTok), "cuadrado" 1080x1080.
Tipos de lamina: portada, texto, lista, cita, cierre (ver ../ejemplos/carrusel.json).
Requisitos: pip install pillow numpy
"""
import json, os, sys, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
MARCA = os.path.normpath(os.path.join(AQUI, '..', '..', 'vepc-marca', 'assets'))
FUENTE = os.path.join(MARCA, 'fonts', 'Montserrat-VF.ttf')
ORO, ORO2, PLATA, AZUL0, AZUL1, BLANCO = (242, 183, 61), (255, 224, 140), (232, 238, 255), (2, 10, 52), (10, 62, 214), (255, 255, 255)
TAM = {'carrusel': (1080, 1350), 'historia': (1080, 1920), 'cuadrado': (1080, 1080)}

def asegurar_fuente():
    if os.path.exists(FUENTE): return
    os.makedirs(os.path.dirname(FUENTE), exist_ok=True)
    try: urllib.request.urlretrieve('https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf', FUENTE)
    except Exception as e: print('Aviso: sin Montserrat (', e, ')')
_fc = {}
def fuente(size, peso='Black'):
    if (size, peso) not in _fc:
        try: f = ImageFont.truetype(FUENTE, size); f.set_variation_by_name(peso)
        except Exception: f = ImageFont.load_default(size)
        _fc[(size, peso)] = f
    return _fc[(size, peso)]

def fondo(W, H):
    y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H * .4) / H) ** 2 * 1.3)
    k = np.clip(d / .8, 0, 1)[..., None]; im = Image.fromarray((np.array(AZUL1) * (1 - k) + np.array(AZUL0) * k).astype(np.uint8), 'RGB').convert('RGBA')
    S = int(max(W, H) * 1.3); L = Image.new('RGBA', (S, S), (0, 0, 0, 0)); dr = ImageDraw.Draw(L)
    for (r, w, a0, a1, c) in [(.46, 40, 200, 470, ORO), (.42, 18, 210, 440, ORO2), (.39, 34, 20, 290, PLATA)]:
        R = r * S; dr.arc([S / 2 - R, S / 2 - R, S / 2 + R, S / 2 + R], a0, a1, fill=c + (70,), width=w)
    L = Image.alpha_composite(L.filter(ImageFilter.GaussianBlur(16)), L)
    im.alpha_composite(L, (int(W / 2 - S / 2), int(H * .4 - S / 2))); return im

def partir(d, s, f, ancho):
    out = []
    for parrafo in s.split('\n'):
        cur = ''
        for w in parrafo.split():
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=f) <= ancho or not cur: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out

def bloque(d, x, y, s, size, color, peso='Black', ancho=900, centro=False, W=1080, interl=1.18, oro=()):
    f = fuente(size, peso)
    for ln in partir(d, s, f, ancho):
        col = ORO2 if any(w.strip('¿?¡!.,:;').lower() in oro for w in ln.split()) else color
        xx = (W - d.textlength(ln, font=f)) / 2 if centro else x
        d.text((xx, y), ln, font=f, fill=col); y += int(size * interl)
    return y

def logo(ruta, s):
    if not os.path.exists(ruta): return None
    lg = Image.open(ruta).convert('RGB'); m = Image.new('L', lg.size, 0)
    ImageDraw.Draw(m).ellipse([lg.width * .08, lg.height * .08, lg.width * .92, lg.height * .92], fill=255)
    lg.putalpha(m.filter(ImageFilter.GaussianBlur(lg.width // 20))); return lg.resize((s, s), Image.LANCZOS)

def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    ruta = os.path.abspath(sys.argv[1]); base = os.path.dirname(ruta); G = json.load(open(ruta, encoding='utf-8'))
    W, H = TAM.get(G.get('formato', 'carrusel'), TAM['carrusel']); asegurar_fuente()
    oro = {w.lower() for w in G.get('palabras_oro', [])}; firma = G.get('firma', '@arturoarellano · Vive el Poder del Cambio')
    salida = os.path.join(base, G.get('carpeta', os.path.splitext(os.path.basename(ruta))[0])); os.makedirs(salida, exist_ok=True)
    LG = os.path.join(MARCA, 'logo-vepc.jpg'); n = len(G['laminas'])
    for i, L in enumerate(G['laminas'], 1):
        im = fondo(W, H); d = ImageDraw.Draw(im); t = L['tipo']; M = 90
        if t == 'portada':
            y = H * .26
            if L.get('etiqueta'):
                f = fuente(34, 'Bold'); tw = d.textlength(L['etiqueta'], font=f)
                d.rounded_rectangle([M, y, M + tw + 56, y + 64], 32, outline=ORO + (255,), width=3); d.text((M + 28, y + 12), L['etiqueta'], font=f, fill=ORO2); y += 110
            y = bloque(d, M, y, L['titulo'], 104, BLANCO, ancho=W - 2 * M, oro=oro)
            if L.get('sub'): bloque(d, M, y + 30, L['sub'], 46, PLATA, 'SemiBold', ancho=W - 2 * M)
        elif t == 'texto':
            y = bloque(d, M, H * .2, L['titulo'], 76, ORO2, ancho=W - 2 * M)
            bloque(d, M, y + 40, L['cuerpo'], 46, BLANCO, 'SemiBold', ancho=W - 2 * M, interl=1.42, oro=oro)
        elif t == 'lista':
            y = bloque(d, M, H * .16, L['titulo'], 72, ORO2, ancho=W - 2 * M) + 40
            for j, it in enumerate(L['items'], 1):
                d.ellipse([M, y + 4, M + 64, y + 68], fill=ORO + (255,)); f = fuente(38)
                d.text((M + 32 - d.textlength(str(j), font=f) / 2, y + 12), str(j), font=f, fill=(40, 22, 0))
                y = bloque(d, M + 96, y + 6, it, 44, BLANCO, 'SemiBold', ancho=W - 2 * M - 96, interl=1.3, oro=oro) + 34
        elif t == 'cita':
            d.text((M, H * .18), '“', font=fuente(260), fill=ORO + (255,))
            y = bloque(d, M, H * .34, L['cita'], 70, BLANCO, 'ExtraBold', ancho=W - 2 * M, interl=1.25, oro=oro)
            if L.get('autor'): d.text((M, y + 30), '— ' + L['autor'], font=fuente(40, 'Bold'), fill=ORO2)
        elif t == 'cierre':
            lg = logo(LG, 380)
            if lg: im.alpha_composite(lg, (int(W / 2 - 190), int(H * .14)))
            y = bloque(d, M, H * .14 + 420, L.get('titulo', 'VIVE EL PODER DEL CAMBIO'), 56, BLANCO, 'ExtraBold', ancho=W - 2 * M, centro=True, W=W)
            if L.get('cta'):
                f = fuente(64); pw = d.textlength(L['cta'], font=f) + 120; px = (W - pw) / 2; y += 50
                d.rounded_rectangle([px, y, px + pw, y + 120], 60, fill=ORO + (255,), outline=BLANCO + (255,), width=5)
                d.text((px + 60, y + 22), L['cta'], font=f, fill=(40, 22, 0)); y += 170
            if L.get('sub'): bloque(d, M, y, L['sub'], 42, PLATA, 'SemiBold', ancho=W - 2 * M, centro=True, W=W)
        f = fuente(28, 'SemiBold'); d.text((M, H - 80), firma, font=f, fill=PLATA + (200,))
        if n > 1:
            s = f'{i}/{n}'; d.text((W - M - d.textlength(s, font=f), H - 80), s, font=f, fill=ORO2 + (230,))
        p = os.path.join(salida, f'{i:02d}.png'); im.convert('RGB').save(p); print('ok', p)

if __name__ == '__main__':
    main()
