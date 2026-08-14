import { Client } from "./client.js";
import type { AgentRunResult } from "./types.js";

export interface AgentOptions {
  loop?: "react" | "plan-execute" | "autonomous";
  tools?: string[];
  systemPrompt?: string;
  maxSteps?: number;
}

export class Agent {
  private client: Client;
  private opts: AgentOptions;

  constructor(opts: AgentOptions = {}, client?: Client) {
    this.client = client ?? new Client();
    this.opts = opts;
  }

  async run(task: string): Promise<AgentRunResult> {
    return this.client.chat(task, {
      loop: this.opts.loop ?? "react",
      tools: this.opts.tools ?? [],
      system_prompt: this.opts.systemPrompt,
      max_steps: this.opts.maxSteps ?? 12,
    });
  }
}
