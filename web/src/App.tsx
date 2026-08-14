import { useEffect, useState } from "react";
import { api, HealthResponse } from "./api/client";
import Chat from "./components/Chat";
import PluginList from "./components/PluginList";
import ToolList from "./components/ToolList";

export default function App() {
  const [health, setHealth] = useState<HealthResponse | null>(null);

  useEffect(() => {
    api.health().then(setHealth).catch(console.error);
  }, []);

  return (
    <div className="app">
      <header>
        <h1>harnesskit console</h1>
        {health && (
          <>
            <span className={`badge ${health.status === "ok" ? "ok" : ""}`}>
              {health.status} · v{health.version}
            </span>
            <span className="badge">{health.plugins} plugins</span>
            <span className="badge">{health.models.length} models</span>
          </>
        )}
      </header>
      <div className="grid" style={{ marginBottom: 16 }}>
        <Chat />
        <div>
          <ToolList />
          <PluginList />
        </div>
      </div>
    </div>
  );
}
