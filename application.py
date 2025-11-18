"""Entry point for the FastAPI app.

Run:
    pip install -r requirements.txt
    cp .env.example .env  # then edit .env with your DB credentials
    uvicorn application:app --reload --port 8000

"""
from fastapi import FastAPI
from app.api import router as api_router

app = FastAPI(title='PHLC Ingestion API')

app.include_router(api_router, prefix='/api')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run('application:app', host='0.0.0.0', port=8000, reload=True)
