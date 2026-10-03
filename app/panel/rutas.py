"""Rutas del panel sin código. Formularios simples con redirección después de guardar."""

from collections.abc import Iterator
from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.catalogo.servicio import (
    TIPOS_POLITICA,
    DatosProducto,
    DatosVariante,
    ErrorValidacion,
    ServicioCatalogo,
    leer_atributos,
    leer_precio,
    leer_stock,
)
from app.datos.modelos import Negocio, Producto
from app.recuperacion.indexador import ETIQUETAS_POLITICA

plantillas = Jinja2Templates(directory=Path(__file__).parent / "plantillas")
router = APIRouter(prefix="/panel")


def obtener_sesion(request: Request) -> Iterator[Session]:
    with request.app.state.sesiones() as sesion:
        yield sesion


def servicio(request: Request) -> ServicioCatalogo:
    return request.app.state.catalogo


def obtener_negocio(slug: str, sesion: Session = Depends(obtener_sesion)) -> Negocio:
    negocio = sesion.scalar(select(Negocio).where(Negocio.slug == slug))
    if negocio is None:
        raise HTTPException(404, "Negocio no encontrado")
    return negocio


def ir(url: str) -> RedirectResponse:
    return RedirectResponse(url, status_code=303)


# Inicio y negocio -------------------------------------------------------------------------
@router.get("", response_class=HTMLResponse)
def inicio(request: Request, sesion: Session = Depends(obtener_sesion)):
    negocios = sesion.scalars(select(Negocio).order_by(Negocio.nombre)).all()
    return plantillas.TemplateResponse(request, "inicio.html", {"negocios": negocios})


