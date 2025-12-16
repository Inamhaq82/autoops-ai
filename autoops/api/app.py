from fastapi import FastAPI

def create_app() -> FastAPI:
    app = FastAPI(title="AutoOps AI")
    return app
