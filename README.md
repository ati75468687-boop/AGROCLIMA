# AGROCLIMA – API de monitoreo agrícola

## Descripción
AgroClima es una API desarrollada en Python y Flask que permite registrar lecturas de sensores agrícolas, utilizando datos de temperatura y humedad para evaluar las condiciones de los lotes.

## Tecnologías utilizadas
- Python
- Flask
- Docker
- Gunicorn
- Render
- Postman

## Funcionalidades
- Consulta del estado del servicio mediante GET.
- Registro de lecturas mediante POST.
- Recepción de datos de temperatura y humedad.
- Evaluación del estado de las lecturas.
- Despliegue mediante Docker en Render.

## Endpoints

**GET /**
Permite consultar la información y el estado del servicio.

**POST /telemetria**
Permite registrar las lecturas de los sensores.

Ejemplo de datos enviados:

```json
{
  "lote": "LOTE-AGRO-001",
  "temperatura": 25,
  "humedad": 60
}
```

## Despliegue
El servicio se encuentra publicado en Render y utiliza Docker para su ejecución.

## Integrantes
- Ponce Vásquez, Julio César.
- Santos Llanos, Anthony Aldair.
