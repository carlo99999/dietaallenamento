import { useEffect, useState } from "react";
import { api } from "../api";
import type { Program, BodyweightData } from "../types";

const TODAY = ["Dom", "Lun", "Mar", "Mer", "Gio", "Ven", "Sab"][new Date().getDay()];

export default function Dashboard() {
  const [program, setProgram] = useState<Program | null>(null);
  const [bw, setBw] = useState<BodyweightData | null>(null);

  useEffect(() => {
    api.get<Program>("/program").then(setProgram).catch(() => {});
    api.get<BodyweightData>("/metrics/bodyweight").then(setBw).catch(() => {});
  }, []);

  const todayPlan = program?.weekly_schedule_4day.find((d) => d.day === TODAY);

  return (
    <>
      <div className="card">
        <h2>Oggi · {TODAY}</h2>
        {todayPlan ? (
          <>
            <p className="row"><span className="badge">🥋 {todayPlan.bjj}</span></p>
            <p className="row"><span className="badge prio">🏋️ {todayPlan.weights}</span></p>
            <p className="small muted">{todayPlan.note}</p>
          </>
        ) : <p className="muted">Carico piano…</p>}
      </div>

      <div className="card">
        <div className="row">
          <div className="stat">
            <div className="big" style={{ color: "var(--accent-2)" }}>{bw?.weekly_avg ?? "–"}</div>
            <div className="lbl">Peso medio (kg)</div>
          </div>
          <div className="stat">
            <div className="big" style={{ color: "var(--accent)" }}>{bw?.to_target_kg ?? "5"}</div>
            <div className="lbl">A target (kg)</div>
          </div>
          <div className="stat">
            <div className="big">{bw?.weekly_trend_kg !== null && bw?.weekly_trend_kg !== undefined ? `${bw.weekly_trend_kg > 0 ? "+" : ""}${bw.weekly_trend_kg}` : "–"}</div>
            <div className="lbl">Trend/sett (kg)</div>
          </div>
        </div>
        {bw?.advice && <div className="alert good">{bw.advice}</div>}
      </div>

      <div className="card">
        <h2>Promemoria</h2>
        <ul className="clean">
          <li>Pesi sempre <strong>dopo il BJJ</strong>: alzata prioritaria per prima, resto in superserie.</li>
          <li>Lascia <strong>1-3 RIR</strong>: la fatica risparmiata va sul tatami.</li>
          <li>Dopo sparring duro → <strong>dose minima</strong> (solo alzata A + 1 superserie).</li>
        </ul>
      </div>

      {program && (
        <div className="card">
          <h2>Filosofia</h2>
          <p className="small muted">
            Massa upper body utile a RIR conservativo e volume gambe contenuto: la fatica resta
            minima sul tatami. Carbo attorno agli allenamenti per ipertrofia, performance e
            stabilità glicemica. CGM + autoregolazione tengono insieme diabete, grappling e crescita.
          </p>
        </div>
      )}
    </>
  );
}
