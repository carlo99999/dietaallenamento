import { useEffect, useState } from "react";
import { api } from "../api";
import type { Program } from "../types";

export default function Nutrition() {
  const [program, setProgram] = useState<Program | null>(null);
  const [err, setErr] = useState<string | null>(null);

  useEffect(() => {
    api.get<Program>("/program").then(setProgram).catch((e) => setErr(e.message));
  }, []);

  if (err) return <div className="card alert danger">Errore: {err}. Backend avviato?</div>;
  if (!program) return <div className="card muted">Caricamento…</div>;

  const n = program.nutrition;

  return (
    <>
      <div className="card">
        <h2>Target giornaliero</h2>
        <p className="small muted">{n.calories_range}</p>
        <table>
          <thead><tr><th>Macro</th><th>g/kg</th><th>Grammi</th><th>%</th></tr></thead>
          <tbody>
            {n.macros.map((m) => (
              <tr key={m.macro}><td>{m.macro}</td><td>{m.g_per_kg}</td><td>{m.grams}</td><td>{m.pct}%</td></tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card">
        <h2>Strategia glicemica peri-workout</h2>
        <ul className="clean">
          {Object.entries(n.glycemic_strategy).map(([k, v]) => (
            <li key={k}><strong>{k}:</strong> {v}</li>
          ))}
        </ul>
      </div>

      <div className="card">
        <h2>Giornata tipo</h2>
        <table>
          <tbody>
            {n.meal_example.map((m, i) => (
              <tr key={i}>
                <td style={{ width: "32%" }}>{m.meal}</td>
                <td className="small">{m.food}<div className="muted">{m.note}</div></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card">
        <h2>Integrazione</h2>
        <table>
          <thead><tr><th>Integratore</th><th>Dose</th></tr></thead>
          <tbody>
            {program.supplements.map((s, i) => (
              <tr key={i}>
                <td>{s.name}<div className="small muted">{s.use}</div></td>
                <td className="small">{s.dose}<div className="muted">{s.note}</div></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card">
        <h3>Consigliati</h3>
        <ul className="clean">{n.recommended.map((x, i) => <li key={i}>{x}</li>)}</ul>
        <h3>Da limitare</h3>
        <ul className="clean">{n.limit.map((x, i) => <li key={i}>{x}</li>)}</ul>
      </div>
    </>
  );
}
