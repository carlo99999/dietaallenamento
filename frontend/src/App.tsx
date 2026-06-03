import { useState } from "react";
import Dashboard from "./pages/Dashboard";
import Program from "./pages/Program";
import Workouts from "./pages/Workouts";
import Nutrition from "./pages/Nutrition";
import Weight from "./pages/Weight";

type Tab = "dash" | "program" | "workouts" | "nutrition" | "weight";

const TABS: { id: Tab; label: string; icon: string }[] = [
  { id: "dash", label: "Home", icon: "🏠" },
  { id: "program", label: "Scheda", icon: "📋" },
  { id: "workouts", label: "Log", icon: "🏋️" },
  { id: "nutrition", label: "Dieta", icon: "🍚" },
  { id: "weight", label: "Peso", icon: "⚖️" },
];

export default function App() {
  const [tab, setTab] = useState<Tab>("dash");

  return (
    <div className="app">
      <header className="topbar">
        <h1>BJJ Tracker</h1>
        <p>Ipertrofia + performance · diabete tipo 1 · lean bulk 85→90 kg</p>
      </header>

      {tab === "dash" && <Dashboard />}
      {tab === "program" && <Program />}
      {tab === "workouts" && <Workouts />}
      {tab === "nutrition" && <Nutrition />}
      {tab === "weight" && <Weight />}

      <nav className="tabs">
        {TABS.map((t) => (
          <button
            key={t.id}
            className={tab === t.id ? "active" : ""}
            onClick={() => setTab(t.id)}
          >
            <span className="ico">{t.icon}</span>
            {t.label}
          </button>
        ))}
      </nav>
    </div>
  );
}
