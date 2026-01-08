from fastapi import HTTPException, status


def conflict(message: str):
    raise HTTPException(
        status_code=status.HTTP_409_CONFLICT,
        detail=message
    )


def not_found(message: str):
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=message
    )


def bad_gateway(message: str = "Error al comunicarse con ORDS"):
    raise HTTPException(
        status_code=status.HTTP_502_BAD_GATEWAY,
        detail=message
    )
