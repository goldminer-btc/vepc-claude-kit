#!/usr/bin/env python3
"""video_vepc.py - Video vertical 9:16 (1080x1920) con la identidad VEPC a partir de un guion JSON.

Uso:
    python video_vepc.py guion.json                 # genera el video
    python video_vepc.py guion.json --prueba        # solo una hoja de cuadros (rapido) para revisar
Requisitos: pip install pillow numpy edge-tts   +   ffmpeg en el PATH.
Escenas: titulo, frase, respira, clip, cierre (ver ../ejemplos/*.json y SKILL.md).
"""
import asyncio, json, math, os, random, subprocess, sys, urllib.request, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
MARCA = os.path.normpath(os.path.join(AQUI, '..', '..', 'vepc-marca', 'assets'))
W, H, FPS, SR = 1080, 1920, 30, 48000
ORO, ORO2, PLATA, AZUL0, AZUL1 = (242, 183, 61), (255, 224, 140), (232, 238, 255), (2, 10, 52), (10, 62, 214)
COLORES = {'oro': ORO2, 'blanco': (255, 255, 255), 'plata': PLATA}

# ------------------------------------------------------------------ fuente (Montserrat, OFL, Google Fonts)
FUENTE = os.path.join(MARCA, 'fonts', 'Montserrat-VF.ttf')
def asegurar_fuente():
    if os.path.exists(FUENTE): return True
    os.makedirs(os.path.dirname(FUENTE), exist_ok=True)
    try:
        urllib.request.urlretrieve('https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf', FUENTE); return True
    except Exception as e:
        print('Aviso: no pude descargar Montserrat (', e, '). Uso la fuente por defecto.'); return False
_fc = {}
def fuente(size, peso='Black'):
    k = (size, peso)
    if k not in _fc:
        try:
            f = ImageFont.truetype(FUENTE, size); f.set_variation_by_name(peso)
        except Exception:
            f = ImageFont.load_default(size)
        _fc[k] = f
    return _fc[k]

# ------------------------------------------------------------------ voz
async def _tts(texto, voz, ruta, rate):
    import edge_tts
    c = edge_tts.Communicate(texto, voz, rate=rate, boundary='WordBoundary'); pal = []
    with open(ruta, 'wb') as f:
        async for ch in c.stream():
            if ch['type'] == 'audio': f.write(ch['data'])
            elif ch['type'] == 'WordBoundary': pal.append((ch['offset'] / 1e7, (ch['offset'] + ch['duration']) / 1e7, ch['text']))
    return pal
def dur_audio(ruta):
    out = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', ruta])
    return float(out.strip())
def cargar_audio(ruta, ss=None, t=None):
    cmd = ['ffmpeg', '-v', 'error'] + (['-ss', str(ss), '-t', str(t)] if ss is not None else []) + ['-i', ruta, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']
    try: return np.frombuffer(subprocess.check_output(cmd), dtype=np.float32).astype(np.float64)
    except subprocess.CalledProcessError: return np.zeros(1)
def repartir(texto, dur):   # palabras repartidas por igual (cuando el audio es la voz real, sin marcas de tiempo)
    ws = texto.split(); n = max(1, len(ws)); return [(dur * i / n, dur * (i + 1) / n, w) for i, w in enumerate(ws)]

# ------------------------------------------------------------------ fondo y adornos (espirales oro/plata como el logo)
def fondo():
    y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H * .42) / H) ** 2 * 1.4)
    k = np.clip(d / .75, 0, 1)[..., None]
    return Image.fromarray((np.array(AZUL1) * (1 - k) + np.array(AZUL0) * k).astype(np.uint8), 'RGB')
def espirales():
    S = 1500; L = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for (r, w, a0, a1, c) in [(660, 46, 200, 470, ORO), (600, 22, 210, 440, ORO2), (560, 40, 20, 290, PLATA), (500, 16, 40, 260, (255, 255, 255)), (420, 10, 120, 330, ORO)]:
        d.arc([S / 2 - r, S / 2 - r, S / 2 + r, S / 2 + r], a0, a1, fill=c + (150,), width=w)
    return Image.alpha_composite(L.filter(ImageFilter.GaussianBlur(18)), L)
