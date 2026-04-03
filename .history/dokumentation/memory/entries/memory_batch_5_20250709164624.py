import os
from datetime import datetime

MEMORY_DIR = os.path.expanduser(
    "~/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard/dokumentation/memory/entries"
)
os.makedirs(MEMORY_DIR, exist_ok=True)

scenes = [
    # 101
    {
        "filename": "prompt_work_council_communication",
        "title": "Betriebsrat-Kommunikation",
        "content": """
# Betriebsrat-Kommunikation

**Zweck:**  
Nachweis und Protokollierung aller relevanten Kontakte und Abstimmungen mit dem Betriebsrat (z. B. bei Änderungen, Umstrukturierungen, Datenschutz).

**KI-Nutzen:**  
- Automatische Erinnerung an Mitbestimmungsrechte
- Nachvollziehbare Audit-Trails für alle Vorgänge

**Checkliste:**  
- [x] Kontakt hergestellt
- [x] Abstimmung dokumentiert
- [x] Rückmeldungen festgehalten
""",
    },
    # 102
    {
        "filename": "prompt_it_security_incident",
        "title": "IT-Sicherheitsvorfälle dokumentieren",
        "content": """
# IT-Sicherheitsvorfälle dokumentieren

**Zweck:**  
Erfassung, Analyse und Nachverfolgung aller Security-Incidents, inkl. Ursache, Maßnahmen und Abschlussbericht.

**KI/Automation:**  
- Alarmierung und Eskalation
- Trendanalyse für Prävention

**Checkliste:**  
- [x] Vorfall erfasst
- [x] Analyse abgeschlossen
- [x] Gegenmaßnahmen umgesetzt
""",
    },
    # 103
    {
        "filename": "prompt_knowledge_gap",
        "title": "Wissenslücken identifizieren",
        "content": """
# Wissenslücken identifizieren

**Zweck:**  
Erkennung und Nachverfolgung von Wissenslücken im Team, sowie Planung von Maßnahmen zur Schließung.

**KI-Funktion:**  
- Skill-Scan und Gap-Analyse
- Empfehlungen für Schulungen

**Checkliste:**  
- [x] Lücken dokumentiert
- [x] Maßnahmen definiert
- [x] Umsetzung geprüft
""",
    },
    # 104
    {
        "filename": "prompt_remote_policy",
        "title": "Remote-Arbeitsrichtlinie",
        "content": """
# Remote-Arbeitsrichtlinie

**Zweck:**  
Definition und Nachweis aller Regeln und Prozesse für Remote- und Hybrid-Arbeit.

**KI/Automation:**  
- Erinnerungen an Compliance
- Feedback-Auswertung

**Checkliste:**  
- [x] Policy veröffentlicht
- [x] Team informiert
- [x] Rückmeldungen dokumentiert
""",
    },
    # 105
    {
        "filename": "prompt_it_inventory",
        "title": "IT-Asset-Inventur",
        "content": """
# IT-Asset-Inventur

**Zweck:**  
Vollständige Erfassung, Statusüberprüfung und Nachweis aller IT-Assets (Hardware, Lizenzen, Zubehör).

**KI/Automation:**  
- Automatischer Abgleich mit Einkauf/Abgang
- Erinnerungsfunktion für Prüfung

**Checkliste:**  
- [x] Inventur durchgeführt
- [x] Abweichungen dokumentiert
- [x] Bericht erstellt
""",
    },
    # 106
    {
        "filename": "prompt_user_acceptance_test",
        "title": "User Acceptance Test (UAT)",
        "content": """
# User Acceptance Test (UAT)

**Zweck:**  
Planung, Durchführung und Nachweis von User Acceptance Tests mit allen Stakeholdern.

**KI/Automation:**  
- Testfälle generieren
- Erfolg/Misserfolg automatisch dokumentieren

**Checkliste:**  
- [x] Testfälle erstellt
- [x] Durchführung dokumentiert
- [x] Ergebnisse ausgewertet
""",
    },
    # 107
    {
        "filename": "prompt_deliverable_tracking",
        "title": "Lieferobjekt-Tracking",
        "content": """
# Lieferobjekt-Tracking

**Zweck:**  
Nachverfolgung und Status aller Projektergebnisse/Liefergegenstände bis zur finalen Abnahme.

**KI-Nutzen:**  
- Fortschrittskontrolle, Status-Übersicht
- Warnung bei Abweichung

**Checkliste:**  
- [x] Tracking gestartet
- [x] Status aktualisiert
- [x] Abschluss dokumentiert
""",
    },
    # 108
    {
        "filename": "prompt_api_key_management",
        "title": "API-Key-Management",
        "content": """
# API-Key-Management

**Zweck:**  
Verwaltung, Vergabe und Kontrolle aller API-Schlüssel im Projekt.

**KI/Automation:**  
- Gültigkeitsprüfung
- Alarmierung bei Leaks/Missbrauch

**Checkliste:**  
- [x] API-Keys inventarisiert
- [x] Verwendung dokumentiert
- [x] Rechte geprüft
""",
    },
    # 109
    {
        "filename": "prompt_multi_project_dependency",
        "title": "Multi-Projekt-Abhängigkeiten",
        "content": """
# Multi-Projekt-Abhängigkeiten

**Zweck:**  
Erfassung, Darstellung und Steuerung aller Abhängigkeiten zwischen parallel laufenden Projekten.

**KI-Funktion:**  
- Abhängigkeitsgraph
- Warnung bei Termin-/Ressourcenkonflikten

**Checkliste:**  
- [x] Abhängigkeiten dokumentiert
- [x] Konflikte gemeldet
- [x] Maßnahmen definiert
""",
    },
    # 110
    {
        "filename": "prompt_bonus_payment_log",
        "title": "Rückvergütung & Boni dokumentieren",
        "content": """
# Rückvergütung & Boni dokumentieren

**Zweck:**  
Protokollierung von Rückvergütungen, Sonderzahlungen und Boni, inkl. Anlass und Genehmigung.

**KI/Automation:**  
- Fristenprüfung
- Freigabeprozess

**Checkliste:**  
- [x] Anlass dokumentiert
- [x] Genehmigung vorliegend
- [x] Auszahlung bestätigt
""",
    },
    # 111
    {
        "filename": "prompt_vendor_selection",
        "title": "Lieferantenauswahl dokumentieren",
        "content": """
# Lieferantenauswahl dokumentieren

**Zweck:**  
Nachweis und Bewertung des Auswahlprozesses, Kriterien und Entscheidung für Lieferanten und Partner.

**KI-Funktion:**  
- Bewertungsmatrix
- Auditierbarer Entscheidungsweg

**Checkliste:**  
- [x] Kriterien festgelegt
- [x] Bewertung durchgeführt
- [x] Entscheidung dokumentiert
""",
    },
    # 112
    {
        "filename": "prompt_infrastructure_upgrade",
        "title": "Infrastruktur-Upgrade",
        "content": """
# Infrastruktur-Upgrade

**Zweck:**  
Planung, Durchführung und Dokumentation aller Erweiterungen oder Erneuerungen der technischen Infrastruktur.

**KI/Automation:**  
- Risikoanalyse
- Kosten-Nutzen-Abwägung

**Checkliste:**  
- [x] Bedarf festgestellt
- [x] Upgrade durchgeführt
- [x] Erfolg geprüft
""",
    },
    # 113
    {
        "filename": "prompt_project_marketing",
        "title": "Projektmarketing",
        "content": """
# Projektmarketing

**Zweck:**  
Planung und Nachweis aller Kommunikations- und Marketingmaßnahmen für das Projekt (intern & extern).

**KI-Nutzen:**  
- Kampagnen-Monitoring
- Erfolgsmessung

**Checkliste:**  
- [x] Maßnahmen definiert
- [x] Durchführung dokumentiert
- [x] Resonanz analysiert
""",
    },
    # 114
    {
        "filename": "prompt_change_impact_analysis",
        "title": "Change-Impact-Analyse",
        "content": """
# Change-Impact-Analyse

**Zweck:**  
Bewertung der Auswirkungen geplanter oder eingetretener Änderungen auf das Projekt, Stakeholder, System.

**KI/Automation:**  
- Auswirkungs-Matrix
- Kommunikationsplanung

**Checkliste:**  
- [x] Auswirkungen analysiert
- [x] Maßnahmen festgelegt
- [x] Stakeholder informiert
""",
    },
    # 115
    {
        "filename": "prompt_comm_channel_review",
        "title": "Kommunikationskanäle überprüfen",
        "content": """
# Kommunikationskanäle überprüfen

**Zweck:**  
Regelmäßige Prüfung und Dokumentation der Funktion, Akzeptanz und Nutzung aller Kommunikationskanäle.

**KI-Funktion:**  
- Nutzungsanalyse
- Verbesserungsvorschläge

**Checkliste:**  
- [x] Kanäle erfasst
- [x] Analyse durchgeführt
- [x] Maßnahmen umgesetzt
""",
    },
    # 116
    {
        "filename": "prompt_internal_audit",
        "title": "Interne Revision",
        "content": """
# Interne Revision

**Zweck:**  
Durchführung und Dokumentation interner Prüfungen/Audits zu Compliance, Sicherheit, Effizienz.

**KI/Automation:**  
- Prüfungsplan
- Aufgaben- und Nachverfolgung

**Checkliste:**  
- [x] Audittermine dokumentiert
- [x] Maßnahmen festgelegt
- [x] Bericht archiviert
""",
    },
    # 117
    {
        "filename": "prompt_knowledge_sharing_session",
        "title": "Wissensaustausch-Sessions",
        "content": """
# Wissensaustausch-Sessions

**Zweck:**  
Planung, Durchführung und Dokumentation von Wissensworkshops, Trainings und Erfahrungsaustausch.

**KI-Nutzen:**  
- Automatische Zusammenfassung
- Teilnehmerauswertung

**Checkliste:**  
- [x] Session geplant
- [x] Durchführung dokumentiert
- [x] Learnings geteilt
""",
    },
    # 118
    {
        "filename": "prompt_data_integrity_check",
        "title": "Datenintegritätsprüfung",
        "content": """
# Datenintegritätsprüfung

**Zweck:**  
Sicherstellung und Nachweis, dass alle Daten korrekt, vollständig und unverändert sind.

**KI/Automation:**  
- Automatische Hash-Prüfung
- Änderungsüberwachung

**Checkliste:**  
- [x] Integritätscheck durchgeführt
- [x] Ergebnis dokumentiert
- [x] Abweichungen gemeldet
""",
    },
    # 119
    {
        "filename": "prompt_test_log",
        "title": "Testprotokolle",
        "content": """
# Testprotokolle

**Zweck:**  
Dokumentation aller Testergebnisse (Funktion, Performance, Sicherheit, Regression).

**KI-Nutzen:**  
- Automatische Auswertung
- Status-/Fehlerbericht

**Checkliste:**  
- [x] Test durchgeführt
- [x] Fehler dokumentiert
- [x] Ergebnis ausgewertet
""",
    },
    # 120
    {
        "filename": "prompt_legacy_data_migration",
        "title": "Migration von Altdaten",
        "content": """
# Migration von Altdaten

**Zweck:**  
Planung, Durchführung und Protokoll der Migration historischer Datenbestände.

**KI-Funktion:**  
- Automatische Datenvalidierung
- Fehlerprotokoll

**Checkliste:**  
- [x] Migration vorbereitet
- [x] Durchführung dokumentiert
- [x] Nachprüfung erfolgt
""",
    },
    # 121
    {
        "filename": "prompt_synergy_identification",
        "title": "Synergiepotenziale identifizieren",
        "content": """
# Synergiepotenziale identifizieren

**Zweck:**  
Analyse und Dokumentation möglicher Synergien mit anderen Projekten, Abteilungen oder Partnern.

**KI-Funktion:**  
- Schnittstellen-/Ressourcen-Scan
- Vorschläge für Zusammenarbeit

**Checkliste:**  
- [x] Analyse durchgeführt
- [x] Potenziale dokumentiert
- [x] Maßnahmen eingeleitet
""",
    },
    # 122
    {
        "filename": "prompt_open_source_compliance",
        "title": "Open-Source-Compliance",
        "content": """
# Open-Source-Compliance

**Zweck:**  
Prüfung und Nachweis der Einhaltung aller Open-Source-Lizenzbedingungen.

**KI/Automation:**  
- Lizenzscan aller Komponenten
- Automatischer Compliance-Report

**Checkliste:**  
- [x] Lizenzen geprüft
- [x] Verstöße dokumentiert
- [x] Nachbesserung umgesetzt
""",
    },
    # 123
    {
        "filename": "prompt_third_party_tool_review",
        "title": "Review von Drittanbietertools",
        "content": """
# Review von Drittanbietertools

**Zweck:**  
Bewertung und Auswahl externer Tools, Bibliotheken und Services für das Projekt.

**KI-Nutzen:**  
- Scorecards
- Entscheidungshistorie

**Checkliste:**  
- [x] Tools geprüft
- [x] Bewertung dokumentiert
- [x] Auswahl getroffen
""",
    },
    # 124
    {
        "filename": "prompt_deviation_analysis",
        "title": "Abweichungsanalyse",
        "content": """
# Abweichungsanalyse

**Zweck:**  
Identifikation und Bewertung von Abweichungen zwischen Plan und Ist (Zeit, Budget, Scope).

**KI/Automation:**  
- Ursachenanalyse
- Handlungsempfehlungen

**Checkliste:**  
- [x] Abweichung festgestellt
- [x] Analyse durchgeführt
- [x] Maßnahmen umgesetzt
""",
    },
    # 125
    {
        "filename": "prompt_exit_strategy",
        "title": "Exit-Strategie dokumentieren",
        "content": """
# Exit-Strategie dokumentieren

**Zweck:**  
Definition und Nachweis einer Exit-Strategie für Systeme, Services oder Lieferanten.

**KI/Automation:**  
- Szenarienplanung
- Nachverfolgung der Exit-Bedingungen

**Checkliste:**  
- [x] Strategie erstellt
- [x] Szenarien dokumentiert
- [x] Umsetzung vorbereitet
""",
    },
]

now = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")

for idx, scene in enumerate(scenes, 101):
    timestamp = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")
    fname = f"{scene['filename']}_{timestamp}.md"
    content = scene["content"].replace("{now}", timestamp)
    with open(os.path.join(MEMORY_DIR, fname), "w", encoding="utf-8") as f:
        f.write(f"# {scene['title']}\n")
        f.write(content.strip() + "\n\n")
        f.write(
            f"---\n\n**Szene:** {idx} / 150\n**Dateiname:** {fname}\n**Erstellt am:** {timestamp}\n**Pfad:** {MEMORY_DIR}/{fname}\n"
        )

print(f"✅ 25 KI-fähige Memory-Dateien (Szene 101–125) erzeugt in: {MEMORY_DIR}")
