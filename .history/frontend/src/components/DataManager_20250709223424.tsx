
import React, { useState, useEffect } from 'react';

// Typdefinitionen
type Dataset = {
  id: string;
  name: string;
  description?: string;
  data_type: string;
  tags: string[];
  added_date: string;
  file_count: number;
  size_bytes: number;
};

  // @ts-ignore
  const API_BASE = (process as any).env.REACT_APP_API_URL || 'http://localhost:8000';
  total_datasets: number;
  total_size_mb: number;
  avg_size_mb: number;
  data_types: { [key: string]: number };
};

const DataManager: React.FC = () => {
  const [datasets, setDatasets] = useState<Dataset[]>([]);
  const [stats, setStats] = useState<DataStats | null>(null);
  const [loading, setLoading] = useState(true);
  const [uploadFile, setUploadFile] = useState<File | null>(null);
  const [uploadForm, setUploadForm] = useState({
    name: '',
    description: '',
    data_type: 'general',
    tags: ''
  });
  const [showUpload, setShowUpload] = useState(false);

  // API Base URL
  const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000';

  // Lade Datasets und Statistiken
  const loadData = async () => {
    try {
      setLoading(true);
  const handleUpload = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
      const datasetsResponse = await fetch(`${API_BASE}/data/datasets`);
      if (datasetsResponse.ok) {
        const datasetsData = await datasetsResponse.json();
        setDatasets(datasetsData.datasets || []);
      }
      
      // Lade Statistiken
      const statsResponse = await fetch(`${API_BASE}/data/stats`);
      if (statsResponse.ok) {
        const statsData = await statsResponse.json();
        setStats(statsData.stats);
      }
    } catch (error) {
      console.error('Fehler beim Laden der Daten:', error);
    } finally {
      setLoading(false);
    }
  };

  // Upload Dataset
  const handleUpload = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!uploadFile) {
      alert('Bitte wählen Sie eine Datei aus');
      return;
    }

    const formData = new FormData();
    formData.append('file', uploadFile);
    formData.append('name', uploadForm.name);
    formData.append('description', uploadForm.description);
    formData.append('data_type', uploadForm.data_type);
    formData.append('tags', uploadForm.tags);

    try {
      const response = await fetch(`${API_BASE}/data/upload`, {
        method: 'POST',
        body: formData
      });

      if (response.ok) {
        alert('Dataset erfolgreich hochgeladen!');
        setShowUpload(false);
        setUploadForm({ name: '', description: '', data_type: 'general', tags: '' });
        setUploadFile(null);
        loadData(); // Daten neu laden
      } else {
        const errorData = await response.json();
        alert(`Fehler beim Upload: ${errorData.detail}`);
      }
    } catch (error) {
      console.error('Upload-Fehler:', error);
      alert('Fehler beim Upload');
    }
  };

  // Dataset löschen
  const handleDelete = async (datasetId: string) => {
    if (!window.confirm('Dataset wirklich löschen?')) {
      return;
    }

    try {
      const response = await fetch(`${API_BASE}/data/datasets/${datasetId}`, {
        method: 'DELETE'
      });

      if (response.ok) {
        alert('Dataset erfolgreich gelöscht!');
        loadData(); // Daten neu laden
      } else {
        const errorData = await response.json();
        alert(`Fehler beim Löschen: ${errorData.detail}`);
      }
    } catch (error) {
      console.error('Lösch-Fehler:', error);
      alert('Fehler beim Löschen');
    }
  };

  // Formatiere Dateigröße
  const formatSize = (bytes: number): string => {
    if (bytes === 0) return '0 B';
    const k = 1024;
    const sizes = ['B', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  };

  // Formatiere Datum
  const formatDate = (dateString: string): string => {
    return new Date(dateString).toLocaleDateString('de-DE', {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  useEffect(() => {
    loadData();
  }, []);

  if (loading) {
    return <div className="data-manager loading">Lade Daten...</div>;
  }

  return (
    <div className="data-manager">
      <div className="data-manager-header">
        <h2>📊 Daten-Management</h2>
        <button 
          className="btn-primary"
          onClick={() => setShowUpload(!showUpload)}
        >
          ➕ Neues Dataset
        </button>
      </div>

      {/* Statistiken */}
      {stats && (
        <div className="stats-grid">
          <div className="stat-card">
            <h3>Datasets</h3>
            <div className="stat-value">{stats.total_datasets}</div>
          </div>
          <div className="stat-card">
            <h3>Gesamtgröße</h3>
            <div className="stat-value">{stats.total_size_mb.toFixed(1)} MB</div>
                onChange={(e: React.ChangeEvent<HTMLInputElement>) => setUploadForm({...uploadForm, name: e.target.value})}
          <div className="stat-card">
            <h3>Durchschnittsgröße</h3>
            <div className="stat-value">{stats.avg_size_mb.toFixed(1)} MB</div>
          </div>
                onChange={(e: React.ChangeEvent<HTMLSelectElement>) => setUploadForm({...uploadForm, data_type: e.target.value})}
            <h3>Datentypen</h3>
            <div className="stat-value">{Object.keys(stats.data_types).length}</div>
          </div>
        </div>
      )}

      {/* Upload-Formular */}
      {showUpload && (
        <div className="upload-form">
          <h3>Neues Dataset hinzufügen</h3>
          <form onSubmit={handleUpload}>
            <div className="form-row">
              <input
                type="text"
              onChange={(e: React.ChangeEvent<HTMLTextAreaElement>) => setUploadForm({...uploadForm, description: e.target.value})}
                value={uploadForm.name}
                onChange={(e) => setUploadForm({...uploadForm, name: e.target.value})}
                required
              />
              <select
              onChange={(e: React.ChangeEvent<HTMLInputElement>) => setUploadForm({...uploadForm, tags: e.target.value})}
                onChange={(e) => setUploadForm({...uploadForm, data_type: e.target.value})}
              >
                <option value="general">Allgemein</option>
              onChange={(e: React.ChangeEvent<HTMLInputElement>) => setUploadFile(e.target.files?.[0] || null)}
                <option value="json">JSON</option>
                <option value="xml">XML</option>
                <option value="api">API-Daten</option>
                <option value="logs">Logs</option>
                <option value="images">Bilder</option>
                <option value="documents">Dokumente</option>
              </select>
            </div>
            <textarea
              placeholder="Beschreibung (optional)"
              value={uploadForm.description}
              onChange={(e) => setUploadForm({...uploadForm, description: e.target.value})}
            />
            <input
              type="text"
              placeholder="Tags (komma-getrennt)"
              value={uploadForm.tags}
              onChange={(e) => setUploadForm({...uploadForm, tags: e.target.value})}
            />
            <input
              type="file"
            {datasets.map((dataset: Dataset) => (
              required
            />
            <div className="form-actions">
              <button type="submit" className="btn-primary">Upload</button>
              <button type="button" onClick={() => setShowUpload(false)}>Abbrechen</button>
            </div>
          </form>
        </div>
      )}

      {/* Dataset-Liste */}
      <div className="datasets-list">
        <h3>Verfügbare Datasets ({datasets.length})</h3>
        
        {datasets.length === 0 ? (
          <div className="empty-state">
            <p>Noch keine Datasets vorhanden.</p>
            <button onClick={() => setShowUpload(true)}>Erstes Dataset hinzufügen</button>
          </div>
        ) : (
          <div className="datasets-grid">
            {datasets.map((dataset) => (
              <div key={dataset.id} className="dataset-card">
                    {dataset.tags.map((tag: string, index: number) => (
                      <span key={index} className="tag">{tag}</span>
                    ))}
                    {dataset.data_type}
                  </span>
                </div>
                
                <div className="dataset-meta">
                  <p><strong>ID:</strong> {dataset.id}</p>
                  <p><strong>Hinzugefügt:</strong> {formatDate(dataset.added_date)}</p>
                  <p><strong>Dateien:</strong> {dataset.file_count}</p>
                  <p><strong>Größe:</strong> {formatSize(dataset.size_bytes)}</p>
                </div>
                
                {dataset.description && (
                  <div className="dataset-description">
                    <p>{dataset.description}</p>
                  </div>
                )}
                
                {dataset.tags.length > 0 && (
                  <div className="dataset-tags">
                    {dataset.tags.map((tag, index) => (
                      <span key={index} className="tag">{tag}</span>
                    ))}
                  </div>
                )}
                
                <div className="dataset-actions">
                  <button className="btn-secondary">Details</button>
                  <button className="btn-secondary">Verarbeiten</button>
                  <button 
                    className="btn-danger"
                    onClick={() => handleDelete(dataset.id)}
                  >
                    Löschen
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default DataManager;
