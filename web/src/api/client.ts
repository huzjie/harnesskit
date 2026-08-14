export interface AgentStep {
  index: number;
  kind: string;
  content: string;
  tool_name?: string | null;
  tool_output?: string | null;
}

export interface AgentRunResult {
  ok: boolean;
  answer: string;
  steps: AgentStep[];
  total_tokens: number;
  elapsed_ms: number;
  error?: string | null;
}

export interface HealthResponse {
  status: string;
  version: string;
  models: string[];
  tools: string[];
  plugins: number;
}

const BASE = "";

async function j<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${BASE}${path}`, {
    ...init,
    headers: { "Content-Type": "application/json" },
  });
  if (!res.ok) throw new Error(`${res.status}: ${await res.text()}`);
  return (await res.json()) as T;
}

export const api = {
  health: () => j<HealthResponse>("/healthz"),
  chat: (task: string, opts: Record<string, unknown> = {}) =>
    j<AgentRunResult>("/chat", { method: "POST", body: JSON.stringify({ task, ...opts }) }),
  tools: () => j<any[]>("/tools"),
  plugins: () => j<any[]>("/plugins"),
  models: () => j<any[]>("/agents/models"),
};
