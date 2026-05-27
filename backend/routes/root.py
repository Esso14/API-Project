from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from datetime import datetime

router = APIRouter()

@router.get("/", response_class=HTMLResponse, tags=["Root"])
async def root():
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")

    return f"""
    <html>
        <head>
            <title>MyTutorium API</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    background: #f5f5f5;
                    padding: 40px;
                    color: #333;
                }}
                .container {{
                    max-width: 600px;
                    margin: auto;
                    background: white;
                    padding: 30px;
                    border-radius: 12px;
                    box-shadow: 0 4px 12px rgba(0,0,0,0.1);
                }}
                h1 {{
                    color: #4CAF50;
                }}
                a {{
                    color: #4CAF50;
                    text-decoration: none;
                }}
                .meta {{
                    margin-top: 20px;
                    font-size: 0.9rem;
                    color: #777;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Welcome to MyTutorium API</h1>
                <p>Die API läuft erfolgreich und ist bereit Anfragen zu verarbeiten.</p>

                <h3>Nützliche Links</h3>
                <ul>
                    <li><a href="/docs">Swagger UI</a></li>
                    <li><a href="/redoc">ReDoc Dokumentation</a></li>
                    <li><a href="/health/db">MongoDB Health Check</a></li>
                </ul>

                <div class="meta">
                    <p>Version: 1.0.0</p>
                    <p>Serverzeit: {timestamp}</p>
                </div>
            </div>
        </body>
    </html>
    """
