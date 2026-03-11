# 🚀 Dynamisches Portfolio-System (FastAPI)

Dieses Projekt ist eine moderne, webbasierte Portfolio-Anwendung, die auf dem **FastAPI-Framework** basiert. Es wurde mit einem Fokus auf die Trennung von Daten (JSON) und Benutzeroberfläche (Jinja2) entwickelt, um eine saubere Software-Architektur zu gewährleisten.

## 🛠 Technologien & Tools
- **Backend:** Python 3.10+ & FastAPI
- **Frontend:** Server-Side Rendering (SSR) mit **Jinja2** Templates
- **Data:** JSON-basierte Datenstruktur (Decoupling von Code und Inhalt)
- **Styling:** Custom CSS3 & Responsive Design
- **Interaktivität:** Vanilla JavaScript für dynamische DOM-Manipulation

## 📂 Projektstruktur
Um eine hohe Wartbarkeit zu garantieren, ist das Projekt wie folgt strukturiert:

- 📄 `main.py`: Zentrale API-Logik, Routing und Template-Konfiguration.
- 📁 `data.json`: Die "Single Source of Truth" für alle Profilinformationen.
- 📁 `static/`: Enthält Assets wie CSS-Stylesheets und interaktive JavaScript-Logik.
- 📁 `templates/`: HTML-Struktur basierend auf der Jinja2-Template-Engine.

## 🚀 Installation & Start
Um das Projekt lokal auszuführen, folgen Sie diesen Schritten:

1. **Abhängigkeiten installieren:**
   ```bash
   pip install -r requirements.txt

2. **Server starten:**
   ```bash
   uvicorn main:app --reload

Der Server ist nun unter http://127.0.0.1:8000 erreichbar.

👨‍💻 Über dieses Projekt
Dieses Projekt dient als technisches Portfolio für einen Informatikingenieur. Es demonstriert die praktische Implementierung von RESTful-Prinzipien, effizientes statisches Dateihandling und die Arbeit mit modernen Python-Web-Frameworks in einer professionellen Entwicklungsumgebung.

Entwickelt von Mustafa Kemal - 2026
