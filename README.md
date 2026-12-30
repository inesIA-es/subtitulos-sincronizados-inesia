# Subtítulos sincronizados inesIA

Subtítulos para vídeo vertical 9:16 que siguen la voz (o los golpes de
efecto) sin tapar los botones ni el título de la aplicación. Recurso propio
de [inesIA](https://inesia.cloud), probado el 2026-12-30 en un Short de
Magika a coste 0 €. Nota: SIN PUNTUAR hasta el veredicto de Jose.

## Qué hace

- Bloques de 2-3 palabras en mayúsculas blancas, con borde negro y sombra
  dura, aparición con «pop» de 5 fotogramas.
- Centro de las mayúsculas al 71,5 % de la altura y tamaño del 3,2 % de la
  altura, fuera de la zona de botones (derecha, 16 %), del título (abajo,
  25 %) y de la barra superior (8 %).
- Comprobación de zona segura: si un bloque invade los botones, el guion
  aborta en vez de generar un subtítulo tapado.
- Dos salidas: la versión quemada lista para subir y el clip verde separado
  (yuv444), por si quieres retocar los subtítulos en otro editor.

## Uso

Requisitos: Python 3 con Pillow y FFmpeg con libass, ya presentes en un
Linux corriente. No instala nada.

```sh
python3 subtitulos_sincronizados.py base.mp4 salida/
```

Los tiempos de los bloques van en el guion (sincronizados a los efectos en
el ejemplo). Con locución, los tiempos salen de la transcripción palabra a
palabra y se agrupan de 2 en 2 o de 3 en 3 palabras. El ejemplo de bloques
está en `subtitulos.json`.

## Origen y atribución

Patrón adaptado de
[fahniazz/shorts-studio-skills](https://github.com/fahniazz/shorts-studio-skills)
(licencia MIT): no se instaló ni se ejecutó código de ese repositorio;
código y textos de este recurso son propios de inesIA. La prueba completa
está contada en el blog de inesIA:
https://inesia.cloud/blog/subtitulos-sincronizados-shorts-inesia/

## Licencia

MIT. Véase `LICENSE`.
