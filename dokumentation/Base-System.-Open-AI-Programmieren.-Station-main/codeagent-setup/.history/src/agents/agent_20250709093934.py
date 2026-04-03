from fastapi import FastAPI, Request, Form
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
            textarea { width: 100%; min-height: 100px; border-radius: 6px; border: 1px solid #444; background: #23272a; color: #f3f3f3; padding: 10px; margin-bottom: 1em; font-size: 1em; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>CodeAgent 6.0 Dashboard</h1>
            <div class="status">Status: <b style='color:#00e676'>Online</b></div>
            <p>Willkommen beim CodeAgent!<br>Das System läuft erfolgreich.<br><br>Geben Sie unten Ihren Python-Code ein:</p>
            <form method="post" action="/run_code">
                <textarea name="code" placeholder="Hier Python-Code eingeben..."></textarea>
                <br>
                <button class="btn" type="submit">Code ausführen</button>
            </form>
        </div>
    </body>
    </html>
    """


@app.post("/run_code", response_class=HTMLResponse)
def run_code(code: str = Form(...)):
    try:
        # Achtung: eval/exec ist unsicher! Hier nur als Demo.
        local_vars = {}
        exec(code, {}, local_vars)
        output = local_vars.get(
            "result", "Kein Rückgabewert (nutze z.B. result = ... im Code)"
        )
    except Exception as e:
        output = f"Fehler: {e}"
    return f"""
    <html><body style='background:#181a1b;color:#f3f3f3;font-family:Segoe UI,Arial,sans-serif;'>
    <div class='container' style='max-width:600px;margin:80px auto;background:#23272a;border-radius:12px;box-shadow:0 4px 24px #0008;padding:32px;text-align:center;'>
    <h1>CodeAgent 6.0 Dashboard</h1>
    <div class='status'>Status: <b style='color:#00e676'>Online</b></div>
    <p>Ergebnis der Ausführung:</p>
    <pre style='background:#111;padding:1em;border-radius:6px;text-align:left;'>{output}</pre>
    <a href='/' class='btn' style='display:inline-block;margin-top:2em;background:#00e676;color:#181a1b;padding:0.7em 2em;border-radius:6px;text-decoration:none;'>Zurück</a>
    </div></body></html>
    """
