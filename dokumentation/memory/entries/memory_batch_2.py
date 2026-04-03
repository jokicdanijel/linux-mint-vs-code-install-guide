import os
from datetime import datetime

MEMORY_DIR = os.path.expanduser(
    "~/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard/dokumentation/memory/entries"
)
os.makedirs(MEMORY_DIR, exist_ok=True)

scenes = [
    {
        "filename": "prompt_incident_management",
        "title": "Incident Management",
        "content": """
# Incident Management

**Zweck:**  
Erfassung, Bewertung und Nachverfolgung aller Zwischenfälle, Störungen oder Probleme im Projektbetrieb.

**KI-/Automatisierungsnutzen:**  
- Automatische Klassifikation der Incidents
- Ticket-Erstellung, Eskalation und Status-Tracking
- Sofortmaßnahmen und Follow-Up-Checklisten werden generiert

**Ablauf:**  
1. Incident melden oder erfassen (API/UI/Agent)
2. Klassifikation (Severity, Ursache, Bereich)
3. Zuweisung, Lösung, Abschlussprotokoll
4. Review und Lessons Learned

**Protokoll-Nachweis:**  
Alle Incidents mit Zeitstempel, Kategorie, Lösung und Review.
"""
    },
    {
        "filename": "prompt_auto_reporting",
        "title": "Automatisiertes Reporting",
        "content": """
# Automatisiertes Reporting

**Zweck:**  
Erstellung, Ablage und Versand automatischer Status- und Fortschrittsberichte an Projektleitung, Team und Stakeholder.

**KI-Nutzen:**  
- Automatisches Sammeln relevanter KPIs und Statusinformationen
- Generierung periodischer Berichte im Standardformat (Markdown/PDF)
- Versand per Mail, Dashboard oder API

**Automationsschritte:**  
- Berichtsturnus festlegen
- Inhalt sammeln & aufbereiten
- Review (optional), automatischer Versand/Archiv

**Letztes Reporting:**  
Report-Datei automatisch gespeichert mit Datum und Status.
"""
    },
    {
        "filename": "prompt_compliance_check",
        "title": "Datenschutz-/Compliance-Check",
        "content": """
# Datenschutz-/Compliance-Check

**Zweck:**  
Automatische Prüfung und Nachweis der Einhaltung aller Datenschutz-, Security- und Compliance-Anforderungen (DSGVO, interne Policies).

**KI-Funktionen:**  
- Erkennung von Policy-Verstößen
- Sofort-Alert an Compliance-Beauftragte
- Checklisten, Kontrollberichte, Audit-Logs

**Prüfpunkte:**  
- Datenverarbeitung dokumentiert
- Einwilligungen, AV-Verträge hinterlegt
- Audit-Trail vorhanden

**Status:**  
Letzte Prüfung durchgeführt am {now}
"""
    },
    {
        "filename": "prompt_dependency_check",
        "title": "Abhängigkeiten prüfen",
        "content": """
# Abhängigkeiten prüfen

**Zweck:**  
Überprüfung aller technischen, personellen und zeitlichen Abhängigkeiten zwischen Aufgaben, Teams und Tools.

**Automationspotenzial:**  
- Automatische Dependency-Graph-Generierung
- Blocker-Warnungen & Eskalation bei Verzug

**Checkliste:**  
- [x] Technische Dependencies analysiert
- [x] Teamressourcen abgeglichen
- [x] Zeitplanung synchronisiert

**Ergebnis:**  
Übersicht aller Abhängigkeiten und kritischen Pfade.
"""
    },
    {
        "filename": "prompt_lessons_learned",
        "title": "Lessons Learned dokumentieren",
        "content": """
# Lessons Learned

**Zweck:**  
Sammeln und Auswerten aller im Verlauf des Projekts gewonnenen Erkenntnisse, Fehler und Best Practices.

**KI-Nutzen:**  
- Automatische Extraktion von Lessons aus Task- und Incident-Daten
- Unterstützung bei kontinuierlicher Prozessverbesserung

**Checkliste:**  
- [x] Lessons pro Sprint/Meilenstein erfasst
- [x] Maßnahmen für die Zukunft definiert

**Beispiel:**  
"Automatisiertes Backup nach Incident 032 führte zu schnellerer Wiederherstellung in <5min."
"""
    },
    {
        "filename": "prompt_task_archiving",
        "title": "Archivierung abgeschlossener Tasks",
        "content": """
# Archivierung abgeschlossener Tasks

**Zweck:**  
Abgeschlossene Tasks, Tickets oder Deliverables werden automatisch ins Archiv verschoben und versioniert.

**Automationsnutzen:**  
- Archiv-Index, History-Log, schnelle Wiederherstellung
- KI-gestützte Analyse auf Muster, Engpässe, Verbesserungspotenzial

**Ablauf:**  
1. Abschluss prüfen
2. Archivierung initiieren (automatisch)
3. Status "abgeschlossen" dokumentieren

**Letztes Archivdatum:**  
{now}
"""
    },
    {
        "filename": "prompt_auto_monitoring",
        "title": "Automatisiertes Monitoring",
        "content": """
# Automatisiertes Monitoring

**Zweck:**  
Kontinuierliche Überwachung aller kritischen Systemkomponenten, Services, Schnittstellen und KPIs.

**KI-Features:**  
- Echtzeit-Alerting bei Schwellenwertüberschreitung
- Auto-Ticket bei Fehler/Incident
- Trendanalyse und Predictive Maintenance

**Monitoringbereiche:**  
- System-Health
- API-Uptime
- Ressourcenauslastung

**Status:**  
Letzter Check erfolgreich: {now}
"""
    },
    {
        "filename": "prompt_rollback_strategy",
        "title": "Rollback-/Wiederherstellungsstrategie",
        "content": """
# Rollback-/Wiederherstellungsstrategie

**Zweck:**  
Dokumentation und Automatisierung von Rollback-Mechanismen im Fehler- oder Notfall.

**KI-Nutzen:**  
- Automatisierte Rollbacks nach vordefinierten Triggern
- Snapshot-/Backup-Erkennung
- Entscheidungsbaum: Restore, Clean-up, Re-Deploy

**Checkliste:**  
- [x] Rollback-Punkte definiert
- [x] Recovery getestet
- [x] Kommunikation im Incident-Fall geregelt
"""
    },
    {
        "filename": "prompt_api_documentation",
        "title": "API-Dokumentation erstellen",
        "content": """
# API-Dokumentation

**Zweck:**  
Automatische und manuelle Erfassung aller Schnittstellen, Methoden, Parameter und Datenformate.

**KI-Funktion:**  
- Erkennung und Markierung fehlender Dokumentation
- Live-Dokumentation (Swagger/OpenAPI)
- Example-Requests, Call-Logs

**Ergebnis:**  
Dokumentation am {now} generiert und validiert.
"""
    },
    {
        "filename": "prompt_run_auto_tests",
        "title": "Automatisierte Tests ausführen",
        "content": """
# Automatisierte Tests ausführen

**Zweck:**  
Ausführung, Auswertung und Dokumentation automatisierter Tests (Unit, Integration, E2E).

**Automationsnutzen:**  
- Auto-Trigger bei Codeänderungen
- Fehlerberichte und Coverage-Metrik
- KI-Auswertung von Testergebnissen

**Checkliste:**  
- [x] Testfallabdeckung dokumentiert
- [x] Fehler automatisch gemeldet
- [x] Review-Log geführt
"""
    },
    {
        "filename": "prompt_security_scan",
        "title": "Security-Scan durchführen",
        "content": """
# Security-Scan

**Zweck:**  
Automatische Sicherheitsprüfung von Code, Infrastruktur und Daten.

**KI-Unterstützung:**  
- Erkennung von Schwachstellen, Policy- und Compliance-Verstößen
- Sofortiger Report & Eskalation bei Funden

**Checkpunkte:**  
- Authentifizierung
- Zugriffskontrolle
- Abhängigkeiten

**Letzter Scan:**  
{now}
"""
    },
    {
        "filename": "prompt_config_management",
        "title": "Konfigurationsmanagement",
        "content": """
# Konfigurationsmanagement

**Zweck:**  
Erstellung, Pflege und Versionierung aller Systemeinstellungen und Konfigurationsdateien.

**KI/Automation:**  
- Detektion von Konfig-Drift
- Self-Healing bei kritischen Abweichungen
- Versionierung und Audit-Log

**Status:**  
Letzte Änderung am {now}
"""
    },
    {
        "filename": "prompt_change_management",
        "title": "Change Management",
        "content": """
# Change Management

**Zweck:**  
Planung, Genehmigung und Protokollierung aller Änderungen am System, inkl. Impact-Analyse und Rollout-Steuerung.

**Automationsnutzen:**  
- Change-Requests per Workflow
- Risikoanalyse mit KI
- Automatische Information aller Stakeholder

**Checkliste:**  
- [x] Change-Request dokumentiert
- [x] Auswirkungen bewertet
- [x] Freigabe erteilt
"""
    },
    {
        "filename": "prompt_documentation_update",
        "title": "Dokumentationsupdate",
        "content": """
# Dokumentationsupdate

**Zweck:**  
Lückenlose, kontinuierliche Aktualisierung aller technischen und organisatorischen Dokumentationen.

**KI-Nutzen:**  
- Automatische Markierung veralteter Abschnitte
- Auto-Archiv für alte Versionen

**Ablauf:**  
1. Update erkennen
2. Änderung dokumentieren
3. Archivierung der Vorgängerversion

**Letztes Update:**  
{now}
"""
    },
    {
        "filename": "prompt_knowledge_sharing",
        "title": "Knowledge Sharing & Onboarding",
        "content": """
# Knowledge Sharing & Onboarding

**Zweck:**  
Sicherstellen, dass Wissen und Erfahrung im Team verteilt, dokumentiert und für neue Mitglieder aufbereitet werden.

**KI-Funktion:**  
- Automatische Erstellung von Onboarding-Checklisten
- FAQ und Best-Practice-Dokumentation
- Erkennung von Wissenslücken

**Checkliste:**  
- [x] Onboarding-Guide bereitgestellt
- [x] FAQ gepflegt
- [x] Lessons Learned vermittelt
"""
    },
    {
        "filename": "prompt_release_management",
        "title": "Release Management",
        "content": """
# Release Management

**Zweck:**  
Planung, Durchführung und Dokumentation aller Releases, inklusive Versionierung und Freigabe-Log.

**KI-Unterstützung:**  
- Automatisierte Release-Notes
- Version-Tracking und Changelog-Analyse
- Rollback-Möglichkeit

**Ergebnis:**  
Release vX.Y erfolgreich abgeschlossen am {now}
"""
    },
    {
        "filename": "prompt_stakeholder_communication",
        "title": "Stakeholder-Kommunikation",
        "content": """
# Stakeholder-Kommunikation

**Zweck:**  
Transparente, nachvollziehbare Kommunikation mit allen internen und externen Stakeholdern.

**KI/Automation:**  
- Automatische Status-Updates
- Eskalationsstufen
- Dokumentation aller Meetings, Entscheidungen und Feedbacks

**Checkliste:**  
- [x] Stakeholder identifiziert
- [x] Informationsbedarf geklärt
- [x] Regelmäßiges Reporting umgesetzt
"""
    },
    {
        "filename": "prompt_budget_controlling",
        "title": "Budget- und Ressourcencontrolling",
        "content": """
# Budget- und Ressourcencontrolling

**Zweck:**  
Nachhaltige Steuerung und Überwachung aller Budgets und Ressourcenzuweisungen im Projekt.

**KI-Nutzen:**  
- Automatisches Tracking von Ausgaben und Forecasts
- Warnungen bei Budgetüberziehungen

**Ablauf:**  
1. Budgetplanung
2. Ausgaben erfassen
3. Soll-Ist-Abgleich
4. Review & Reporting

**Status:**  
Letzter Soll-Ist-Vergleich am {now}
"""
    },
    {
        "filename": "prompt_vendor_management",
        "title": "Lieferanten-/Dienstleister-Management",
        "content": """
# Lieferanten-/Dienstleister-Management

**Zweck:**  
Verwaltung, Bewertung und Steuerung aller externen Dienstleister und Lieferanten.

**KI/Automation:**  
- Automatische Bewertung nach KPIs
- Vertragslaufzeiten und SLA-Monitoring

**Checkliste:**  
- [x] Lieferantenliste gepflegt
- [x] Verträge hinterlegt
- [x] SLA-Reports aktuell
"""
    },
    {
        "filename": "prompt_infrastructure_management",
        "title": "Infrastrukturmanagement",
        "content": """
# Infrastrukturmanagement

**Zweck:**  
Verwaltung, Monitoring und Optimierung der technischen Infrastruktur (Server, Netzwerk, Cloud).

**KI-Funktion:**  
- Auto-Scaling und Self-Healing
- Health-Monitoring und Auto-Alert

**Status:**  
Letzter Infrastruktur-Check am {now}
"""
    },
    {
        "filename": "prompt_license_management",
        "title": "Lizenzmanagement",
        "content": """
# Lizenzmanagement

**Zweck:**  
Nachverfolgung, Verlängerung und Audit aller genutzten Softwarelizenzen.

**KI-Unterstützung:**  
- Warnung vor Ablauf/Verstoß
- Automatisierte Lizenzübersicht
- Vertragsprüfung

**Checkliste:**  
- [x] Lizenzen inventarisiert
- [x] Ablaufdaten geprüft
- [x] Audit-Log geführt
"""
    },
    {
        "filename": "prompt_interface_management",
        "title": "Schnittstellenmanagement",
        "content": """
# Schnittstellenmanagement

**Zweck:**  
Übersicht, Kontrolle und Pflege aller Schnittstellen zu internen und externen Systemen.

**KI-Funktion:**  
- Verfügbarkeits- und Sicherheitschecks
- Schnittstellen-Monitoring und Fehlerprotokoll

**Checkliste:**  
- [x] Schnittstellenliste gepflegt
- [x] Monitoring eingerichtet
- [x] Fehler dokumentiert
"""
    },
    {
        "filename": "prompt_migration_log",
        "title": "Migrationsprotokoll",
        "content": """
# Migrationsprotokoll

**Zweck:**  
Lückenlose Dokumentation aller Daten- und Systemmigrationen.

**KI/Automation:**  
- Ablaufprotokoll und Erfolgskontrolle
- Fehlererkennung und Rollback-Trigger

**Checkliste:**  
- [x] Migration geplant
- [x] Durchführung protokolliert
- [x] Erfolg geprüft
"""
    },
    {
        "filename": "prompt_benchmarking",
        "title": "Benchmarking & Vergleich",
        "content": """
# Benchmarking & Vergleich

**Zweck:**  
Vergleich und Analyse von Performance, Features und Qualität gegen interne/externe Benchmarks.

**KI-Nutzen:**  
- Automatische Auswertung der Kennzahlen
- Best-Practice-Erkennung

**Checkliste:**  
- [x] Benchmarks definiert
- [x] Messungen durchgeführt
- [x] Ergebnis dokumentiert
"""
    },
    {
        "filename": "prompt_project_closure_report",
        "title": "Projektschlussbericht",
        "content": """
# Projektschlussbericht

**Zweck:**  
Abschluss, Zusammenfassung und Reflexion aller Ergebnisse, Abweichungen, Lessons Learned und Empfehlungen für Folgeprojekte.

**KI-Funktion:**  
- Automatische Zusammenfassung der wichtigsten Projektdaten
- KPI-Abgleich und Zielerreichung

**Struktur:**  
- Projektziele und Ergebnisse
- Abweichungen
- Empfehlungen
- Lessons Learned

**Erstellt am:**  
{now}
"""
    }
]

now = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")

for idx, scene in enumerate(scenes, 26):
    timestamp = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")
    fname = f"{scene['filename']}_{timestamp}.md"
    content = scene['content'].replace("{now}", timestamp)
    with open(os.path.join(MEMORY_DIR, fname), "w", encoding="utf-8") as f:
        f.write(f"# {scene['title']}\n")
        f.write(content.strip() + "\n\n")
        f.write(f"---\n\n**Szene:** {idx} / 150\n**Dateiname:** {fname}\n**Erstellt am:** {timestamp}\n**Pfad:** {MEMORY_DIR}/{fname}\n")

print(f"✅ 25 KI-fähige Memory-Dateien (Szene 26–50) erzeugt in: {MEMORY_DIR}")
