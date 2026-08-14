import { useState } from "react";
import { api, AgentRunResult } from "../api/client";

export default function Chat() {
  const [task, setTask] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<AgentRunResult | null>(null);
  const [loop, setLoop] = useState("react");

  async function run() {
    if (!task.trim()) return;
    setLoading(true);
    setResult(null);
    try {
      const r = await api.chat(task, { loop });
      setResult(r);
    } catch (e) {
      setResult({ ok: false, answer: String(e), steps: [], total_tokens: 0, elapsed_ms: 0 });
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="card">
      <h2>Agent chat</h2>
      <select value={loop} onChange={(e) => setLoop(e.target.value)}>
        <option value="react">react</option>
        <option value="plan-execute">plan-execute</option>
        <option value="autonomous">autonomous</option>
      </select>
      <textarea
        value={task}
        onChange={(e) => setTask(e.target.value)}
        placeholder="Describe a task for the agent..."
      />
      <button onClick={run} disabled={loading}>
        {loading ? "Running..." : "Run"}
      </button>
      {result && (
        <div className="answer">
          <div className="muted">
            {result.ok ? "ok" : "error"} · {result.total_tokens} tokens ·{" "}
            {result.elapsed_ms.toFixed(0)}ms
          </div>
          <div>{result.answer}</div>
          {result.steps.length > 0 && (
            <div className="steps">
              {result.steps.map((s, i) => (
                <div className="step" key={i}>
                  <span className="kind">{s.kind}</span>{" "}
                  {s.tool_name ? <b>{s.tool_name}</b> : ""}
                  <div>{s.content || s.tool_output}</div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
