export interface AgentStep {
  index: number;
  kind: string;
  content: string;
  tool_name?: string | null;
  tool_input?: Record<string, unknown> | null;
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
