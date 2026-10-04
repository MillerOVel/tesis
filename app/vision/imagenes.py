"""Validación de imágenes subidas (panel y chat)."""

MAX_BYTES_IMAGEN = 5 * 1024 * 1024
# Firma de archivo → (tipo MIME, extensión). No se confía en el tipo que envía el navegador.
FIRMAS_IMAGEN = {
    b"\xff\xd8\xff": ("image/jpeg", "jpg"),
    b"\x89PNG\r\n\x1a\n": ("image/png", "png"),
}


class ImagenInvalida(ValueError):
    """Archivo que no es una imagen aceptada; el mensaje se muestra al usuario."""


def tipo_imagen(contenido: bytes) -> tuple[str, str]:
    """Devuelve (tipo MIME, extensión) según la firma del archivo."""
    if not contenido:
        raise ImagenInvalida("El archivo está vacío.")
    if len(contenido) > MAX_BYTES_IMAGEN:
        raise ImagenInvalida("La imagen pesa más de 5 MB.")
    if contenido[:4] == b"RIFF" and contenido[8:12] == b"WEBP":
        return "image/webp", "webp"
    for firma, tipo in FIRMAS_IMAGEN.items():
        if contenido.startswith(firma):
            return tipo
    raise ImagenInvalida("Solo se aceptan imágenes JPG, PNG o WEBP.")
