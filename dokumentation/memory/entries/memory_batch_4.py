import os
from datetime import datetime

MEMORY_DIR = os.path.expanduser(
    "~/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard/dokumentation/memory/entries"
)
os.makedirs(MEMORY_DIR, exist_ok=True)

scenes = [
    # 76
    {
        "filename": "prompt_cost_transparency",
        "title": "Kostentransparenz herstellen",
        "content": """
# Kostentransparenz herstellen

**Zweck:**  
Dokumentation aller direkten und indirekten Kosten, Aufwände und Nebenkosten im Projekt.

**KI-/Automation:**  
- Automatische Erfassung von Ausgaben
- Vergleich mit Budget/Forecast
- Kostenanalyse für Optimierungen

**Checkliste:**  
- [x] Kostenquellen erfasst
- [x] Transparenzbericht erstellt
- [x] Abweichungen gemeldet
"""
    },
    # 77
    {
        "filename": "prompt_delivery_monitoring",
        "title": "Lieferterminüberwachung",
        "content": """
# Lieferterminüberwachung

**Zweck:**  
Überwachung, Nachweis und Eskalation aller Liefertermine, Deadlines und Milestones im Projekt.

**KI/Automation:**  
- Automatische Erinnerungen
- Abweichungsanalyse
- Eskalationsstufen und Statusberichte

**Checkliste:**  
- [x] Termine eingetragen
- [x] Überwachung aktiv
- [x] Verzögerungen dokumentiert
"""
    },
    # 78
    {
        "filename": "prompt_maturity_assessment",
        "title": "Reifegradbewertung",
        "content": """
# Reifegradbewertung

**Zweck:**  
Bewertung des Projekt-, System- oder Prozessreifegrads (z. B. Go-Live-Fähigkeit, Maturity-Level).

**KI-Nutzen:**  
- Automatisierte Maturity-Bewertung
- Vorschläge für nächste Reifegradstufe

**Checkliste:**  
- [x] Kriterien definiert
- [x] Bewertung durchgeführt
- [x] Bericht erstellt
"""
    },
    # 79
    {
        "filename": "prompt_project_success_metrics",
        "title": "Projekterfolg messen",
        "content": """
# Projekterfolg messen

**Zweck:**  
Festlegung, Erhebung und Auswertung der Erfolgskennzahlen (KPIs) für das Projekt.

**KI-Features:**  
- KPI-Automation
- Zielerreichungsgrad, Frühwarnsystem

**Checkliste:**  
- [x] KPIs definiert
- [x] Messung erfolgt
- [x] Auswertung dokumentiert
"""
    },
    # 80
    {
        "filename": "prompt_sustainability_management",
        "title": "Nachhaltigkeitsmanagement",
        "content": """
# Nachhaltigkeitsmanagement

**Zweck:**  
Erfassung, Steuerung und Optimierung nachhaltiger Praktiken (Ressourcenschonung, Umweltziele) im Projekt.

**KI-Unterstützung:**  
- Erkennung von Einsparpotenzialen
- Automatisierte Nachhaltigkeitsberichte

**Checkliste:**  
- [x] Ziele festgelegt
- [x] Maßnahmen definiert
- [x] Bericht erstellt
"""
    },
    # 81
    {
        "filename": "prompt_process_automation",
        "title": "Prozessautomatisierung dokumentieren",
        "content": """
# Prozessautomatisierung dokumentieren

**Zweck:**  
Nachweis aller automatisierten Abläufe, Workflows und Skripte im Projekt.

**KI-Nutzen:**  
- Automation Map
- Auto-Update bei Workflow-Änderungen

**Checkliste:**  
- [x] Workflows dokumentiert
- [x] Trigger definiert
- [x] Erfolge/Nutzen festgehalten
"""
    },
    # 82
    {
        "filename": "prompt_test_data_management",
        "title": "Testdatenmanagement",
        "content": """
# Testdatenmanagement

**Zweck:**  
Dokumentation, Erstellung und Löschung aller Testdaten unter Beachtung von Datenschutz und Konsistenz.

**KI/Automation:**  
- Automatisiertes Generieren & Bereinigen
- Datenklassifizierung

**Checkliste:**  
- [x] Testdaten angelegt
- [x] Datenlöschung dokumentiert
- [x] Datenschutz geprüft
"""
    },
    # 83
    {
        "filename": "prompt_interface_change_log",
        "title": "Schnittstellenänderungen protokollieren",
        "content": """
# Schnittstellenänderungen protokollieren

**Zweck:**  
Festhalten aller Änderungen an APIs, Integrationen und Datenformaten.

**KI-Funktionen:**  
- Change-Detection
- Auto-Dokumentation und Diff-Report

**Checkliste:**  
- [x] Änderung erkannt
- [x] Diff erstellt
- [x] Kommunikation an Stakeholder
"""
    },
    # 84
    {
        "filename": "prompt_service_transition",
        "title": "Service-Transition begleiten",
        "content": """
# Service-Transition begleiten

**Zweck:**  
Planung und Dokumentation des Übergangs von Projektergebnissen in den operativen Betrieb.

**KI-Nutzen:**  
- Automatische Übergabeprotokolle
- Checklistengenerierung

**Checkliste:**  
- [x] Übergabe vorbereitet
- [x] Verantwortliche benannt
- [x] Lessons Learned festgehalten
"""
    },
    # 85
    {
        "filename": "prompt_operations_docs",
        "title": "Betriebsdokumentation pflegen",
        "content": """
# Betriebsdokumentation pflegen

**Zweck:**  
Laufende Aktualisierung und Auditierung aller relevanten Betriebsdokumente für Support, Betrieb, Service.

**KI-Funktionen:**  
- Auto-Erkennung veralteter Dokumente
- Versionsmanagement

**Checkliste:**  
- [x] Doku aktuell
- [x] Änderungslog gepflegt
- [x] Review-Status gesetzt
"""
    },
    # 86
    {
        "filename": "prompt_capacity_management",
        "title": "Kapazitätsmanagement",
        "content": """
# Kapazitätsmanagement

**Zweck:**  
Ermittlung, Steuerung und Dokumentation des Ressourcenbedarfs für alle Projektphasen.

**KI/Automation:**  
- Forecast-Funktion
- Automatische Ressourcenzuteilung

**Checkliste:**  
- [x] Kapazitäten geplant
- [x] Abgleich erfolgt
- [x] Engpässe gemeldet
"""
    },
    # 87
    {
        "filename": "prompt_responsibility_matrix",
        "title": "Verantwortlichkeiten festhalten",
        "content": """
# Verantwortlichkeiten festhalten

**Zweck:**  
Dokumentation aller Zuständigkeiten und Rollen (RACI-Matrix).

**Automation:**  
- Auto-Erstellung bei Rollenwechsel
- Nachweis für Audit

**Checkliste:**  
- [x] Matrix aktuell
- [x] Änderungen dokumentiert
- [x] Transparenz für alle
"""
    },
    # 88
    {
        "filename": "prompt_knowledge_base",
        "title": "Wissensdatenbank erweitern",
        "content": """
# Wissensdatenbank erweitern

**Zweck:**  
Sammlung, Pflege und Strukturierung von Fachwissen, How-Tos, Troubleshooting und Best Practices.

**KI-Funktionen:**  
- Suchfunktion, FAQ, Auto-Update

**Checkliste:**  
- [x] Neue Einträge hinzugefügt
- [x] Dubletten entfernt
- [x] Nutzerfeedback eingepflegt
"""
    },
    # 89
    {
        "filename": "prompt_penalty_log",
        "title": "Vertragsstrafen dokumentieren",
        "content": """
# Vertragsstrafen dokumentieren

**Zweck:**  
Lückenloser Nachweis aller vereinbarten und fälligen Vertragsstrafen, inkl. Begründung und Bearbeitung.

**KI/Automation:**  
- Automatische Fristenüberwachung
- Eskalationsmechanismus

**Checkliste:**  
- [x] Strafe erfasst
- [x] Begründung dokumentiert
- [x] Bearbeitung abgeschlossen
"""
    },
    # 90
    {
        "filename": "prompt_resource_request",
        "title": "Ressourcenbedarf melden",
        "content": """
# Ressourcenbedarf melden

**Zweck:**  
Dokumentation, Freigabe und Tracking aller Anfragen zu zusätzlichem Ressourcenbedarf (Personal, Hardware, Tools).

**KI/Automation:**  
- Bedarfserkennung aus Projektfortschritt
- Freigabeprozess, Eskalation

**Checkliste:**  
- [x] Bedarf dokumentiert
- [x] Freigabe beantragt
- [x] Umsetzung geprüft
"""
    },
    # 91
    {
        "filename": "prompt_license_renewal",
        "title": "Lizenzverlängerung protokollieren",
        "content": """
# Lizenzverlängerung protokollieren

**Zweck:**  
Nachweis der rechtzeitigen Verlängerung/Erneuerung von Software- und Dienstlizenzen.

**KI/Automation:**  
- Fristüberwachung
- Automatische Erinnerungen

**Checkliste:**  
- [x] Verlängerung durchgeführt
- [x] Lizenznachweis archiviert
- [x] Audit-Log gepflegt
"""
    },
    # 92
    {
        "filename": "prompt_escalation_management",
        "title": "Eskalationsmanagement",
        "content": """
# Eskalationsmanagement

**Zweck:**  
Dokumentation aller Eskalationsfälle, Ursachen, Maßnahmen und Ergebnisse im Projekt.

**KI-Nutzen:**  
- Automatisches Eskalationstracking
- Status-Reporting und Lessons Learned

**Checkliste:**  
- [x] Fall dokumentiert
- [x] Maßnahmen eingeleitet
- [x] Ergebnis festgehalten
"""
    },
    # 93
    {
        "filename": "prompt_investment_planning",
        "title": "Investitionsplanung",
        "content": """
# Investitionsplanung

**Zweck:**  
Planung, Bewertung und Nachweis geplanter Investitionen (IT, Infrastruktur, Personal).

**KI/Automation:**  
- Kosten/Nutzen-Analyse
- Szenario-Rechnung

**Checkliste:**  
- [x] Investition angemeldet
- [x] Bewertung dokumentiert
- [x] Entscheidung gefällt
"""
    },
    # 94
    {
        "filename": "prompt_admin_audit_log",
        "title": "Audit-Log für Admin-Aktionen",
        "content": """
# Audit-Log für Admin-Aktionen

**Zweck:**  
Lückenlose Protokollierung aller administrativen Aktionen und Systemänderungen.

**KI-Funktion:**  
- Anomalie-Erkennung
- Reporting für Audits

**Checkliste:**  
- [x] Aktionen geloggt
- [x] Änderungen nachverfolgt
- [x] Review durchgeführt
"""
    },
    # 95
    {
        "filename": "prompt_contract_termination",
        "title": "Vertragskündigung dokumentieren",
        "content": """
# Vertragskündigung dokumentieren

**Zweck:**  
Nachweis und Ablauf der Kündigung von Verträgen inkl. Fristen, Kommunikation, Rückmeldung.

**Automation:**  
- Erinnerung an Kündigungsfristen
- Workflow für Kündigungsbestätigung

**Checkliste:**  
- [x] Frist geprüft
- [x] Kündigung eingereicht
- [x] Bestätigung dokumentiert
"""
    },
    # 96
    {
        "filename": "prompt_data_breach",
        "title": "Datenschutzverletzungen melden",
        "content": """
# Datenschutzverletzungen melden

**Zweck:**  
Sofortige Protokollierung und Meldung von Datenschutzvorfällen inkl. Maßnahmen und Lessons Learned.

**KI/Automation:**  
- Sofortalarm an Datenschutzbeauftragten
- Nachverfolgung der Bearbeitung

**Checkliste:**  
- [x] Vorfall erfasst
- [x] Maßnahmen eingeleitet
- [x] Abschlussbericht erstellt
"""
    },
    # 97
    {
        "filename": "prompt_comm_strategy",
        "title": "Kommunikationsstrategie entwickeln",
        "content": """
# Kommunikationsstrategie entwickeln

**Zweck:**  
Dokumentation der geplanten Kommunikationsstrategie (Ziele, Kanäle, Zielgruppen) intern & extern.

**KI/Automation:**  
- Monitoring der Umsetzung
- Automatisches Reporting an Leitung

**Checkliste:**  
- [x] Strategie verabschiedet
- [x] Kanäle definiert
- [x] Feedback-Loop integriert
"""
    },
    # 98
    {
        "filename": "prompt_project_goals",
        "title": "Projektziele dokumentieren",
        "content": """
# Projektziele dokumentieren

**Zweck:**  
Sammeln und Beschreibung der offiziellen Projektziele inkl. Kennzahlen und Messbarkeit.

**KI-Nutzen:**  
- Ziel-Monitoring
- Abgleich mit KPIs

**Checkliste:**  
- [x] Ziele definiert
- [x] Meilensteine zugeordnet
- [x] KPIs festgelegt
"""
    },
    # 99
    {
        "filename": "prompt_implementation_risks",
        "title": "Umsetzungsrisiken festhalten",
        "content": """
# Umsetzungsrisiken festhalten

**Zweck:**  
Identifikation, Bewertung und Dokumentation von Risiken bei der Projektumsetzung.

**KI-Funktion:**  
- Risiko-Matrix
- Frühwarnsystem

**Checkliste:**  
- [x] Risiken analysiert
- [x] Maßnahmen dokumentiert
- [x] Monitoring eingerichtet
"""
    },
    # 100
    {
        "filename": "prompt_approval_process",
        "title": "Freigabeverfahren protokollieren",
        "content": """
# Freigabeverfahren protokollieren

**Zweck:**  
Dokumentation der Freigabeprozesse (Wer darf was abnehmen? Welche Kriterien gelten?).

**KI-Nutzen:**  
- Entscheidungslog
- Automatische Erinnerung an offene Freigaben

**Checkliste:**  
- [x] Kriterien festgelegt
- [x] Entscheidung dokumentiert
- [x] Status nachverfolgt
"""
    }
]

now = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")

for idx, scene in enumerate(scenes, 76):
    timestamp = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")
    fname = f"{scene['filename']}_{timestamp}.md"
    content = scene['content'].replace("{now}", timestamp)
    with open(os.path.join(MEMORY_DIR, fname), "w", encoding="utf-8") as f:
        f.write(f"# {scene['title']}\n")
        f.write(content.strip() + "\n\n")
        f.write(f"---\n\n**Szene:** {idx} / 150\n**Dateiname:** {fname}\n**Erstellt am:** {timestamp}\n**Pfad:** {MEMORY_DIR}/{fname}\n")

print(f"✅ 25 KI-fähige Memory-Dateien (Szene 76–100) erzeugt in: {MEMORY_DIR}")
