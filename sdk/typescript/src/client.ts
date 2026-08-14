import type { AgentRunResult, HealthResponse } from "./types.js";

export interface ClientOptions {
  baseUrl?: string;
  apiKey?: string;
  timeoutMs?: number;
}

export class Client {
  readonly baseUrl: string;
  private apiKey?: string;
  private timeoutMs: number;

  constructor(opts: ClientOptions = {}) {
    this.baseUrl = (opts.baseUrl ?? "http://localhost:8000").replace(/\/$/, "");
    this.apiKey = opts.apiKey;
    this.timeoutMs = opts.timeoutMs ?? 300_000;
  }

  private headers(): Record<string, string> {
    const h: Record<string, string> = { "Content-Type": "application/json" };
    if (this.apiKey) h["x-api-key"] = this.apiKey;
    return h;
  }

  private async req<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await fetch(`${this.baseUrl}${path}`, {
      ...init,
      headers: this.headers(),
      signal: AbortSignal.timeout(this.timeoutMs),
    });
    if (!res.ok) throw new Error(`harnesskit API ${res.status}: ${await res.text()}`);
    return (await res.json()) as T;
  }

  health(): Promise<HealthResponse> {
    return this.req<HealthResponse>("/healthz");
  }

  chat(task: string, opts: Record<string, unknown> = {}): Promise<AgentRunResult> {
    return this.req<AgentRunResult>("/chat", {
      method: "POST",
      body: JSON.stringify({ task, ...opts }),
    });
  }

  listTools(): Promise<unknown[]> {
    return this.req<unknown[]>("/tools");
  }

  listModels(): Promise<unknown[]> {
    return this.req<unknown[]>("/agents/models");
  }
}