@router.post("/negocios")
def crear_negocio(
    request: Request,
    nombre: str = Form(""),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    try:
        negocio = catalogo.crear_negocio(sesion, nombre)
    except ErrorValidacion as exc:
        negocios = sesion.scalars(select(Negocio).order_by(Negocio.nombre)).all()
        return plantillas.TemplateResponse(
            request, "inicio.html", {"negocios": negocios, "error": str(exc)}, status_code=422
        )
    sesion.commit()
    return ir(f"/panel/{negocio.slug}")


@router.get("/{slug}", response_class=HTMLResponse)
def ver_negocio(request: Request, negocio: Negocio = Depends(obtener_negocio)):
    politicas = {p.tipo: p.texto for p in negocio.politicas}
    return plantillas.TemplateResponse(
        request,
        "negocio.html",
        {
            "negocio": negocio,
            "politicas": politicas,
            "etiquetas": ETIQUETAS_POLITICA,
            "guardado": request.query_params.get("guardado"),
        },
    )


@router.post("/{slug}/tono")
def guardar_tono(
    tono: str = Form(""),
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
):
    ServicioCatalogo.actualizar_tono(negocio, tono)
    sesion.commit()
    return ir(f"/panel/{negocio.slug}?guardado=tono")


@router.post("/{slug}/politicas")
async def guardar_politicas(
    request: Request,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    formulario = await request.form()
    for tipo in TIPOS_POLITICA:
        catalogo.guardar_politica(sesion, negocio, tipo, str(formulario.get(tipo, "")))
    sesion.commit()
    return ir(f"/panel/{negocio.slug}?guardado=politicas")


# Productos --------------------------------------------------------------------------------
def _form_producto(request, negocio, producto=None, datos=None, error=None, status_code=200):
    return plantillas.TemplateResponse(
        request,
        "producto.html",
        {"negocio": negocio, "producto": producto, "datos": datos, "error": error},
        status_code=status_code,
    )


def _datos_producto(
    nombre, precio, descripcion, categoria, atributos, talla, color, stock, precio_variante
) -> DatosProducto:
    filas = zip(talla, color, stock, precio_variante, strict=True)
    return DatosProducto(
        nombre=nombre,
        precio=leer_precio(precio),
        descripcion=descripcion,
        categoria=categoria,
        atributos=leer_atributos(atributos),
        variantes=[
            DatosVariante(
                t, c, leer_stock(s), leer_precio(p, "precio de la variante", opcional=True)
            )
            for t, c, s, p in filas
        ],
    )


@router.get("/{slug}/productos/nuevo", response_class=HTMLResponse)
def nuevo_producto(request: Request, negocio: Negocio = Depends(obtener_negocio)):
    return _form_producto(request, negocio)


@router.get("/{slug}/productos/{producto_id}", response_class=HTMLResponse)
def ver_producto(
    request: Request,
    producto_id: int,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
):
    try:
        producto = ServicioCatalogo.obtener_producto(sesion, negocio, producto_id)
    except LookupError as exc:
        raise HTTPException(404, str(exc)) from exc
    return _form_producto(request, negocio, producto)


@router.post("/{slug}/productos")
@router.post("/{slug}/productos/{producto_id}")
def guardar_producto(
    request: Request,
    producto_id: int | None = None,
    nombre: str = Form(""),
    precio: str = Form(""),
    descripcion: str = Form(""),
    categoria: str = Form(""),
    atributos: str = Form(""),
    talla: list[str] = Form([]),
    color: list[str] = Form([]),
    stock: list[str] = Form([]),
    precio_variante: list[str] = Form([]),
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    producto = None
    try:
        if producto_id is not None:
            producto = ServicioCatalogo.obtener_producto(sesion, negocio, producto_id)
        datos = _datos_producto(
            nombre, precio, descripcion, categoria, atributos, talla, color, stock, precio_variante
        )
        producto = catalogo.guardar_producto(sesion, negocio, datos, producto_id)
    except LookupError as exc:
        raise HTTPException(404, str(exc)) from exc
    except (ErrorValidacion, ValueError) as exc:
        sesion.rollback()
        mensaje = str(exc) if isinstance(exc, ErrorValidacion) else "Revisa las variantes."
        enviado = {
            "nombre": nombre, "precio": precio, "descripcion": descripcion,
            "categoria": categoria, "atributos": atributos,
            "variantes": list(zip(talla, color, stock, precio_variante, strict=False)),
        }  # fmt: skip
        return _form_producto(request, negocio, producto, enviado, mensaje, 422)
    sesion.commit()
    return ir(f"/panel/{negocio.slug}/productos/{producto.id}?guardado=1")


@router.post("/{slug}/productos/{producto_id}/eliminar")
def eliminar_producto(
    producto_id: int,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    try:
        catalogo.eliminar_producto(sesion, negocio, producto_id)
    except LookupError as exc:
        raise HTTPException(404, str(exc)) from exc
    sesion.commit()
    return ir(f"/panel/{negocio.slug}")


@router.post("/{slug}/productos/{producto_id}/imagenes")
def subir_imagenes(
    request: Request,
    producto_id: int,
    archivos: list[UploadFile] = File(...),
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    try:
        for archivo in archivos:
            if archivo.filename:
                catalogo.agregar_imagen(sesion, negocio, producto_id, archivo.file.read())
    except LookupError as exc:
        raise HTTPException(404, str(exc)) from exc
    except ErrorValidacion as exc:
        sesion.rollback()
        producto = sesion.get(Producto, producto_id)
        return _form_producto(request, negocio, producto, None, str(exc), 422)
    sesion.commit()
    return ir(f"/panel/{negocio.slug}/productos/{producto_id}")


@router.post("/{slug}/imagenes/{imagen_id}/eliminar")
def eliminar_imagen(
    imagen_id: int,
    negocio: Negocio = Depends(obtener_negocio),
    sesion: Session = Depends(obtener_sesion),
    catalogo: ServicioCatalogo = Depends(servicio),
):
    try:
        producto_id = catalogo.eliminar_imagen(sesion, negocio, imagen_id)
    except LookupError as exc:
        raise HTTPException(404, str(exc)) from exc
    sesion.commit()
    return ir(f"/panel/{negocio.slug}/productos/{producto_id}")
