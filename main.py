from fastapi import FastAPI

app = FastAPI(title="WebHook-Relay")

@app.get("/healthy")
def health_check()-> dict[str,str]:
    return {"status":"ok"}