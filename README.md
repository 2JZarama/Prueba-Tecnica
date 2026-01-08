# Proxy Clientes Seguros

API REST que actúa como proxy entre un frontend y Oracle REST Data Services (ORDS), gestionando clientes del sector seguros.

Permite **crear, consultar y actualizar clientes**, aplicando reglas de negocio como validación de duplicados y formato de email.

---

## Características

- Endpoints para crear, consultar y actualizar clientes
- Validaciones de negocio (duplicados, formato de email)
- Proxy hacia ORDS para persistencia y consultas
- Tests básicos incluidos

---

## Requisitos

- Python 3.10+
- FastAPI
- Requests
- Uvicorn

---

## Instalación

1. Clona el repositorio:

```bash
git clone https://github.com/2JZarama/Prueba-Tecnica.git
cd "Prueba tecnica"
```

2. Crea un entorno virtual e instala dependencias:

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r app\requirements.txt
```

---

## Ejecutar el servidor (desarrollo)

```bash
cd app
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Abre http://127.0.0.1:8000/docs para ver la documentación automática de la API.

---

## Estructura del proyecto

```
proxy-clientes/
├── app/
│   ├── clientes/
│   │   ├── router.py
│   │   ├── service.py
│   │   └── client_ords.py
│   ├── common/
│   │   └── exceptions.py
│   ├── main.py
│   └── config.py
├── tests/
└── README.md
```

---

## Tests

```bash
# desde la raíz del proyecto
pytest
```

---

## Notas de seguridad

No commits archivos sensibles como variables de entorno. Usa `.env` y añádelo a `.gitignore`.

---

## Contacto

Para dudas abre un issue en el repo o contacta al autor.
