"""© 2026 Mario. Todos los derechos reservados.
Iconos de Fichalisto: cuadrado verde con un reloj cuyas agujas forman una marca de «hecho».
Uso: python3 generar_iconos.py   (crea los de la app aquí y los de la web en ../web/)"""
from pathlib import Path
from PIL import Image, ImageDraw

VERDE, BLANCO = (31, 138, 76), (255, 255, 255)
AQUI = Path(__file__).resolve().parent


def icono(lado, redondo=False):
    esc = 4  # se dibuja grande y se reduce: bordes suaves
    L = lado * esc
    img = Image.new('RGBA', (L, L), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if redondo:
        d.rounded_rectangle([0, 0, L - 1, L - 1], radius=int(L * 0.23), fill=VERDE)
    else:  # «maskable»: lleno hasta el borde; el móvil lo recorta a su forma
        d.rectangle([0, 0, L, L], fill=VERDE)
    c, r, g = L / 2, L * 0.27, L * 0.058
    d.ellipse([c - r, c - r, c + r, c + r], outline=BLANCO, width=int(g))
    # las agujas: corta hacia la izquierda-arriba y larga hacia la derecha-arriba = marca de «hecho» apoyada en el centro
    pts = [(c - r * 0.42, c - r * 0.05), (c - r * 0.08, c + r * 0.32), (c + r * 0.5, c - r * 0.38)]
    d.line(pts, fill=BLANCO, width=int(g * 1.15), joint='curve')
    for x, y in pts:
        d.ellipse([x - g * 0.57, y - g * 0.57, x + g * 0.57, y + g * 0.57], fill=BLANCO)
    return img.resize((lado, lado), Image.LANCZOS)


for lado in (192, 512):
    icono(lado).save(AQUI / f'icono-{lado}.png')
icono(180).convert('RGB').save(AQUI / 'apple-touch-icon.png')  # iPhone: sin transparencia, él redondea
icono(64, redondo=True).save(AQUI / 'favicon.png')
web = AQUI.parent / 'web'
if web.is_dir():
    icono(64, redondo=True).save(web / 'favicon.png')
    icono(512, redondo=True).save(web / 'img' / 'icono.png')
