# Proxy Clientes Seguros

API REST que actúa como proxy entre un frontend y Oracle REST Data Services (ORDS), gestionando clientes del sector seguros.  
Permite **crear, consultar y actualizar clientes**, aplicando reglas de negocio como validación de duplicados y formato de email.

---

## Estructura del proyecto

proxy-clientes/
├── app/
│ ├── clientes/
│ │ ├── router.py
│ │ ├── service.py
│ │ └── client_ords.py
│ └── init.py
├── tests/
│ └── test_clientes.py
├── main.py
├── requirements.txt
└── README.md


---

## Requisitos

- Python 3.10+
- FastAPI
- Requests (para consumir ORDS)
- Uvicorn (para correr el servidor)

## Instalar dependencias:

```bash
"pip install -r requirements.txt"

## como ejecutar el proyecto    

Clonar el repositorio 

git clone <https://github.com/2JZarama/Prueba-Tecnica#>
cd PRUEBA-TECNICA

## ejecutar servidor con uvicorn 

uvicorn main:app --reload


# El API quedará disponible en http://127.0.0.1:8000

# La documentación automática de FastAPI estará en http://127.0.0.1:8000/docs


## Endpoints

#crear cliente

POST /api/clientes

## Reglas:

No se permiten duplicados por DOCUMENTO_NUMERO o EMAIL

EMAIL debe tener formato válido

DOCUMENTO_NUMERO no puede estar vacío

#Respuesta:

201 Created → registro creado

409 Conflict → duplicado


##  Consultar clientes

GET /app/clientes

Permite filtros opcionales: email, documento_numero, estado_lead

GET /app/clientes/{id}

Retorna un cliente específico

404 si no existe



## Actualizar cliente

PUT /app/clientes/{id}

Validaciones:

Registro debe existir

EMAIL y DOCUMENTO_NUMERO deben ser únicos

## Respuesta:

200 OK → actualizado

404 Not Found → registro no existe

409 Conflict → duplicado


## Validaciones de negocio


#Regla	Resultado esperado

Documento duplicado	409 Conflict
Email duplicado	409 Conflict
Registro inexistente	404 Not Found
Error en ORDS	502 Bad Gateway
Datos válidos	200 / 201


## Variables de entorno

ORDS_BASE_URL → URL base de ORDS

ORDS_USER → usuario ORDS (si aplica)

ORDS_PASSWORD → contraseña ORDS (si aplica)

