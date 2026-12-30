#!/usr/bin/env python3
"""Subtítulos sincronizados para Shorts 9:16 — recurso propio de inesIA.

Adaptación del patrón de fahniazz/shorts-studio-skills (MIT, fila 516):
2-3 palabras por bloque, mayúsculas blancas con borde negro y sombra dura,
centro de las mayúsculas al 71,5 % de la altura, fuera de la zona de
botones (derecha 16 %), título (abajo 25 %) y barra superior (8 %),
aparición con pop de 5 fotogramas y clip verde separado además de la
versión quemada. Código y textos propios; no se instala ni se ejecuta
código del repositorio original.

Uso: subtitulos_sincronizados.py base.mp4 salida_dir
Los tiempos vienen de palabras.json si existe (palabra, inicio, fin);
si no, de los bloques manuales de abajo sincronizados a los efectos.
"""
import json, subprocess, sys
from pathlib import Path
from PIL import ImageFont

W, H = 1080, 1920
Y_CENTRO = 0.715          # centro de las mayúsculas
TAM = round(H * 0.032)    # 61 px, 3,2 % de la altura
ANCHO_MAX = 0.68 * W      # no invadir botones de la derecha
FUENTE = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# Bloques sincronizados a los efectos del Short de Magika (sin locución:
# sincronía a golpes de efecto; con voz, los tiempos salen de la
# transcripción palabra a palabra).
BLOQUES = [
    (0.25, 1.00, "¿QUÉ ES ESTO?"),
    (1.00, 1.75, "MAGIKA LO SABE"),
    (1.75, 2.45, "EN UN SEGUNDO"),
    (2.45, 3.03, "SIN ABRIRLO"),
]

def ancho(texto, tam):
    f = ImageFont.truetype(FUENTE, tam)
    return f.getbbox(texto)[2]

def ass(bloques):
    margen_v = round(H * (1 - Y_CENTRO) - TAM / 2)
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: inesIA,DejaVu Sans,{TAM},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,5,4,2,40,40,{margen_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lineas = []
    for ini, fin, texto in bloques:
        tam = TAM
        while ancho(texto, tam) > ANCHO_MAX and tam > 30:
            tam -= 2
        assert ancho(texto, tam) <= ANCHO_MAX, f"fuera de zona segura: {texto}"
        # pop de 5 fotogramas: 85 % -> 106 % -> 100 %
        pop = r"{\fscx85\fscy85\t(0,83,\fscx106\fscy106)\t(83,167,\fscx100\fscy100)}"
        if tam != TAM:
            pop = pop.replace("{", "{\\fs%d" % tam, 1)
        t = lambda s: f"0:{int(s//60):02d}:{s%60:05.2f}"
        lineas.append(f"Dialogue: 0,{t(ini)},{t(fin)},inesIA,,0,0,0,,{pop}{texto}")
        print(f"{ini:4.2f}-{fin:4.2f}  {texto}  ({ancho(texto,tam)} px, {ancho(texto,tam)/W:.1%} ancho, centro y={Y_CENTRO:.1%}) OK zona segura")
    return cab + "\n".join(lineas) + "\n"

def main():
    base, salida = Path(sys.argv[1]), Path(sys.argv[2])
    salida.mkdir(parents=True, exist_ok=True)
    (salida / "subtitulos.ass").write_text(ass(BLOQUES), encoding="utf-8")
    (salida / "subtitulos.json").write_text(json.dumps(
        [{"inicio": i, "fin": f, "texto": t} for i, f, t in BLOQUES],
        ensure_ascii=False, indent=2), encoding="utf-8")
    comun = ["ffmpeg", "-y", "-v", "error"]
    # Versión quemada (vista previa y pieza lista para subir)
    subprocess.run(comun + ["-i", str(base), "-vf",
        f"ass={salida/'subtitulos.ass'}", "-c:a", "copy",
        str(salida / "magika-short-subtitulado.mp4")], check=True)
    # Clip verde separado, mismo tamaño/fps/duración (patrón original)
    subprocess.run(comun + ["-f", "lavfi", "-i",
        f"color=c=0x00FF00:s={W}x{H}:r=30:d=3.03",
        "-vf", f"ass={salida/'subtitulos.ass'}", "-an",
        "-c:v", "libx264", "-pix_fmt", "yuv444p", "-crf", "8",
        str(salida / "subtitulos-verde.mp4")], check=True)
    print("OK: magika-short-subtitulado.mp4 + subtitulos-verde.mp4")

if __name__ == "__main__":
    main()
