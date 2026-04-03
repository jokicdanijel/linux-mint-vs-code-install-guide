import os
from datetime import datetime

MEMORY_DIR = os.path.expanduser(
    "~/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard/dokumentation/memory/entries"
)
os.makedirs(MEMORY_DIR, exist_ok=True)

scenes = [
    # 126
    {
        "filename": "prompt_forecast",
        "title": "Forecast erstellen",
        "content": """
# Forecast erstellen

**Zweck:**  
Prognose von Projektfortschritt, Budget, Risiken und Ressourcen auf Basis aktueller Trends.

**KI/Automation:**  
- Automatisierte Trend-Analyse
- What-if-Simulationen

**Checkliste:**  
- [x] Forecast-Daten gesammelt
- [x] Prognose erstellt
- [x] Abgleich mit Realität durchgeführt
"""
    },
    # 127
    {
        "filename": "prompt_queue_management",
        "title": "Warteschlangenmanagement",
        "content": """
# Warteschlangenmanagement

**Zweck:**  
Verwaltung und Protokollierung von Aufgaben-, Service- und Support-Warteschlangen im Projekt.

**KI/Automation:**  
- Priorisierung und Load-Balancing
- Auto-Reminder

**Checkliste:**  
- [x] Aufgaben eingereiht
- [x] Status aktualisiert
- [x] Engpässe gemeldet
"""
    },
    # 128
    {
        "filename": "prompt_cross_functional_collab",
        "title": "Funktionsübergreifende Zusammenarbeit",
        "content": """
# Funktionsübergreifende Zusammenarbeit

**Zweck:**  
Nachweis und Förderung der Zusammenarbeit zwischen Teams und Abteilungen.

**KI-Nutzen:**  
- Kollaborationsanalyse
- Verbesserungsvorschläge

**Checkliste:**  
- [x] Teammitglieder zugeordnet
- [x] Austausch dokumentiert
- [x] Feedback umgesetzt
"""
    },
    # 129
    {
        "filename": "prompt_retrospective",
        "title": "Retrospektive",
        "content": """
# Retrospektive

**Zweck:**  
Durchführung und Dokumentation von Retrospektiven (Lessons Learned, Verbesserungen, Stimmungen).

**KI/Automation:**  
- Automatisierte Auswertung
- Follow-up-Tracking

**Checkliste:**  
- [x] Meeting durchgeführt
- [x] Ergebnisse dokumentiert
- [x] Maßnahmen abgeleitet
"""
    },
    # 130
    {
        "filename": "prompt_architecture_decisions",
        "title": "Architekturentscheidungen dokumentieren",
        "content": """
# Architekturentscheidungen dokumentieren

**Zweck:**  
Festhalten aller wesentlichen Architekturentscheidungen, Alternativen und Begründungen.

**KI-Funktion:**  
- Entscheidungsprotokoll
- Nachvollziehbarkeit für Folgeprojekte

**Checkliste:**  
- [x] Entscheidung getroffen
- [x] Alternativen dokumentiert
- [x] Begründung festgehalten
"""
    },
    # 131
    {
        "filename": "prompt_goal_achievement",
        "title": "Zielerreichungsgrad messen",
        "content": """
# Zielerreichungsgrad messen

**Zweck:**  
Bewertung, inwieweit definierte Projektziele erreicht wurden.

**KI-Nutzen:**  
- Ziel-Monitoring
- Automatischer Soll-Ist-Abgleich

**Checkliste:**  
- [x] Ziele festgelegt
- [x] Ergebnisse erfasst
- [x] Abweichungen analysiert
"""
    },
    # 132
    {
        "filename": "prompt_test_environment_management",
        "title": "Testumgebung verwalten",
        "content": """
# Testumgebung verwalten

**Zweck:**  
Aufbau, Pflege und Dokumentation der Testumgebungen inkl. Konfiguration, Testdaten und Zugriffsrechte.

**KI/Automation:**  
- Automatische Bereitstellung
- Statusprüfung

**Checkliste:**  
- [x] Umgebung erstellt
- [x] Konfiguration dokumentiert
- [x] Zugriff geprüft
"""
    },
    # 133
    {
        "filename": "prompt_innovation_workshop",
        "title": "Innovationsworkshop dokumentieren",
        "content": """
# Innovationsworkshop dokumentieren

**Zweck:**  
Durchführung und Auswertung von Innovationsworkshops (Ideenfindung, Prototyping, Auswahl).

**KI-Nutzen:**  
- Ideensammlung
- Bewertungs- und Auswahlprozess

**Checkliste:**  
- [x] Workshop durchgeführt
- [x] Ideen gesammelt
- [x] Ergebnisse dokumentiert
"""
    },
    # 134
    {
        "filename": "prompt_data_governance",
        "title": "Data-Governance-Protokoll",
        "content": """
# Data-Governance-Protokoll

**Zweck:**  
Nachweis aller Maßnahmen zur regelkonformen Datenverwaltung (Policies, Verantwortliche, Prozesse).

**KI-Funktion:**  
- Policy-Prüfung
- Audit-Report

**Checkliste:**  
- [x] Policies dokumentiert
- [x] Verantwortliche benannt
- [x] Prozesse geprüft
"""
    },
    # 135
    {
        "filename": "prompt_scalability_test",
        "title": "Skalierbarkeit testen",
        "content": """
# Skalierbarkeit testen

**Zweck:**  
Durchführung und Dokumentation von Skalierungstests für Systeme, Infrastruktur oder Prozesse.

**KI/Automation:**  
- Lasttest-Automation
- Engpass-Analyse

**Checkliste:**  
- [x] Testfälle definiert
- [x] Tests durchgeführt
- [x] Ergebnisse ausgewertet
"""
    },
    # 136
    {
        "filename": "prompt_user_satisfaction",
        "title": "Benutzerzufriedenheit erheben",
        "content": """
# Benutzerzufriedenheit erheben

**Zweck:**  
Durchführung und Auswertung von Nutzerbefragungen zur System- oder Servicezufriedenheit.

**KI/Automation:**  
- Automatische Umfrage-Auswertung
- Verbesserungsvorschläge

**Checkliste:**  
- [x] Umfrage durchgeführt
- [x] Ergebnisse analysiert
- [x] Maßnahmen definiert
"""
    },
    # 137
    {
        "filename": "prompt_audit_proof_storage",
        "title": "Revisionssichere Ablage nachweisen",
        "content": """
# Revisionssichere Ablage nachweisen

**Zweck:**  
Nachweis, dass alle Projektdokumente revisionssicher und unveränderbar abgelegt sind.

**KI/Automation:**  
- Manipulationsprüfung
- Audit-Log

**Checkliste:**  
- [x] Ablagesystem geprüft
- [x] Änderungen nachvollziehbar
- [x] Audit bestanden
"""
    },
    # 138
    {
        "filename": "prompt_competitor_analysis",
        "title": "Wettbewerbsanalyse",
        "content": """
# Wettbewerbsanalyse

**Zweck:**  
Analyse von Markttrends, Wettbewerbern und Benchmarking gegen relevante Unternehmen/Projekte.

**KI-Funktion:**  
- Automatische Datensammlung
- Trendvisualisierung

**Checkliste:**  
- [x] Wettbewerber identifiziert
- [x] Kennzahlen erfasst
- [x] Bericht erstellt
"""
    },
    # 139
    {
        "filename": "prompt_target_group_analysis",
        "title": "Zielgruppenanalyse",
        "content": """
# Zielgruppenanalyse

**Zweck:**  
Ermittlung und Beschreibung der Zielgruppen für Produkt, Service oder Projekt.

**KI-Nutzen:**  
- Analyse- und Segmentierungsvorschläge
- Feedbackauswertung

**Checkliste:**  
- [x] Zielgruppen definiert
- [x] Anforderungen dokumentiert
- [x] Maßnahmen abgeleitet
"""
    },
    # 140
    {
        "filename": "prompt_prioritization_matrix",
        "title": "Priorisierungsmatrix erstellen",
        "content": """
# Priorisierungsmatrix erstellen

**Zweck:**  
Entwicklung und Nachweis einer Matrix zur Priorisierung von Aufgaben, Features oder Projektrisiken.

**KI-Funktion:**  
- Automatische Sortierung
- Decision Support

**Checkliste:**  
- [x] Kriterien definiert
- [x] Matrix erstellt
- [x] Entscheidungen dokumentiert
"""
    },
    # 141
    {
        "filename": "prompt_prototype_dev",
        "title": "Prototypenentwicklung dokumentieren",
        "content": """
# Prototypenentwicklung dokumentieren

**Zweck:**  
Beschreibung und Auswertung von Prototypenentwicklungen und Testergebnissen.

**KI/Automation:**  
- Fortschritts- und Feedbacktracking
- Automatischer Statusbericht

**Checkliste:**  
- [x] Prototyp entwickelt
- [x] Testergebnis dokumentiert
- [x] Folgeentscheidung festgehalten
"""
    },
    # 142
    {
        "filename": "prompt_api_usage_stats",
        "title": "API-Usage-Statistik",
        "content": """
# API-Usage-Statistik

**Zweck:**  
Erhebung und Analyse der Nutzung aller APIs (Zugriffe, Fehler, Last, Trends).

**KI-Funktion:**  
- Automatisches Monitoring
- Anomalie-Erkennung

**Checkliste:**  
- [x] Daten gesammelt
- [x] Auswertung erstellt
- [x] Anomalien gemeldet
"""
    },
    # 143
    {
        "filename": "prompt_performance_tuning",
        "title": "Performance-Tuning protokollieren",
        "content": """
# Performance-Tuning protokollieren

**Zweck:**  
Maßnahmen zur Leistungsoptimierung des Systems dokumentieren (Vorher/Nachher-Vergleich).

**KI/Automation:**  
- Metrik-Erhebung
- Best-Practice-Vorschläge

**Checkliste:**  
- [x] Tuning-Maßnahmen umgesetzt
- [x] Erfolg gemessen
- [x] Bericht erstellt
"""
    },
    # 144
    {
        "filename": "prompt_sprint_planning",
        "title": "Sprint-Planung dokumentieren",
        "content": """
# Sprint-Planung dokumentieren

**Zweck:**  
Festhalten der Planung, Ziele und Tasks für jeden Sprint (Scrum/Kanban).

**KI-Funktion:**  
- Backlog-Priorisierung
- Statusüberblick

**Checkliste:**  
- [x] Ziele gesetzt
- [x] Tasks verteilt
- [x] Sprint gestartet
"""
    },
    # 145
    {
        "filename": "prompt_regression_analysis",
        "title": "Regressionsanalyse",
        "content": """
# Regressionsanalyse

**Zweck:**  
Auswertung und Dokumentation von Regressionstests, Fehlererkennung durch neue Änderungen.

**KI/Automation:**  
- Automatische Regressionserkennung
- Fehleranalyse

**Checkliste:**  
- [x] Tests durchgeführt
- [x] Fehler gemeldet
- [x] Lösung dokumentiert
"""
    },
    # 146
    {
        "filename": "prompt_cicd_pipeline",
        "title": "CI/CD-Pipeline dokumentieren",
        "content": """
# CI/CD-Pipeline dokumentieren

**Zweck:**  
Beschreibung und Nachweis der Continuous-Integration/Deployment-Prozesse.

**KI-Nutzen:**  
- Build-Statusüberwachung
- Fehler-/Warnprotokolle

**Checkliste:**  
- [x] Pipeline definiert
- [x] Status überwacht
- [x] Störungen dokumentiert
"""
    },
    # 147
    {
        "filename": "prompt_experiment_tracking",
        "title": "Experiment-Tracking",
        "content": """
# Experiment-Tracking

**Zweck:**  
Protokollierung aller Experimente im Projekt (Hypothesen, Ergebnisse, Learnings).

**KI-Funktion:**  
- Auto-Report
- Ergebnisvergleich

**Checkliste:**  
- [x] Experiment geplant
- [x] Ergebnis dokumentiert
- [x] Erkenntnisse festgehalten
"""
    },
    # 148
    {
        "filename": "prompt_incident_review",
        "title": "Incident-Review",
        "content": """
# Incident-Review

**Zweck:**  
Nachbetrachtung und Auswertung von Störungen, Lessons Learned, Verbesserungen.

**KI/Automation:**  
- Trendanalyse
- Verbesserungsmaßnahmen

**Checkliste:**  
- [x] Incident analysiert
- [x] Learnings dokumentiert
- [x] Maßnahmen definiert
"""
    },
    # 149
    {
        "filename": "prompt_deliverable_scope",
        "title": "Lieferumfang dokumentieren",
        "content": """
# Lieferumfang dokumentieren

**Zweck:**  
Nachweis, welche Leistungen und Artefakte final geliefert wurden (Soll/Ist-Vergleich).

**KI-Funktion:**  
- Auto-Checklistengenerierung
- Abweichungsanalyse

**Checkliste:**  
- [x] Soll/Ist dokumentiert
- [x] Abweichung gemeldet
- [x] Freigabe erteilt
"""
    },
    # 150
    {
        "filename": "prompt_final_presentation",
        "title": "Abschlusspräsentation",
        "content": """
# Abschlusspräsentation

**Zweck:**  
Dokumentation und Ablage der finalen Präsentation mit Kernergebnissen, Learnings und Ausblick.

**KI/Automation:**  
- Präsentationslog
- Feedbacksammlung

**Checkliste:**  
- [x] Präsentation gehalten
- [x] Dokumentation abgelegt
- [x] Feedback integriert
"""
    }
]

now = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")

for idx, scene in enumerate(scenes, 126):
    timestamp = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")
    fname = f"{scene['filename']}_{timestamp}.md"
    content = scene['content'].replace("{now}", timestamp)
    with open(os.path.join(MEMORY_DIR, fname), "w", encoding="utf-8") as f:
        f.write(f"# {scene['title']}\n")
        f.write(content.strip() + "\n\n")
        f.write(f"---\n\n**Szene:** {idx} / 150\n**Dateiname:** {fname}\n**Erstellt am:** {timestamp}\n**Pfad:** {MEMORY_DIR}/{fname}\n")

print(f"✅ 25 KI-fähige Memory-Dateien (Szene 126–150) erzeugt in: {MEMORY_DIR}")
