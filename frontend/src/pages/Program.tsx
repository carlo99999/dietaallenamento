import { useEffect, useState } from "react";
import { api } from "../api";
import type { Program as ProgramType, Day } from "../types";

export default function Program() {
  const [program, setProgram] = useState<ProgramType | null>(null);
  const [split, setSplit] = useState<"4day" | "3day">("4day");
  const [err, setErr] = useState<string | null>(null);

  useEffect(() => {
    api.get<ProgramType>("/program").then(setProgram).catch((e) => setErr(e.message));
  }, []);

  if (err) return <div className="card alert danger">Errore: {err}. Backend avviato?</div>;
  if (!program) return <div className="card muted">Caricamento…</div>;

  const days = program.splits[split];

  return (
    <>
      <div className="card">
        <div className="row">
          <h2 style={{ margin: 0 }}>Programma pesi</h2>
          <div className="spacer" />
          <button className={`btn ${split === "4day" ? "" : "secondary"}`} onClick={() => setSplit("4day")}>4 giorni</button>
          <button className={`btn ${split === "3day" ? "" : "secondary"}`} onClick={() => setSplit("3day")}>3 giorni</button>
        </div>
        <p className="small muted" style={{ marginTop: 8 }}>
          Pesi sempre dopo il BJJ · alzata prioritaria per prima · resto in superserie antagoniste.
        </p>
      </div>

      {days.map((d) => <DayCard key={d.id} day={d} />)}

      <div className="card">
        <h2>Periodizzazione 12 settimane</h2>
        <table>
          <thead><tr><th>Sett</th><th>Focus</th><th>Intensità</th><th>Vol</th><th>RIR</th><th>BJJ</th></tr></thead>
          <tbody>
            {program.periodization.map((w) => (
              <tr key={w.week}>
                <td>{w.week}</td>
                <td>{w.focus.includes("DELOAD") ? <span className="badge warn">{w.focus}</span> : w.focus}</td>
                <td>{w.intensity}</td><td>{w.volume}</td><td>{w.rir}</td><td className="muted small">{w.bjj}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card">
        <h2>Settimana tipo (4 giorni)</h2>
        <table>
          <thead><tr><th>Giorno</th><th>BJJ</th><th>Pesi</th></tr></thead>
          <tbody>
            {program.weekly_schedule_4day.map((r) => (
              <tr key={r.day}><td>{r.day}</td><td className="small">{r.bjj}</td><td className="small">{r.weights}</td></tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card">
        <h2>Recupero</h2>
        <ul className="clean">
          {Object.entries(program.recovery).map(([k, v]) => (
            <li key={k}><strong>{k}:</strong> {v}</li>
          ))}
        </ul>
      </div>

      <div className="card">
        <h2>Consigli pratici</h2>
        <ul className="clean">{program.tips.map((t, i) => <li key={i}>{t}</li>)}</ul>
      </div>
    </>
  );
}

function DayCard({ day }: { day: Day }) {
  return (
    <div className="card">
      <div className="row">
        <h2 style={{ margin: 0 }}>{day.id} · {day.name}</h2>
        <div className="spacer" />
        <span className="badge">{day.duration}</span>
      </div>
      <p className="small muted" style={{ marginTop: 4 }}>{day.focus}</p>
      <table>
        <thead><tr><th>Esercizio</th><th>Serie×Rip</th><th>RIR</th><th>Rec.</th></tr></thead>
        <tbody>
          {day.exercises.map((e, i) => (
            <tr key={i}>
              <td>
                {e.priority && <span className="badge prio">A</span>}{" "}
                {e.superset && <span className="badge ss">SS {e.superset}</span>}{" "}
                {e.name}
                {e.note && <div className="small muted">{e.note}</div>}
              </td>
              <td>{e.sets}×{e.reps}</td>
              <td>{e.rir}</td>
              <td className="small">{e.rest}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
