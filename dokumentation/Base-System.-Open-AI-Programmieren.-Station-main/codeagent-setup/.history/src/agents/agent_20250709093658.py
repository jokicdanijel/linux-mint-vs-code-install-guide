from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def dashboard():
    return """
    <!DOCTYPE html>
    <html lang='de'>
    <head>
        <meta charset='UTF-8'>
        <meta name='viewport' content='width=device-width, initial-scale=1.0'>
        <title>CodeAgent Dashboard</title>
        <style>
            body { background: #181a1b; color: #f3f3f3; font-family: 'Segoe UI', Arial, sans-serif; margin: 0; }
            .container { max-width: 600px; margin: 80px auto; background: #23272a; border-radius: 12px; box-shadow: 0 4px 24px #0008; padding: 32px; text-align: center; }
            h1 { color: #00e676; margin-bottom: 0.5em; }
            p { color: #bdbdbd; }
            .status { margin: 2em 0; font-size: 1.2em; }
            .btn { background: #00e676; color: #181a1b; border: none; border-radius: 6px; padding: 0.7em 2em; font-size: 1em; cursor: pointer; transition: background 0.2s; }
            .btn:hover { background: #00c853; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>CodeAgent 6.0 Dashboard</h1>
            <div class="status">Status: <b style='color:#00e676'>Online</b></div>
            <p>Willkommen beim CodeAgent!<br>Das System läuft erfolgreich.<br><br>Weitere Funktionen können hier integriert werden.</p>
            <button class="btn" onclick="location.reload()">Aktualisieren</button>
        </div>
    </body>
    </html>
    """
