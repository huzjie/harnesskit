import { useEffect, useState } from "react";
import { api } from "../api/client";

export default function ToolList() {
  const [tools, setTools] = useState<any[]>([]);
  useEffect(() => {
    api.tools().then(setTools).catch(console.error);
  }, []);
  return (
    <div className="card">
      <h2>Tools ({tools.length})</h2>
      <ul>
        {tools.map((t) => (
          <li key={t.name}>
            <b>{t.name}</b> <span className="muted">— {t.description}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
