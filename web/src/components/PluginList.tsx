import { useEffect, useState } from "react";
import { api } from "../api/client";

export default function PluginList() {
  const [plugins, setPlugins] = useState<any[]>([]);
  useEffect(() => {
    api.plugins().then(setPlugins).catch(console.error);
  }, []);
  return (
    <div className="card" style={{ marginTop: 16 }}>
      <h2>Plugins ({plugins.length})</h2>
      <ul>
        {plugins.map((p) => (
          <li key={p.name}>
            <b>{p.name}</b> <span className="muted">{p.kind} · {p.state}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
