<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <title>Hyperdashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
      body { font-family: Arial, sans-serif; background: #171a20; color: #fff; margin: 0; }
      header { background: #2b2f36; padding: 16px; }
      main { padding: 24px; max-width: 900px; margin: auto; }
      .status { display: flex; align-items: center; gap: 12px; margin-bottom: 24px; }
      .ampel { width: 20px; height: 20px; border-radius: 50%; background: #4CAF50; border: 2px solid #111; }
      section { background: #23272b; border-radius: 8px; padding: 20px; margin-bottom: 32px; }
      h2 { color: #90caf9; }
    </style>
</head>
<body>
  <header>
    <h1>🚦 Hyperdashboard</h1>
  </header>
  <main>
    <div class="status">
      <div class="ampel" id="system-status"></div>
      <span id="system-status-text">Systemstatus: <b>Unbekannt</b></span>
    </div>
    <section>
      <h2>Memory-Einträge</h2>
      <div id="memory-list">Lade Daten…</div>
    </section>
  </main>
  <script>
    async function fetchStatus() {
      try {
        let res = await fetch('/api/system_status');
        let data = await res.json();
        let ampel = document.getElementById('system-status');
        let text = document.getElementById('system-status-text');
        if (data.status === "healthy") {
          ampel.style.background = "#4CAF50";
          text.innerHTML = "Systemstatus: <b>OK</b>";
        } else if (data.status === "warning") {
          ampel.style.background = "#FF9800";
          text.innerHTML = "Systemstatus: <b>Warnung</b>";
        } else if (data.status === "error") {
          ampel.style.background = "#F44336";
          text.innerHTML = "Systemstatus: <b>Fehler</b>";
        } else {
          ampel.style.background = "#BDBDBD";
          text.innerHTML = "Systemstatus: <b>Unbekannt</b>";
        }
      } catch (e) {}
    }
    fetchStatus();
    setInterval(fetchStatus, 10000);

    async function fetchMemory() {
      try {
        let res = await fetch('/api/memory_list');
        let data = await res.json();
        let list = document.getElementById('memory-list');
        if (data.entries && data.entries.length > 0) {
          list.innerHTML = '<ul>' +
          data.entries.map(entry => `<li>${entry}</li>`).join('') +
          '</ul>';
        } else {
          list.innerHTML = 'Keine Einträge gefunden.';
        }
      } catch (e) {
        document.getElementById('memory-list').innerHTML = 'Fehler beim Laden der Daten.';
      }
    }
    fetchMemory();
    setInterval(fetchMemory, 10000);
  </script>
</body>
</html>
