from fastapi import FastAPI

app = FastAPI(
    title = 'FastAPI Auth Demo',
    description = 'A REST API with JWT and OAuth2 authentication',
    version = '0.1.0',
)

@app.get('/', tags = ['Health'])
def health_check():
    return {'status': 'okay','message': 'API is running'}