"""Contains all API implementations"""

import os
import requests
from dotenv import load_dotenv


load_dotenv()

base_url = os.getenv("BASE_URL")

def request_json(method, endpoint, payload=None, params=None):
    """Send an HTTP request and decode its JSON response."""
    url = f"{base_url}/{endpoint}"       # .comAdetops

    try:
        response = requests.request(
            method=method,
            url=url,
            json=payload,
            params=params,
            headers={"Accept": "application/json"},
            timeout=10,
        )
        response.raise_for_status()

        if not response.content:
            return {
                "status_code": response.status_code,
                "data": None,
            }

        try:
            data = response.json()
            print(data)
        except requests.exceptions.JSONDecodeError as error:
            raise RuntimeError(
                "The API returned invalid JSON."
            ) from error

        return {
            "status_code": response.status_code,
            "data": data,
        }

    except requests.exceptions.Timeout as error:
        raise RuntimeError("The API request timed out.") from error

    except requests.exceptions.ConnectionError as error:
        raise RuntimeError(
            "Could not connect to the API."
        ) from error

    except requests.exceptions.HTTPError as error:
        status_code = error.response.status_code
        raise RuntimeError(
            f"API returned HTTP {status_code}."
        ) from error

    except requests.exceptions.RequestException as error:
        raise RuntimeError(f"API request failed: {error}") from error



if __name__ == "__main__":
    request_json("GET", "posts", None, "id=1")