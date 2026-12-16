from fastapi import FastAPI
app=FastAPI(title='recon-agent')
@app.get('/api/health')
def h(): return {'status':'ok','node':'recon-agent'}
