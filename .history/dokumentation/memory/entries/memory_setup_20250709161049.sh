#!/usr/bin/env bash

MEMORY_DIR="$HOME/Dokumente/Workspace/Projekte/projekt_1_hyperdashboard/dokumentation/memory/entries"
mkdir -p "$MEMORY_DIR"

# Titel-Liste für die Szenen
titles=(
        "parse_request|Parse Request: Analyse einer neuen Nutzeranfrage"
        "load_memory|Memory laden: Laden und Verarbeiten des Memory-Index und relevanter Einträge"
        "code_scan|Code-Scan: Quellcode-Scan im dashboard/-Verzeichnis"
        "fusion_struktur|Fusion & Struktur: Zusammenführung von Memory-Inhalten und Quellcode"
        "compose_output|Compose Output: Generierung des Enddokuments im Markdown-Format"
        "validate_paths|Pfad- und Namenskonformität prüfen: Validierung aller Dateipfade und Namen"
        "save_document|Dokument speichern: Abspeichern des Outputs inkl. Zeitstempel"
        "error_handling|Fehlerbehandlung: Protokollierung und Analyse von Fehlern"
        "final_output|Erstellung der finalen Prompt-Datei: Bereitstellung als .md-Datei"
        "checklist_done|Checkliste abhaken: Überprüfung der vollständigen Bearbeitung (§3)"
        "input_validation|Input-Validierung: Prüfung aller Eingaben auf Vollständigkeit und Format"
        "version_control|Versionskontrolle: Beschreibung der aktuellen Version und Nachvollziehbarkeit"
        "role_permission_check|Rollen- und Berechtigungsprüfung: Validierung der Nutzerrechte"
        "workflow_logging|Logging des Arbeitsablaufs: Dokumentation aller Prozessschritte"
        "event_notification|Ereignisbenachrichtigung: Automatische Benachrichtigung relevanter Stellen"
        "resource_check|Ressourcen-Check: Überprüfung aller benötigten Ressourcen"
        "ai_validation|KI-Unterstützte Validierung: Einsatz von KI-Modulen zur Plausibilitätsprüfung"
        "backup_restore|Backup/Restore-Protokoll: Dokumentation aller Backups und Wiederherstellungen"
        "interface_check|Schnittstellenprüfung: Test und Dokumentation aller Schnittstellen"
        "final_review_release|Abschluss-Review & Freigabe: Zusammenfassende Überprüfung und Freigabe"
        "auto_quality_check|Automatisierte Qualitätsprüfung: Einsatz automatisierter Tools"
        "user_feedback|Benutzerfeedback erfassen: Dokumentation von Nutzerfeedback"
        "task_linking|Task-/Ticket-Verknüpfung: Zuordnung zu Aufgaben oder Tickets"
        "resource_optimization|Ressourcenoptimierung: Maßnahmen zur Optimierung des Ressourcenverbrauchs"
        "time_tracking|Zeitprotokollierung: Erfassung und Analyse der Prozesszeiten"
        "incident_management|Incident Management: Dokumentation von Störungen und Maßnahmen"
        "auto_reporting|Automatisiertes Reporting: Generierung regelmäßiger Berichte"
        "compliance_check|Datenschutz-/Compliance-Check: Prüfung der Einhaltung von Regeln"
        "dependency_check|Abhängigkeiten prüfen: Validierung technischer und personeller Abhängigkeiten"
        "lessons_learned|Lessons Learned dokumentieren: Festhalten wichtiger Erkenntnisse"
        "task_archiving|Archivierung abgeschlossener Tasks: Dokumentation und Verschiebung ins Archiv"
        "auto_monitoring|Automatisiertes Monitoring: Erfassung von Systemzustand und Alerts"
        "rollback_strategy|Rollback-/Wiederherstellungsstrategie: Planung von Rollback-Mechanismen"
        "api_documentation|API-Dokumentation erstellen: Pflege der technischen API-Dokumentation"
        "run_auto_tests|Automatisierte Tests ausführen: Protokollierung automatisierter Tests"
        "security_scan|Security-Scan durchführen: Sicherheitsüberprüfungen und Dokumentation"
        "config_management|Konfigurationsmanagement: Verwaltung aller relevanten Konfigurationen"
        "change_management|Change Management: Protokollierung und Genehmigung von Änderungen"
        "documentation_update|Dokumentationsupdate: Aktualisierung bestehender Dokumentationen"
        "knowledge_sharing|Knowledge Sharing & Onboarding: Wissensweitergabe und Onboarding"
        "release_management|Release Management: Planung und Dokumentation von Releases"
        "stakeholder_communication|Stakeholder-Kommunikation: Nachweis aller Kommunikationen"
        "budget_controlling|Budget- und Ressourcencontrolling: Dokumentation der Budgetverwendung"
        "vendor_management|Lieferanten-/Dienstleister-Management: Erfassung aller Interaktionen"
        "infrastructure_management|Infrastrukturmanagement: Verwaltung aller Infrastrukturkomponenten"
        "license_management|Lizenzmanagement: Dokumentation genutzter Softwarelizenzen"
        "interface_management|Schnittstellenmanagement: Verwaltung aller Schnittstellen"
        "migration_log|Migrationsprotokoll: Dokumentation aller Migrationen"
        "benchmarking|Benchmarking & Vergleich: Vergleich von Performance und Qualität"
        "project_closure_report|Projektschlussbericht: Zusammenfassender Abschlussbericht"
        "maintenance_log|Wartungsprotokoll: Dokumentation aller Wartungsarbeiten"
        "system_shutdown|Systemabschaltung/Stilllegung: Planung und Dokumentation der Stilllegung"
        "user_management|Benutzerverwaltung: Verwaltung aller Benutzerkonten"
        "sla_monitoring|Service-Level-Monitoring: Überwachung der SLA-Einhaltung"
        "contract_management|Vertragsmanagement: Verwaltung aller Verträge"
        "training_log|Schulungsnachweis: Dokumentation aller Schulungen"
        "external_audit|Externe Audits: Protokollierung aller externen Audits"
        "emergency_management|Notfallmanagement: Dokumentation von Notfällen"
        "resource_release|Automatisierte Ressourcenfreigabe: Protokollierung der Freigabe"
        "innovation_management|Innovationsmanagement: Bewertung neuer Ideen und Technologien"
        "business_continuity_plan|Business-Continuity-Plan: Notfallplan zur Aufrechterhaltung des Betriebs"
        "change_request_tracking|Change-Request-Tracking: Nachverfolgung aller Change-Requests"
        "stakeholder_survey|Stakeholder-Zufriedenheitsumfrage: Durchführung und Auswertung"
        "roadmap_update|Roadmap-Update: Aktualisierung der Projekt-Roadmap"
        "internal_communication|Kommunikationsprotokoll intern: Nachweis aller internen Kommunikationen"
        "external_communication|Kommunikationsprotokoll extern: Nachweis aller externen Kommunikationen"
        "asset_management|Asset-Management: Verwaltung aller physischen und digitalen Assets"
        "service_catalog|Servicekatalog pflegen: Erstellung und Pflege des Servicekatalogs"
        "onboarding_docs|Onboarding-Dokumentation: Bereitstellung von Onboarding-Unterlagen"
        "offboarding_docs|Offboarding-Dokumentation: Dokumentation des Austrittsprozesses"
        "deliverable_handover|Lieferobjekt-Übergabe dokumentieren: Festhalten der Übergabe"
        "acceptance_report|Abnahmeprotokoll erstellen: Dokumentation der Abnahme"
        "feedback_loop|Rückmeldeschleife implementieren: Einrichtung von Feedbackschleifen"
        "archiving_strategy|Archivierungsstrategie definieren: Planung der Archivierung"
        "data_deletion_policy|Löschkonzept dokumentieren: Vorgehen zum sicheren Löschen"
        "cost_transparency|Kostentransparenz herstellen: Offenlegung aller Kosten"
        "delivery_monitoring|Lieferterminüberwachung: Überwachung aller Liefertermine"
        "maturity_assessment|Reifegradbewertung: Bewertung des Projekt- oder Systemreifegrads"
        "project_success_metrics|Projekterfolg messen: Auswertung von KPIs"
        "sustainability_management|Nachhaltigkeitsmanagement: Förderung nachhaltiger Praktiken"
        "license_renewal|Lizenzverlängerung protokollieren: Nachweis der Verlängerung von Lizenzen"
        "escalation_management|Eskalationsmanagement: Dokumentation aller Eskalationsfälle"
        "investment_planning|Investitionsplanung: Planung und Nachweis geplanter Investitionen"
        "admin_audit_log|Audit-Log für Admin-Aktionen: Protokollierung aller Admin-Handlungen"
        "contract_termination|Vertragskündigung dokumentieren: Nachweis und Ablauf der Kündigung"
        "data_breach|Datenschutzverletzungen melden: Protokollierung und Meldung von Vorfällen"
        "comm_strategy|Kommunikationsstrategie entwickeln: Nachweis der Kommunikationsstrategie"
        "project_goals|Projektziele dokumentieren: Sammlung und Beschreibung der Ziele"
        "implementation_risks|Umsetzungsrisiken festhalten: Identifikation und Bewertung"
        "approval_process|Freigabeverfahren protokollieren: Dokumentation der Freigabeprozesse"
        "work_council_communication|Betriebsrat-Kommunikation: Nachweis aller Kontakte"
        "it_security_incident|IT-Sicherheitsvorfälle dokumentieren: Protokoll aller Incidents"
        "knowledge_gap|Wissenslücken identifizieren: Sammlung und Analyse erkannter Lücken"
        "remote_policy|Remote-Arbeitsrichtlinie: Regeln für Remote-Work/Hybridmodelle"
        "it_inventory|IT-Asset-Inventur: Durchführung und Protokoll der IT-Inventur"
        "user_acceptance_test|User Acceptance Test (UAT): Planung und Auswertung"
        "deliverable_tracking|Lieferobjekt-Tracking: Nachverfolgung aller Projektobjekte"
        "api_key_management|API-Key-Management: Verwaltung und Protokollierung aller API-Keys"
        "multi_project_dependency|Multi-Projekt-Abhängigkeiten: Dokumentation aller Abhängigkeiten"
        "bonus_payment_log|Rückvergütung & Boni dokumentieren: Protokollierung von Boni"
        "vendor_selection|Lieferantenauswahl dokumentieren: Auswahlprozess und Kriterien"
        "infrastructure_upgrade|Infrastruktur-Upgrade: Planung und Nachweis von Upgrades"
        "project_marketing|Projektmarketing: Maßnahmen zur Außendarstellung"
        "change_impact_analysis|Change-Impact-Analyse: Bewertung der Auswirkungen von Änderungen"
        "comm_channel_review|Kommunikationskanäle überprüfen: Prüfung aller Kanäle"
        "internal_audit|Interne Revision: Durchführung interner Prüfungen"
        "knowledge_sharing_session|Wissensaustausch-Sessions: Planung und Auswertung"
        "data_integrity_check|Datenintegritätsprüfung: Sicherstellung der Datenintegrität"
        "test_log|Testprotokolle: Dokumentation aller Testergebnisse"
        "legacy_data_migration|Migration von Altdaten: Planung und Protokoll der Migration"
        "synergy_identification|Synergiepotenziale identifizieren: Analyse möglicher Synergien"
        "open_source_compliance|Open-Source-Compliance: Einhaltung aller Lizenzbedingungen"
        "third_party_tool_review|Review von Drittanbietertools: Bewertung externer Tools"
        "deviation_analysis|Abweichungsanalyse: Bewertung von Plan-Ist-Abweichungen"
        "exit_strategy|Exit-Strategie dokumentieren: Definition einer Exit-Strategie"
        "forecast|Forecast erstellen: Prognose wichtiger Kennzahlen"
        "queue_management|Warteschlangenmanagement: Verwaltung von Aufgabenwarteschlangen"
        "cross_functional_collab|Funktionsübergreifende Zusammenarbeit: Förderung der Zusammenarbeit"
        "retrospective|Retrospektive: Durchführung und Dokumentation von Retrospektiven"
        "architecture_decisions|Architekturentscheidungen dokumentieren: Nachweis aller Entscheidungen"
        "goal_achievement|Zielerreichungsgrad messen: Bewertung der Zielerreichung"
        "test_environment_management|Testumgebung verwalten: Aufbau und Pflege der Testumgebungen"
        "innovation_workshop|Innovationsworkshop dokumentieren: Durchführung und Auswertung"
        "data_governance|Data-Governance-Protokoll: Nachweis aller Maßnahmen zur Datenverwaltung"
        "scalability_test|Skalierbarkeit testen: Durchführung von Skalierungstests"
        "user_satisfaction|Benutzerzufriedenheit erheben: Nutzerbefragungen zur Zufriedenheit"
        "audit_proof_storage|Revisionssichere Ablage nachweisen: Dokumentation der Ablage"
        "competitor_analysis|Wettbewerbsanalyse: Analyse von Wettbewerbern und Markttrends"
        "target_group_analysis|Zielgruppenanalyse: Beschreibung der adressierten Zielgruppen"
        "prioritization_matrix|Priorisierungsmatrix erstellen: Entwicklung einer Priorisierungsmatrix"
        "prototype_dev|Prototypenentwicklung dokumentieren: Beschreibung und Auswertung"
        "api_usage_stats|API-Usage-Statistik: Analyse der API-Nutzung"
        "performance_tuning|Performance-Tuning protokollieren: Maßnahmen zur Leistungsoptimierung"
        "sprint_planning|Sprint-Planung dokumentieren: Planung und Ziele für jeden Sprint"
        "regression_analysis|Regressionsanalyse: Auswertung von Regressionstests"
        "cicd_pipeline|CI/CD-Pipeline dokumentieren: Beschreibung der Pipeline-Abläufe"
        "experiment_tracking|Experiment-Tracking: Protokollierung aller Experimente"
        "incident_review|Incident-Review: Nachbetrachtung und Auswertung von Zwischenfällen"
        "deliverable_scope|Lieferumfang dokumentieren: Nachweis der final gelieferten Leistungen"
        "final_presentation|Abschlusspräsentation: Dokumentation der finalen Präsentation"
    )
    # ...existing code...
)

for i in $(seq 1 150); dofor i in $(seq 1 150); do
    idx=$((i-1))
    if [ $idx -lt ${#titles[@]} ]; then
        entry="${titles[$idx]}"
    else
        entry="szene_$i|Arbeitsschritt $i"
    fi
    # ...
done
    idx=$((i-1))
    if [ $idx -lt ${#titles[@]} ]; then
        entry="${titles[$idx]}"
    else
        entry="szene_$i|Arbeitsschritt $i"
    fi
    key="${entry%%|*}"
    desc="${entry#*|}"

    timestamp=$(date -u +"%Y-%m-%dT%H-%M-%SZ")
    fname="prompt_${key}_${timestamp}.md"

    cat > "$MEMORY_DIR/$fname" <<EOF
# $desc

**Szene:** $i / 150  
**Dateiname:** $fname  
**Erstellt am:** $timestamp  
**Pfad:** $MEMORY_DIR/$fname

## Inhalt  
- [ ] Hier dokumentierst du den jeweiligen Arbeitsschritt, alle Events, Ergebnisse und ggf. Fehler.

---
EOF

    sleep 1
done

echo "✅ Alle 150 Memory-Dokumentationsdateien automatisch angelegt in:"
echo "$MEMORY_DIR"