def logo_circular(ruta):
    if not ruta or not os.path.exists(ruta): return None
    lg = Image.open(ruta).convert('RGB'); m = Image.new('L', lg.size, 0)
    ImageDraw.Draw(m).ellipse([lg.width * .08, lg.height * .08, lg.width * .92, lg.height * .92], fill=255)
    lg.putalpha(m.filter(ImageFilter.GaussianBlur(lg.width // 20))); return lg

def ease(x): return x * x * (3 - 2 * x)
def pop(p, d=.18): return 1 + .25 * (1 - ease(min(1, p / d))) if p < d else 1.0
def texto_c(d, y, s, size, color=(255, 255, 255), peso='Black', borde=0, cborde=(3, 12, 60), escala=1.0, alfa=255):
    f = fuente(max(8, int(size * escala)), peso); bb = d.textbbox((0, 0), s, font=f, stroke_width=borde)
    x = (W - (bb[2] - bb[0])) / 2 - bb[0]; yy = y - (bb[3] - bb[1]) / 2 - bb[1]
    d.text((x, yy), s, font=f, fill=color + (alfa,), stroke_width=borde, stroke_fill=cborde + (alfa,))
def partir(s, size, peso='Black', ancho=940):
    f = fuente(size, peso); lineas, cur = [], ''
    for w in s.split():
        t = (cur + ' ' + w).strip()
        if ImageDraw.Draw(Image.new('L', (1, 1))).textlength(t, font=f) <= ancho or not cur: cur = t
        else: lineas.append(cur); cur = w
    return lineas + ([cur] if cur else [])

# ------------------------------------------------------------------ principal
def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    ruta_guion = os.path.abspath(sys.argv[1]); base = os.path.dirname(ruta_guion)
    G = json.load(open(ruta_guion, encoding='utf-8'))
    salida = os.path.join(base, G.get('salida', os.path.splitext(os.path.basename(ruta_guion))[0] + '.mp4'))
    trabajo = os.path.join(base, '.trabajo_' + os.path.splitext(os.path.basename(ruta_guion))[0]); os.makedirs(trabajo, exist_ok=True)
    voz = G.get('voz', 'es-MX-JorgeNeural'); rate = G.get('velocidad', '+6%')
    ORO_P = {w.lower() for w in G.get('palabras_oro', [])}
    asegurar_fuente()
    LOGO = logo_circular(os.path.join(base, G['logo']) if G.get('logo') else os.path.join(MARCA, 'logo-vepc.jpg'))
    def ruta(p): return p if os.path.isabs(p) else os.path.join(base, p)

    # 1) audio de cada escena y linea de tiempo
    ESC = []; t = .35
    for i, e in enumerate(G['escenas']):
        e = dict(e); tipo = e['tipo']; e['pal'] = []; e['voz_ruta'] = None; d_voz = 0.0
        if tipo == 'respira':
            e['partes'] = []
            for j, (txt, dur) in enumerate([(e.get('inhala', 'Inhala profundo...'), 3.6), (e.get('sosten', 'Sostén...'), 2.4), (e.get('suelta', 'Y suelta todo.'), 3.4)]):
                rp = os.path.join(trabajo, f'v{i}_{j}.mp3'); pal = asyncio.run(_tts(txt, voz, rp, rate)); e['partes'].append((rp, dur, pal))
            d_voz = 3.6 + 2.4 + 3.4
        elif tipo == 'clip':
            ini, fin = float(e.get('inicio', 0)), e.get('fin'); fin = float(fin) if fin is not None else dur_audio(ruta(e['archivo']))
            e['inicio'], e['fin'] = ini, fin; d_voz = fin - ini
            if e.get('texto'): e['pal'] = repartir(e['texto'], d_voz)
        elif e.get('audio'):
            e['voz_ruta'] = ruta(e['audio']); d_voz = dur_audio(e['voz_ruta']); e['pal'] = repartir(e.get('voz', ''), d_voz)
        elif e.get('voz'):
            rp = os.path.join(trabajo, f'v{i}.mp3'); e['pal'] = asyncio.run(_tts(e['voz'], voz, rp, rate)); e['voz_ruta'] = rp
            d_voz = e['pal'][-1][1] if e['pal'] else dur_audio(rp)
        dur = max(float(e.get('duracion', 0)), d_voz + float(e.get('pausa', .35)), 1.0)
        e['t0'], e['t1'] = t, t + dur; t += dur; ESC.append(e)
    TOTAL = t + .3
    print('duracion', round(TOTAL, 1), 's ·', len(ESC), 'escenas')

    # 2) cuadros de los clips (pantalla completa 9:16)
    for i, e in enumerate(ESC):
        if e['tipo'] == 'clip':
            cd = os.path.join(trabajo, f'clip{i}'); os.makedirs(cd, exist_ok=True)
            if not os.listdir(cd):
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(e['inicio']), '-t', str(e['fin'] - e['inicio'] + .2), '-i', ruta(e['archivo']),
                                '-vf', f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', '-q:v', '3', os.path.join(cd, '%05d.jpg')], check=True)
            e['cuadros'] = [os.path.join(cd, f) for f in sorted(os.listdir(cd))]

    BG, RIB = fondo(), espirales(); rng = random.Random(11)
    PART = [(rng.random() * W, rng.random() * H, .4 + rng.random() * 1.2, 2 + rng.random() * 5, rng.random() * 6.28) for _ in range(90)]
    SUBS = [(e['t0'] + a, e['t0'] + b + .25, w) for e in ESC for (a, b, w) in e['pal']]
    def base(tt, energia):
        im = BG.copy(); r = RIB.rotate(-tt * (12 + 30 * energia), resample=Image.BILINEAR)
        im.paste(r, (int(W / 2 - r.width / 2), int(H * .42 - r.height / 2)), r); d = ImageDraw.Draw(im, 'RGBA')
        for (x, y, sp, rr, ph) in PART:
            yy = (y - tt * 40 * sp * (1 + energia * 2)) % H
            d.ellipse([x - rr, yy - rr, x + rr, yy + rr], fill=(255, 214, 120, max(0, int(120 + 110 * math.sin(tt * 2 + ph)))))
        return im
    def subtitulo(im, tt):
        cur = [s for s in SUBS if s[0] <= tt < s[1]]
        if not cur: return
        s, _, w = cur[-1]; limpio = w.strip('¿?¡!.,;:…"').lower()
        texto_c(ImageDraw.Draw(im, 'RGBA'), 1600, limpio.upper(), 92, ORO if limpio in ORO_P else (255, 255, 255), borde=10, escala=1.18 - .18 * min(1, (tt - s) / .1))
    def escena_en(tt):
        for e in ESC:
            if tt < e['t1']: return e
        return ESC[-1]
    def cuadro(tt):
        e = escena_en(tt); lt = max(0.0, tt - e['t0']); tipo = e['tipo']
        im = base(tt, float(e.get('energia', 1.0 if e.get('impacto') else 0.2))); d = ImageDraw.Draw(im, 'RGBA')
        if tipo == 'titulo':
            y = 760 - 90 * (len(e['lineas']) - 1)
            for j, ln in enumerate(e['lineas']):
                txt, col = (ln, 'blanco') if isinstance(ln, str) else (ln[0], ln[1] if len(ln) > 1 else 'blanco')
                size = 150 if j == 0 else 118
                texto_c(d, y, txt, size, COLORES.get(col, (255, 255, 255)), escala=pop(max(0, lt - .25 * j))); y += size + 40
            if e.get('sub'): texto_c(d, y + 20, e['sub'], 60, PLATA, 'SemiBold', alfa=int(255 * min(1, max(0, lt - .6) / .3)))
        elif tipo == 'frase':
            if e.get('impacto') and lt < .08: im.paste(Image.new('RGB', (W, H), (255, 236, 190)), (0, 0), Image.new('L', (W, H), int(150 * (1 - lt / .08))))
            lineas = partir(e.get('texto', ''), 120); y = 760 - 70 * (len(lineas) - 1)
            for j, ln in enumerate(lineas):
                col = ORO2 if any(w.strip('¿?¡!.,').lower() in ORO_P for w in ln.split()) else (255, 255, 255)
                texto_c(d, y, ln, 120, col, escala=pop(max(0, lt - .2 * j))); y += 145
            if e.get('sub'): texto_c(d, y + 20, e['sub'], 56, PLATA, 'SemiBold')
        elif tipo == 'respira':
            ins, sos = 3.6, 2.4
            if lt < ins: r, word = 180 + 230 * ease(min(1, lt / 3.3)), 'INHALA'
            elif lt < ins + sos: r, word = 410 + 8 * math.sin(lt * 6), 'SOSTÉN'
            else: r, word = 410 - 230 * ease(min(1, (lt - ins - sos) / 3.1)), 'SUELTA'
            for j in range(8, 0, -1): d.ellipse([W / 2 - r - j * 14, 760 - r - j * 14, W / 2 + r + j * 14, 760 + r + j * 14], outline=ORO + (14 * j,), width=6)
            d.ellipse([W / 2 - r, 760 - r, W / 2 + r, 760 + r], fill=(255, 255, 255, 38), outline=ORO2 + (255,), width=10)
            texto_c(d, 760, word, 96)
        elif tipo == 'clip':
            fr = e['cuadros']; im.paste(Image.open(fr[min(len(fr) - 1, int(lt * FPS))]).convert('RGB'), (0, 0)); d = ImageDraw.Draw(im, 'RGBA')
            if e.get('nombre'):
                d.rounded_rectangle([60, 1240, 700, 1380], 28, fill=(3, 12, 60, 220), outline=ORO + (255,), width=3)
                d.text((92, 1256), e['nombre'], font=fuente(48), fill=(255, 255, 255))
                if e.get('cargo'): d.text((92, 1316), e['cargo'], font=fuente(32, 'SemiBold'), fill=ORO)
        elif tipo == 'cierre':
            if LOGO:
                ls = int(560 * (0.85 + .15 * ease(min(1, lt / .5)))); lg = LOGO.resize((ls, ls), Image.LANCZOS)
                im.paste(lg, (int(W / 2 - ls / 2), int(520 - ls / 2)), lg); d = ImageDraw.Draw(im, 'RGBA')
            texto_c(d, 870, e.get('marca', 'VIVE EL PODER DEL CAMBIO'), 62, peso='ExtraBold')
            if lt > .5 and e.get('cta'):
                if e.get('antes'): texto_c(d, 1000, e['antes'], 70, PLATA, 'Bold', escala=pop(lt - .5))
                pw, ph = 620, 140; px, py = (W - pw) / 2, 1060
                d.rounded_rectangle([px, py, px + pw, py + ph], 70, fill=ORO + (255,), outline=(255, 255, 255, 255), width=6)
                texto_c(d, py + ph / 2, e['cta'], 92, (40, 22, 0), escala=1 + .04 * math.sin(lt * 6))
                for j, s in enumerate(partir(e.get('sub', ''), 52, 'SemiBold')): texto_c(d, 1290 + j * 70, s, 52, peso='SemiBold')
        if tipo not in ('cierre',): subtitulo(im, tt)
        for e2 in ESC[1:]:
            dt = tt - e2['t0']
            if 0 <= dt < .1: im = Image.blend(im, Image.new('RGB', im.size, (255, 245, 220)), .3 * (1 - dt / .1))
        if tt < .35: im = Image.blend(Image.new('RGB', im.size, AZUL0), im, tt / .35)
        if tt > TOTAL - .4: im = Image.blend(im, Image.new('RGB', im.size, AZUL0), min(1, (tt - (TOTAL - .4)) / .4))
        return im

    if '--prueba' in sys.argv:
        ims = [cuadro(e['t0'] + min(1.2, (e['t1'] - e['t0']) * .6)).resize((270, 480)) for e in ESC][:16]
        hoja = Image.new('RGB', (270 * min(8, len(ims)), 480 * ((len(ims) + 7) // 8)))
        for i, m in enumerate(ims): hoja.paste(m, ((i % 8) * 270, (i // 8) * 480))
        p = os.path.splitext(salida)[0] + '_prueba.jpg'; hoja.save(p); print('hoja de prueba:', p); return

    vid = os.path.join(trabajo, 'video.mp4')
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
    nf = int(TOTAL * FPS)
    for f in range(nf):
        pr.stdin.write(cuadro(f / FPS).tobytes())
        if f % (FPS * 5) == 0: print(f'  cuadro {f}/{nf}')
    pr.stdin.close(); pr.wait()

    # 3) audio: voz + musica sintetizada (sin licencias de terceros) + efectos, con ducking
    N = int((TOTAL + .3) * SR); mus, sfx, vozb = np.zeros(N), np.zeros(N), np.zeros(N); rg = np.random.default_rng(5)
    def add(buf, tt, x, g=1.0):
        i = int(tt * SR); j = min(N, i + len(x))
        if 0 <= i < N: buf[i:j] += g * x[:j - i]
    def tono(f, dd, a=.005, r=.35, arm=(1, .5, .25, .1)):
        n = int(dd * SR); x = np.arange(n) / SR; return sum(h * np.sin(2 * np.pi * f * (k + 1) * x) for k, h in enumerate(arm)) * np.minimum(1, x / a) * np.exp(-x / r)
    def colchon(fs, dd):
        n = int(dd * SR); x = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * (f + dt) * x) for f in fs for dt in (-.3, 0, .3))
        return y * np.minimum(1, x / .8) * np.minimum(1, np.maximum(0, (dd - x) / .5)) / (len(fs) * 3)
    def nota(n): return 440 * 2 ** ((n - 69) / 12)
    AC = [[53, 57, 60, 65], [48, 55, 60, 64], [45, 57, 60, 64], [43, 55, 59, 62]]; bar = 4 * 60 / 96; tt = 0; k = 0
    while tt < TOTAL:
        ac = AC[k % 4]; add(mus, tt, colchon([nota(n) for n in ac], bar + .4), .7); add(mus, tt, tono(nota(ac[0] - 12), bar, .01, 1.2, (1, .4)), .45)
        for s in range(8): add(mus, tt + s * bar / 8, tono(nota(ac[s % 4] + 12), .5, .003, .22), .18)
        tt += bar; k += 1
    for e in ESC[1:]:
        x = np.convolve(rg.standard_normal(int(.5 * SR)), np.ones(8) / 8, 'same') * np.sin(np.linspace(0, np.pi, int(.5 * SR))) ** 2; add(sfx, e['t0'] - .32, x, .12)
    for e in ESC:
        if e.get('impacto'):
            x = np.arange(int(1.2 * SR)) / SR; add(sfx, e['t0'], np.sin(2 * np.pi * (90 * np.exp(-x * 6) + 38) * x) * np.exp(-x * 3.5), .9)
        if e['tipo'] in ('titulo', 'cierre'):
            for j, f in enumerate([1047, 1319, 1568, 2093]): add(sfx, e['t0'] + .1 + j * .1, tono(f, 1.5, .002, .7, (1, .2)), .1)
        if e['tipo'] == 'respira':
            off = 0.0
            for (rp, dd, _) in e['partes']: add(vozb, e['t0'] + off, cargar_audio(rp)); off += dd
        elif e['tipo'] == 'clip':
            ca = cargar_audio(ruta(e['archivo']), e['inicio'], e['fin'] - e['inicio'])
            add(vozb, e['t0'], ca / (np.abs(ca).max() + 1e-9) * .9)
        elif e['voz_ruta']: add(vozb, e['t0'], cargar_audio(e['voz_ruta']))
    act = np.convolve((np.abs(vozb) > .02).astype(float), np.ones(int(.25 * SR)) / int(.25 * SR), 'same')
    mezcla = mus * .3 * (1 - .5 * np.clip(act * 3, 0, 1)) + sfx * .9 + vozb
    mezcla *= np.clip((TOTAL + .1 - np.arange(N) / SR) / .8, 0, 1); mezcla = np.tanh(mezcla * 1.1) / np.tanh(1.1) * .92
    wav = os.path.join(trabajo, 'mezcla.wav')
    with wave.open(wav, 'wb') as wv:
        wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(mezcla, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', wav, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-shortest', salida], check=True)
    print('listo:', salida)

if __name__ == '__main__':
    main()
