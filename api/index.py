from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Your original logic
def function1(txt, pat, m, n):
    for i in range(m - n + 1):
        if txt[i:i+n] == pat:
            return i
    return -1


class Request(BaseModel):
    text: str
    pattern: str


@app.post("/search")
def search(req: Request):
    txt = req.text
    pat = req.pattern

    return {
        "result": function1(txt, pat, len(txt), len(pat))
    }