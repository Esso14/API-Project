from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from datetime import datetime

router = APIRouter()

@router.get("/", response_class=HTMLResponse, tags=["Root"])
async def root():
    timestamp = datetime.utcnow().isoformat()

    return f"""
    <html>
        <head>
            <title>MyTutorium API</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Arial, sans-serif;
                    margin: 0;
                    padding: 0;
                    background-color: var(--bg);
                    color: var(--text);
                    transition: background 0.3s, color 0.3s;
                }}

                :root {{
                    --bg: #f5f5f5;
                    --text: #333;
                    --card-bg: #ffffff;
                    --primary: #4CAF50;
                }}

                .dark {{
                    --bg: #1e1e1e;
                    --text: #e0e0e0;
                    --card-bg: #2c2c2c;
                    --primary: #81C784;
                }}

                .container {{
                    max-width: 700px;
                    margin: 60px auto;
                    background: var(--card-bg);
                    padding: 40px;
                    border-radius: 16px;
                    box-shadow: 0 4px 20px rgba(0,0,0,0.15);
                    text-align: center;
                }}

                img {{
                    width: 120px;
                    margin-bottom: 20px;
                }}

                h1 {{
                    color: var(--primary);
                    margin-bottom: 10px;
                }}

                .btn {{
                    display: inline-block;
                    margin: 10px;
                    padding: 12px 22px;
                    background: var(--primary);
                    color: white;
                    border-radius: 8px;
                    text-decoration: none;
                    font-weight: bold;
                    transition: 0.2s;
                }}

                .btn:hover {{
                    opacity: 0.85;
                }}

                .toggle {{
                    margin-top: 25px;
                    cursor: pointer;
                    font-size: 0.9rem;
                    color: var(--primary);
                }}

                .meta {{
                    margin-top: 25px;
                    font-size: 0.85rem;
                    opacity: 0.7;
                }}

                select {{
                    margin-top: 20px;
                    padding: 8px 12px;
                    border-radius: 6px;
                    border: 1px solid #ccc;
                    background: var(--card-bg);
                    color: var(--text);
                }}
            </style>
        </head>

        <body>
            <div class="container" id="container">

                <img src="https://upload.wikimedia.org/wikipedia/commons/3/3f/Logo_placeholder.png" alt="Logo">

                <h1>Welcome to MyTutorium API</h1>
                <p>Die API läuft erfolgreich und ist bereit Anfragen zu verarbeiten.</p>

                <a class="btn" href="/docs">Swagger UI</a>
                <a class="btn" href="/redoc">ReDoc</a>
                <a class="btn" href="/health/db">Health Check</a>

                <div class="toggle" id="themeToggle" onclick="toggleTheme()">
                    🌙 Dark Mode umschalten
                </div>

                <select id="languageSelect" onchange="updateTime()">
                    <option value="de">Deutsch</option>
                    <option value="en">English</option>
                    <option value="fr">Français</option>
                </select>

                <div class="meta">
                    Version: 1.0.0<br>
                    <span id="timeDisplay"></span>
                </div>
            </div>

            <script>
                const timestamp = "{timestamp}";

                function toggleTheme() {{
                    document.body.classList.toggle("dark");
                    const toggle = document.getElementById("themeToggle");

                    if (document.body.classList.contains("dark")) {{
                        toggle.textContent = "☀️ Light Mode umschalten";
                    }} else {{
                        toggle.textContent = "🌙 Dark Mode umschalten";
                    }}
                }}

                function updateTime() {{
                    const lang = document.getElementById("languageSelect").value;
                    const date = new Date(timestamp);

                    const formatted = date.toLocaleString(lang, {{
                        weekday: "long",
                        year: "numeric",
                        month: "long",
                        day: "numeric",
                        hour: "2-digit",
                        minute: "2-digit",
                        second: "2-digit"
                    }});

                    document.getElementById("timeDisplay").textContent = formatted;
                }}

                updateTime();
            </script>
        </body>
    </html>
    """
