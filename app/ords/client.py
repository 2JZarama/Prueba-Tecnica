import requests
from requests.auth import HTTPBasicAuth
from app.config import ORDS_BASE_URL, ORDS_USER, ORDS_PASSWORD
from app.common.exceptions import bad_gateway

auth = HTTPBasicAuth(ORDS_USER, ORDS_PASSWORD)


def get_clientes(params=None):
    try:
        response = requests.get(
            ORDS_BASE_URL,
            params=params,
            auth=auth,
            timeout=5
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        bad_gateway()


def get_cliente(cliente_id: int):
    try:
        response = requests.get(
            f"{ORDS_BASE_URL}/{cliente_id}",
            auth=auth,
            timeout=5
        )

        if response.status_code == 404:
            return None

        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        bad_gateway()


def create_cliente(data: dict):
    try:
        r = requests.post(
            ORDS_BASE_URL,
            json=data,
            auth=auth,
            timeout=10
        )

        print("ORDS STATUS:", r.status_code)
        print("ORDS RESPONSE:", r.text)

        r.raise_for_status()
        return r.json()

    except Exception as e:
        print("ERROR ORDS:", str(e))
        bad_gateway()



def update_cliente(cliente_id: int, data: dict):
    try:
        response = requests.put(
            f"{ORDS_BASE_URL}/{cliente_id}",
            json=data,
            auth=auth,
            timeout=5
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        bad_gateway()
