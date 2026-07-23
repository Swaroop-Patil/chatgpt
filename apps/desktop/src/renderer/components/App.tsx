import { useEffect, useState } from 'react';
import { getHealth, listProjects, ProjectRead } from '../services/api';

export function App(): JSX.Element {
  const [status, setStatus] = useState('connecting');
  const [projects, setProjects] = useState<ProjectRead[]>([]);

  useEffect(() => {
    void getHealth().then((health) => setStatus(health.status)).catch(() => setStatus('offline'));
    void listProjects().then(setProjects).catch(() => setProjects([]));
  }, []);

  return (
    <main className="shell">
      <section className="hero">
        <p className="eyebrow">DocuForge AI</p>
        <h1>Documentary production workspace</h1>
        <p>Foundation milestone: Electron, React, FastAPI, SQLite, configuration, logging, and tests.</p>
        <span className={`status status-${status}`}>Backend: {status}</span>
      </section>
      <section className="panel">
        <h2>Projects</h2>
        {projects.length === 0 ? <p>No projects yet. Create workflows arrive in the next milestone.</p> : projects.map((project) => <article key={project.id}>{project.name}</article>)}
      </section>
    </main>
  );
}
