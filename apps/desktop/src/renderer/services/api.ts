export interface HealthRead { status: string; service: string }
export interface ProjectRead { id: string; name: string; root_path: string; created_at: string; updated_at: string }

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://127.0.0.1:8765/api/v1';

export async function getHealth(): Promise<HealthRead> {
  const response = await fetch(`${API_BASE_URL}/health`);
  if (!response.ok) throw new Error(`Backend health check failed: ${response.status}`);
  return response.json() as Promise<HealthRead>;
}

export async function listProjects(): Promise<ProjectRead[]> {
  const response = await fetch(`${API_BASE_URL}/projects`);
  if (!response.ok) throw new Error(`Failed to load projects: ${response.status}`);
  return response.json() as Promise<ProjectRead[]>;
}
