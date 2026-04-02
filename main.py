
from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

FINNHUB_API_KEY = "d77b0t9r01qp6afkv45gd77b0t9r01qp6afkv460"

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/quote")
def get_quote(symbol: str):
    url = "https://finnhub.io/api/v1/quote"
    params = {
        "symbol": symbol,
        "token": FINNHUB_API_KEY
    }

    try:
        r = requests.get(url, params=params, timeout=20)
        print("Finnhub status:", r.status_code)
        print("Finnhub response:", r.text)

        r.raise_for_status()
        data = r.json()

        return {
            "symbol": symbol.upper(),
            "price": data.get("c"),
            "open": data.get("o"),
            "high": data.get("h"),
            "low": data.get("l"),
            "previousClose": data.get("pc")
        }

    except requests.exceptions.HTTPError:
        raise HTTPException(status_code=502, detail=f"Finnhub HTTP error: {r.status_code} - {r.text}")
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Request failed: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Server error: {str(e)}")