import { useEffect, useState } from "react";
import { api } from "../api";
import type { BodyweightData } from "../types";

interface ReadinessData {
  history: { id: number; entry_date: string; sleep: number; doms: number; motivation: number; hrv: number | null; notes: string | null }[];
  latest_advice: string | null;
}

export default function Weight() {
  const [bw, setBw] = useState<BodyweightData | null>(null);
  const [readiness, setReadiness] = useState<ReadinessData | null>(null);
  const [weight, setWeight] = useState("");
  const [sleep, setSleep] = useState("7");
  const [doms, setDoms] = useState("7");
  const [motivation, setMotivation] = useState("7");
  const [hrv, setHrv] = useState("");
  const [err, setErr] = useState<string | null>(null);

  function reload() {
    api.get<BodyweightData>("/metrics/bodyweight").then(setBw).catch((e) => setErr(e.message));
    api.get<ReadinessData>("/metrics/readiness").then(setReadiness).catch(() => {});
  }
  useEffect(reload, []);

  async function addWeight() {
    if (!weight) return;
    await api.post("/metrics/bodyweight", { weight_kg: parseFloat(weight) });
    setWeight("");
    reload();
  }

  async function addReadiness() {
    await api.post("/metrics/readiness", {
      sleep: parseInt(sleep, 10), doms: parseInt(doms, 10), motivation: parseInt(motivation, 10),
      hrv: hrv ? parseInt(hrv, 10) : null,
    });
    setHrv("");
    reload();
  }

  const weights = bw?.history.map((h) => h.weight_kg) ?? [];
  const min = Math.min(...weights, 80);
  const max = Math.max(...weights, 90);

  return (
    <>
      {bw && (
        <div className="card">
          <div className="row">
            <div className="stat"><div className="big">{bw.weekly_avg ?? "–"}</div><div className="lbl">Media 7gg (kg)</div></div>
            <div className="stat"><div className="big" style={{ color: "var(--accent)" }}>{bw.target_kg}</div><div className="lbl">Target (kg)</div></div>
            <div className="stat"><div className="big">{bw.to_target_kg ?? "–"}</div><div className="lbl">Mancano (kg)</div></div>
          </div>
          {bw.weekly_trend_kg !== null && <p className="small muted">Trend settimanale: {bw.weekly_trend_kg > 0 ? "+" : ""}{bw.weekly_trend_kg} kg</p>}
          <div className="alert good">{bw.advice}</div>
          {weights.length > 1 && (
            <div className="sparkline" style={{ marginTop: 8 }}>
              {bw.history.slice(-30).map((h, i) => {
                const pct = max > min ? ((h.weight_kg - min) / (max - min)) * 100 : 50;
                return <div key={i} className="col" style={{ height: `${10 + pct * 0.9}%` }} title={`${h.date}: ${h.weight_kg}kg`} />;
              })}
            </div>
          )}
        </div>
      )}

      <div className="card">
        <h2>Peso di oggi</h2>
        <div className="row">
          <input type="number" inputMode="decimal" placeholder="kg" value={weight} onChange={(e) => setWeight(e.target.value)} />
          <button className="btn" onClick={addWeight} disabled={!weight}>Salva</button>
        </div>
        <p className="small muted">Pesati al mattino a digiuno. Conta la media, non il singolo dato.</p>
      </div>

      <div className="card">
        <h2>Readiness di oggi</h2>
        {readiness?.latest_advice && <div className="alert warn">{readiness.latest_advice}</div>}
        <div className="grid2">
          <div className="field"><label>Sonno (1-10)</label><input type="number" min="1" max="10" value={sleep} onChange={(e) => setSleep(e.target.value)} /></div>
          <div className="field"><label>Gambe fresche (1-10)</label><input type="number" min="1" max="10" value={doms} onChange={(e) => setDoms(e.target.value)} /></div>
          <div className="field"><label>Motivazione (1-10)</label><input type="number" min="1" max="10" value={motivation} onChange={(e) => setMotivation(e.target.value)} /></div>
          <div className="field"><label>HRV (opz.)</label><input type="number" value={hrv} onChange={(e) => setHrv(e.target.value)} /></div>
        </div>
        <button className="btn" onClick={addReadiness}>Salva readiness</button>
      </div>

      {readiness && readiness.history.length > 0 && (
        <div className="card">
          <h2>Storico readiness</h2>
          <table>
            <thead><tr><th>Data</th><th>Sonno</th><th>Gambe</th><th>Motiv.</th><th>HRV</th></tr></thead>
            <tbody>
              {readiness.history.slice(0, 14).map((r) => (
                <tr key={r.id}><td className="small">{r.entry_date}</td><td>{r.sleep}</td><td>{r.doms}</td><td>{r.motivation}</td><td>{r.hrv ?? "–"}</td></tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
      {err && <div className="card alert danger">{err}</div>}
    </>
  );
}
