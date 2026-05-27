from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from datetime import datetime

router = APIRouter()

@router.get("/", response_class=HTMLResponse)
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
            
            .topbar {{
                width: 100%;
                display: flex;
                justify-content: flex-end;
                padding: 15px 25px;
                box-sizing: border-box;
            }}
            
            .topbar select {{
                padding: 8px 12px;
                border-radius: 6px;
                border: 1px solid #ccc;
                background: var(--card-bg);
                color: var(--text);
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

            select {{
                margin-top: 20px;
                padding: 8px 12px;
                border-radius: 6px;
                border: 1px solid #ccc;
                background: var(--card-bg);
                color: var(--text);
            }}

            .meta {{
                margin-top: 25px;
                font-size: 0.85rem;
                opacity: 0.7;
            }}
            
            .topbar {{
                width: 100%;
                display: flex;
                justify-content: flex-end;
                padding: 15px 25px;
                box-sizing: border-box;
            }}
            
            .topbar-icons {{
                display: flex;
                align-items: center;
                gap: 15px;
            }}
            
            .icon {{
                font-size: 1.4rem;
                cursor: pointer;
                transition: opacity 0.2s;
            }}
            
            .icon:hover {{
                opacity: 0.7;
            }}
            
            .topbar select {{
                padding: 6px 10px;
                border-radius: 6px;
                border: 1px solid #ccc;
                background: var(--card-bg);
                color: var(--text);
            }}

        </style>
    </head>

    <body>
    

    
        <div class="container">
        
            <div class="topbar">
            
                <div class="topbar-icons">
                    <select id="languageSelect" onchange="setLanguage(this.value)">
                        <option value="de">🇩🇪 Deutsch</option>
                        <option value="en">🇬🇧 English</option>
                        <option value="fr">🇫🇷 Français</option>
                    </select>
                    
                    <!-- <span class="icon" onclick="toggleTheme()" id="themeIcon">🌙</span> -->
                    
                </div>
            </div>

            <img src="https://upload.wikimedia.org/wikipedia/commons/3/3f/Logo_placeholder.png">

            <h1 data-i18n="title">Welcome to MyTutorium API</h1>
            <p data-i18n="subtitle">Die API läuft erfolgreich und ist bereit Anfragen zu verarbeiten.</p>

            <a class="btn" href="/docs" data-i18n="swagger">Swagger UI</a>
            <a class="btn" href="/redoc" data-i18n="redoc">ReDoc</a>
            <a class="btn" href="/health/db" data-i18n="health">Health Check</a>

            <div class="toggle" id="themeToggle" onclick="toggleTheme()" data-i18n="darkmode">
                🌙 Dark Mode umschalten
            </div>

            <div class="meta">
                <span data-i18n="version">Version: 1.0.0</span><br>
                <span id="timeDisplay"></span>
            </div>
        </div>

        <script>
            const timestamp = "{timestamp}";

            const translations = {{
                de: {{
                    title: "Willkommen zur MyTutorium API",
                    subtitle: "Die API läuft erfolgreich und ist bereit Anfragen zu verarbeiten.",
                    swagger: "Swagger UI",
                    redoc: "ReDoc Dokumentation",
                    health: "Health Check",
                    darkmode: "🌙 Dark Mode umschalten",
                    lightmode: "☀️ Hell Mode umschalten",
                    version: "Version: 1.0.0"
                }},
                en: {{
                    title: "Welcome to the MyTutorium API",
                    subtitle: "The API is running successfully and ready to handle requests.",
                    swagger: "Swagger UI",
                    redoc: "ReDoc Documentation",
                    health: "Health Check",
                    darkmode: "🌙 Enable Dark Mode",
                    lightmode: "☀️ Enable Light Mode",
                    version: "Version: 1.0.0"
                }},
                fr: {{
                    title: "Bienvenue sur l'API MyTutorium",
                    subtitle: "L'API fonctionne correctement et est prête à traiter les requêtes.",
                    swagger: "Swagger UI",
                    redoc: "Documentation ReDoc",
                    health: "Vérification du système",
                    darkmode: "🌙 Activer le mode sombre",
                    lightmode: "☀️ Activer le mode clair",
                    version: "Version : 1.0.0"
                }}
            }};

            function setLanguage(lang) {{
                document.querySelectorAll("[data-i18n]").forEach(el => {{
                    const key = el.getAttribute("data-i18n");
                    el.textContent = translations[lang][key];
                }});
                updateTime(lang);
            }}

            function updateTime(lang) {{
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

            function toggleTheme() {{
                document.body.classList.toggle("dark");
                const lang = document.getElementById("languageSelect").value;
                const toggle = document.getElementById("themeToggle");
                const icon = document.getElementById("themeIcon");

                if (document.body.classList.contains("dark")) {{
                    toggle.textContent = translations[lang].lightmode;
                    icon.textContent = "☀️";
                }} else {{
                    toggle.textContent = translations[lang].darkmode;
                    icon.textContent = "🌙";
                }}
            }}

            setLanguage("de");
        </script>
    </body>
    </html>
    """
