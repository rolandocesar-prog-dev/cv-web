"""Prepara las demostraciones de la sección «Qué resuelvo» desde los GIF de cada proyecto.

    tools/.venv/Scripts/python tools/recortar_demos.py ..

El argumento es la carpeta que contiene los repositorios de los proyectos. Los GIF originales
traen rótulos para técnicos y en celular quedan ilegibles: aquí se recortan los rótulos y se arma
una versión para celular con el detalle que importa en cada paso. Ningún cuadro se redibuja. Los
del asistente ya vienen listos en los dos tamaños y se copian tal cual.
"""

import shutil
import sys
from pathlib import Path

from PIL import Image, ImageSequence

SALIDA = Path(__file__).resolve().parent.parent / "img"
Caja = tuple[int, int, int, int]


def leer(ruta: Path) -> list[tuple[Image.Image, int]]:
    """Devuelve cada cuadro del GIF con su duración en milisegundos."""
    with Image.open(ruta) as gif:
        return [
            (cuadro.convert("RGB"), cuadro.info.get("duration", 1800))
            for cuadro in ImageSequence.Iterator(gif)
        ]


def guardar(nombre: str, cuadros: list[tuple[Image.Image, int]]) -> None:
    """Escribe el GIF en bucle y muestra su medida y su peso."""
    imagenes = [
        c.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        for c, _ in cuadros
    ]
    destino = SALIDA / nombre
    imagenes[0].save(
        destino,
        save_all=True,
        append_images=imagenes[1:],
        duration=[ms for _, ms in cuadros],
        loop=0,
        optimize=True,
    )
    kb = destino.stat().st_size // 1024
    print(f"{nombre}: {imagenes[0].size}, {len(imagenes)} cuadros, {kb} KB")


def recortar(
    cuadros: list[tuple[Image.Image, int]], cajas: dict[int, Caja]
) -> list[tuple[Image.Image, int]]:
    """Recorta los cuadros elegidos, cada uno con su propia caja."""
    return [(cuadros[i][0].crop(caja), cuadros[i][1]) for i, caja in cajas.items()]


def inventario(raiz: Path) -> None:
    cuadros = leer(raiz / "inventory-web-react/docs/demo.gif")
    # Escritorio: sin la barra del rótulo (48 px) y sin el primer cuadro, el del acceso.
    guardar("demo-inventario.gif", recortar(cuadros, {i: (0, 48, 880, 624) for i in range(1, 7)}))
    # Celular: la ficha del producto y los diálogos, a un tamaño que se lee.
    ficha, dialogo = (30, 126, 470, 566), (220, 116, 660, 556)
    guardar(
        "demo-inventario-celular.gif",
        recortar(cuadros, {3: ficha, 4: dialogo, 5: ficha, 6: dialogo}),
    )


def facturas(raiz: Path) -> None:
    cuadros = leer(raiz / "invoice-scanner-flutter/docs/demo.gif")
    # Sin el cuadro de la lectura (nombra el modelo de IA) ni el último, que repite el resultado.
    pasos = (2, 3, 4, 5)
    guardar("demo-facturas.gif", recortar(cuadros, {i: (0, 55, 1033, 808) for i in (0, *pasos)}))
    # Celular: primero la foto de la factura y después solo la pantalla de la app, sin su marco.
    app = (676, 64, 1009, 784)
    ancho, alto = app[2] - app[0], app[3] - app[1]
    foto = cuadros[0][0].crop((23, 239, 637, 602))
    foto = foto.resize((ancho, round(foto.height * ancho / foto.width)), Image.Resampling.LANCZOS)
    inicio = Image.new("RGB", (ancho, alto), cuadros[0][0].getpixel((5, 5)))
    inicio.paste(foto, (0, (alto - foto.height) // 2))
    guardar(
        "demo-facturas-celular.gif",
        [(inicio, 2200), *recortar(cuadros, {i: app for i in pasos})],
    )


def reservas(raiz: Path) -> None:
    # Ya es de tamaño celular y no tiene rótulos: solo se quita el registro de la cuenta.
    cuadros = leer(raiz / "turnos-app-flutter/docs/demo.gif")
    guardar("demo-reservas.gif", cuadros[1:])


def asistente(raiz: Path) -> None:
    # Una ferretería ficticia, grabada a tamaño de escritorio y de celular y sin rótulos.
    origen = raiz / "docs-rag-assistant/docs"
    for desde, hacia in (
        ("demo-negocio.gif", "demo-rag.gif"),
        ("demo-negocio-celular.gif", "demo-rag-celular.gif"),
    ):
        destino = SALIDA / hacia
        shutil.copyfile(origen / desde, destino)
        print(f"{hacia}: copia de {desde}, {destino.stat().st_size // 1024} KB")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python tools/recortar_demos.py <carpeta con los repositorios>")
    carpeta = Path(sys.argv[1]).resolve()
    inventario(carpeta)
    facturas(carpeta)
    reservas(carpeta)
    asistente(carpeta)
