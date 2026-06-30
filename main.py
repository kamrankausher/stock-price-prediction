from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from src.predict import run_prediction

app = FastAPI(title="Stock Predictor API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files for frontend
app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/")
def read_root():
    return FileResponse("frontend/index.html")

@app.get("/api/predict")
def predict_stock(ticker: str = "AAPL", period: str = "5y"):
    try:
        # Call the separated prediction pipeline
        result = run_prediction(ticker, period)
        return result
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error occurred.")

if __name__ == "__main__":
    import uvicorn
    print("\nStarting server at http://127.0.0.1:8000\n")
    uvicorn.run(app, host="127.0.0.1", port=8000)
