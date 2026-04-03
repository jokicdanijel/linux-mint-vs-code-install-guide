import os
from datetime import datetime

MEMORY_DIR = os.path.expanduser(
    "~/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard/dokumentation/memory/entries"
)
os.makedirs(MEMORY_DIR, exist_ok=True)

scenes = [
    # 51
    {
        "filename": "prompt_maintenance_log",
        "title": "Wartungsprotokoll",
        "content": """
# Wartungsprotokoll

**Zweck:**  
Lückenlose Dokumentation aller Wartungsarbeiten (Updates, Patches, Hardware-Tausch, präventive Wartung).

**KI-/Automation:**  
- Automatische Terminierung von Routine-Wartungen
- Erinnerung und ToDo-Liste für fällige Maßnahmen
- Protokollanalyse auf wiederkehrende Probleme

**Checkliste:**  
- [x] Wartung durchgeführt
- [x] Ergebnis dokumentiert
- [x] Auswirkungen geprüft

**Letzte Wartung:**  
{now}
""",
    },
    # 52
    {
        "filename": "prompt_system_shutdown",
        "title": "Systemabschaltung/Stilllegung",
        "content": """
# Systemabschaltung/Stilllegung

**Zweck:**  
Planung und Dokumentation der Stilllegung einzelner Systeme/Komponenten inkl. Sicherung und Abschlussprotokoll.

**KI-Funktionen:**  
- Automatisiertes Erstellen eines Abschaltplans
- Backup-Reminder und Validierung vor Stilllegung
- Nachweisdokumentation für Audit/Revision

**Abschlusscheck:**  
- [x] Backup vorhanden
- [x] System-Logs archiviert
- [x] Zugriffsrechte entzogen
""",
    },
    # 53
    {
        "filename": "prompt_user_management",
        "title": "Benutzerverwaltung",
        "content": """
# Benutzerverwaltung

**Zweck:**  
Verwaltung, Nachweis und Auditierung aller Benutzerkonten und Berechtigungen im Projekt.

**Automationspotenzial:**  
- Automatische Zuweisung/Rollenänderung
- Anomalie-Erkennung bei Berechtigungen
- Audit-Log für alle Änderungen

**Checkliste:**  
- [x] Neuanlage dokumentiert
- [x] Rechte geprüft
- [x] Inaktive Accounts entfernt
""",
    },
    # 54
    {
        "filename": "prompt_sla_monitoring",
        "title": "Service-Level-Monitoring",
        "content": """
# Service-Level-Monitoring

**Zweck:**  
Monitoring und Nachweis der Einhaltung vereinbarter Service Level Agreements (SLA).

**KI-Nutzen:**  
- Automatische Überwachung und Reporting
- Eskalation bei SLA-Bruch
- Historie und Trendanalyse

**Checkliste:**  
- [x] SLAs hinterlegt
- [x] Monitoring aktiv
- [x] Statusberichte erzeugt
""",
    },
    # 55
    {
        "filename": "prompt_contract_management",
        "title": "Vertragsmanagement",
        "content": """
# Vertragsmanagement

**Zweck:**  
Dokumentation und Überwachung aller relevanten Verträge, Laufzeiten und Status.

**Automatisierung:**  
- Erinnerung an Kündigungsfristen
- Audit-Log aller Vertragsänderungen

**Checkliste:**  
- [x] Verträge eingepflegt
- [x] Laufzeiten geprüft
- [x] Kündigungsfristen dokumentiert
""",
    },
    # 56
    {
        "filename": "prompt_training_log",
        "title": "Schulungsnachweis",
        "content": """
# Schulungsnachweis

**Zweck:**  
Erfassung aller durchgeführten Schulungen, Teilnehmerlisten und Lernerfolge für das Projektteam.

**KI/Automation:**  
- Erinnerung an Pflichtschulungen
- Fortschrittstracking und Zertifikatsnachweis

**Checkliste:**  
- [x] Schulung geplant
- [x] Teilnehmer dokumentiert
- [x] Erfolg geprüft
""",
    },
    # 57
    {
        "filename": "prompt_external_audit",
        "title": "Externe Audits",
        "content": """
# Externe Audits

**Zweck:**  
Nachweis, Vorbereitung und Dokumentation aller externen Audits (z. B. IT-Sicherheit, Datenschutz, Compliance).

**Automationsnutzen:**  
- Audit-Checklisten
- Automatische Bereitstellung aller Nachweise

**Checkliste:**  
- [x] Audit-Termine dokumentiert
- [x] Anforderungen geprüft
- [x] Ergebnisbericht archiviert
""",
    },
    # 58
    {
        "filename": "prompt_emergency_management",
        "title": "Notfallmanagement",
        "content": """
# Notfallmanagement

**Zweck:**  
Dokumentation und Automatisierung der Reaktion auf Notfälle (Störungen, Ausfälle, Security Incidents).

**KI-Funktionen:**  
- Auto-Erstellung eines Notfallplans
- Eskalationsmatrix
- Lessons Learned

**Checkliste:**  
- [x] Notfallkontaktliste gepflegt
- [x] Eskalationsregeln dokumentiert
- [x] Nachbearbeitung durchgeführt
""",
    },
    # 59
    {
        "filename": "prompt_resource_release",
        "title": "Automatisierte Ressourcenfreigabe",
        "content": """
# Automatisierte Ressourcenfreigabe

**Zweck:**  
Automatische Freigabe und Stilllegung nicht mehr benötigter Ressourcen (z. B. Cloud-Instanzen, Speicher).

**Automation:**  
- Erkennung von Inaktivität
- Auto-Deprovisionierung
- Reporting an Ressourcen-Owner

**Checkliste:**  
- [x] Freigabe bestätigt
- [x] Ressourcen entfernt
- [x] Nachweis erstellt
""",
    },
    # 60
    {
        "filename": "prompt_innovation_management",
        "title": "Innovationsmanagement",
        "content": """
# Innovationsmanagement

**Zweck:**  
Strukturierte Erfassung und Bewertung neuer Ideen, Technologien und Prozessverbesserungen.

**KI-Features:**  
- Trendanalyse
- Bewertungsmatrix für Innovationen

**Checkliste:**  
- [x] Innovationsideen dokumentiert
- [x] Bewertung durchgeführt
- [x] Umsetzung geprüft
""",
    },
    # 61
    {
        "filename": "prompt_business_continuity_plan",
        "title": "Business-Continuity-Plan",
        "content": """
# Business-Continuity-Plan

**Zweck:**  
Dokumentation aller Maßnahmen, um den Geschäftsbetrieb bei Störungen/Ausfällen aufrechtzuerhalten.

**Automation:**  
- Automatische Trigger für Notfallmaßnahmen
- Regelmäßige Tests und Updates

**Checkliste:**  
- [x] BCP vorhanden
- [x] Tests durchgeführt
- [x] Lessons Learned aufgenommen
""",
    },
    # 62
    {
        "filename": "prompt_change_request_tracking",
        "title": "Change-Request-Tracking",
        "content": """
# Change-Request-Tracking

**Zweck:**  
Lückenlose Nachverfolgung und Bearbeitung aller Change-Requests im Projekt.

**Automatisierung:**  
- Statusüberwachung
- Eskalation bei Verzögerung

**Checkliste:**  
- [x] Request registriert
- [x] Status dokumentiert
- [x] Umsetzung geprüft
""",
    },
    # 63
    {
        "filename": "prompt_stakeholder_survey",
        "title": "Stakeholder-Zufriedenheitsumfrage",
        "content": """
# Stakeholder-Zufriedenheitsumfrage

**Zweck:**  
Regelmäßige Umfrage zur Zufriedenheit aller relevanten Stakeholder.

**KI/Automation:**  
- Automatischer Versand und Auswertung der Umfrage
- Reporting und Handlungsempfehlung

**Checkliste:**  
- [x] Fragenkatalog erstellt
- [x] Umfrage durchgeführt
- [x] Ergebnisse analysiert
""",
    },
    # 64
    {
        "filename": "prompt_roadmap_update",
        "title": "Roadmap-Update",
        "content": """
# Roadmap-Update

**Zweck:**  
Pflege und Veröffentlichung der aktuellen Projekt-Roadmap (Meilensteine, Ziele, Zeitplan).

**Automatisierung:**  
- Erinnerung an Review-Termine
- Auto-Sync mit Task-System

**Checkliste:**  
- [x] Meilensteine gepflegt
- [x] Status aktualisiert
- [x] Team informiert
""",
    },
    # 65
    {
        "filename": "prompt_internal_communication",
        "title": "Kommunikationsprotokoll intern",
        "content": """
# Kommunikationsprotokoll intern

**Zweck:**  
Dokumentation aller internen Projektkommunikationen (Meetings, Protokolle, Chats, E-Mails).

**KI-Nutzen:**  
- Automatisches Protokoll-Splitting und Suche
- Analyse auf Wissenslücken/Entscheidungsbedarf

**Checkliste:**  
- [x] Meetingprotokolle archiviert
- [x] Chat-History dokumentiert
- [x] Entscheidungen nachverfolgt
""",
    },
    # 66
    {
        "filename": "prompt_external_communication",
        "title": "Kommunikationsprotokoll extern",
        "content": """
# Kommunikationsprotokoll extern

**Zweck:**  
Erfassung und Nachweis aller externen Kontakte (Partner, Behörden, Medien).

**Automation:**  
- Kontaktliste aktuell
- Terminhistorie
- Compliance-Check

**Checkliste:**  
- [x] Partnerkontakte hinterlegt
- [x] Korrespondenz dokumentiert
- [x] Rückmeldung/Feedback archiviert
""",
    },
    # 67
    {
        "filename": "prompt_asset_management",
        "title": "Asset-Management",
        "content": """
# Asset-Management

**Zweck:**  
Verwaltung und Nachverfolgung aller physischen und digitalen Assets (Inventar, Status, Zuordnung).

**KI/Automation:**  
- Asset-Tracking
- Verlust- und Defektmeldung
- Audit-Log

**Checkliste:**  
- [x] Inventarliste gepflegt
- [x] Übergabe/Übernahme dokumentiert
- [x] Status geprüft
""",
    },
    # 68
    {
        "filename": "prompt_service_catalog",
        "title": "Servicekatalog pflegen",
        "content": """
# Servicekatalog pflegen

**Zweck:**  
Erstellung und kontinuierliche Pflege eines Servicekatalogs (Dienstleistungen, Verantwortlichkeiten, SLAs).

**Automation:**  
- Automatische Erfassung neuer Services
- Aktualisierungs-Reminder

**Checkliste:**  
- [x] Service-Übersicht aktuell
- [x] Verantwortlichkeiten dokumentiert
- [x] SLA hinterlegt
""",
    },
    # 69
    {
        "filename": "prompt_onboarding_docs",
        "title": "Onboarding-Dokumentation",
        "content": """
# Onboarding-Dokumentation

**Zweck:**  
Bereitstellung und Pflege aller Unterlagen für neue Teammitglieder.

**KI-Funktion:**  
- Automatische Willkommensnachricht
- Checklisten-Generator

**Checkliste:**  
- [x] Onboarding-Guide verteilt
- [x] Ansprechpartner benannt
- [x] Rechte/Freigaben vergeben
""",
    },
    # 70
    {
        "filename": "prompt_offboarding_docs",
        "title": "Offboarding-Dokumentation",
        "content": """
# Offboarding-Dokumentation

**Zweck:**  
Dokumentation aller Schritte beim Austritt von Teammitgliedern (Übergaben, Rechteentzug, Feedback).

**Automation:**  
- Checklistengenerierung
- Rechte- und Zugriffsmanagement

**Checkliste:**  
- [x] Übergabe dokumentiert
- [x] Rechte entzogen
- [x] Exit-Gespräch geführt
""",
    },
    # 71
    {
        "filename": "prompt_deliverable_handover",
        "title": "Lieferobjekt-Übergabe dokumentieren",
        "content": """
# Lieferobjekt-Übergabe dokumentieren

**Zweck:**  
Festhalten der Übergabe von Projektergebnissen/Lieferobjekten an Kunden oder interne Empfänger.

**KI-Funktion:**  
- Automatische Erstellung einer Übergabebestätigung
- Nachverfolgung von Rückmeldungen

**Checkliste:**  
- [x] Abnahmeprotokoll erstellt
- [x] Empfänger bestätigt
- [x] Feedback eingeholt
""",
    },
    # 72
    {
        "filename": "prompt_acceptance_report",
        "title": "Abnahmeprotokoll erstellen",
        "content": """
# Abnahmeprotokoll erstellen

**Zweck:**  
Erstellung eines Abnahmeprotokolls nach Übergabe eines Liefergegenstands/Meilensteins.

**KI/Automation:**  
- Auto-Vorlagen für Abnahmekriterien
- Automatische Checklisten-Erstellung

**Checkliste:**  
- [x] Kriterien geprüft
- [x] Abnahme dokumentiert
- [x] Unterschrift vorliegend
""",
    },
    # 73
    {
        "filename": "prompt_feedback_loop",
        "title": "Rückmeldeschleife implementieren",
        "content": """
# Rückmeldeschleife implementieren

**Zweck:**  
Dokumentation aller Feedbacks, Nachbesserungen und Änderungswünsche nach Review/Abnahme.

**Automation:**  
- Automatische Aufgaben-Erstellung aus Feedback
- Statusverfolgung bis Erledigung

**Checkliste:**  
- [x] Feedback gesammelt
- [x] Aufgaben angelegt
- [x] Änderungen umgesetzt
""",
    },
    # 74
    {
        "filename": "prompt_archiving_strategy",
        "title": "Archivierungsstrategie definieren",
        "content": """
# Archivierungsstrategie definieren

**Zweck:**  
Definition und Dokumentation des Vorgehens zur Ablage aller Projektdaten (Fristen, Medien, Zugriffsrechte).

**Automation:**  
- Erinnerungsfunktion zur Archivierung
- Compliance-Check

**Checkliste:**  
- [x] Archivierungsplan erstellt
- [x] Zugriffsrechte geregelt
- [x] Fristen dokumentiert
""",
    },
    # 75
    {
        "filename": "prompt_data_deletion_policy",
        "title": "Löschkonzept dokumentieren",
        "content": """
# Löschkonzept dokumentieren

**Zweck:**  
Definition und Dokumentation des Vorgehens zum datenschutzkonformen Löschen sensibler Daten.

**KI/Automation:**  
- Automatische Erinnerung an Löschfristen
- Nachweis gelöschter Datensätze

**Checkliste:**  
- [x] Löschkonzept erstellt
- [x] Fristen hinterlegt
- [x] Löschprotokoll geführt
""",
    },
]

now = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")

for idx, scene in enumerate(scenes, 51):
    timestamp = datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")
    fname = f"{scene['filename']}_{timestamp}.md"
    content = scene["content"].replace("{now}", timestamp)
    with open(os.path.join(MEMORY_DIR, fname), "w", encoding="utf-8") as f:
        f.write(f"# {scene['title']}\n")
        f.write(content.strip() + "\n\n")
        f.write(
            f"---\n\n**Szene:** {idx} / 150\n**Dateiname:** {fname}\n**Erstellt am:** {timestamp}\n**Pfad:** {MEMORY_DIR}/{fname}\n"
        )

print(f"✅ 25 KI-fähige Memory-Dateien (Szene 51–75) erzeugt in: {MEMORY_DIR}")
