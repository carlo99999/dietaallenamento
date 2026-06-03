import { useEffect, useState } from "react";
import { api } from "../api";
import type { Program, Workout, SetEntry, Day } from "../types";

interface WorkoutDetail { workout: Workout; sets: SetEntry[]; }

export default function Workouts() {
  const [program, setProgram] = useState<Program | null>(null);
  const [workouts, setWorkouts] = useState<Workout[]>([]);
  const [split, setSplit] = useState<"4day" | "3day">("4day");
  const [dayId, setDayId] = useState("");
  const [active, setActive] = useState<WorkoutDetail | null>(null);
  const [err, setErr] = useState<string | null>(null);

  const reload = () => api.get<Workout[]>("/workouts").then(setWorkouts).catch((e) => setErr(e.message));

  useEffect(() => {
    api.get<Program>("/program").then((p) => { setProgram(p); setDayId(p.splits["4day"][0].id); }).catch((e) => setErr(e.message));
    reload();
  }, []);

  const days: Day[] = program ? program.splits[split] : [];
  const selectedDay = days.find((d) => d.id === dayId);

  async function startWorkout() {
    const w = await api.post<Workout>("/workouts", { split, day_id: dayId, after_bjj: true });
    const detail = await api.get<WorkoutDetail>(`/workouts/${w.id}`);
    setActive(detail);
    reload();
  }

  async function openWorkout(id: number) {
    setActive(await api.get<WorkoutDetail>(`/workouts/${id}`));
  }

  async function deleteWorkout(id: number) {
    await api.del(`/workouts/${id}`);
    if (active?.workout.id === id) setActive(null);
    reload();
  }

  if (err) return <div className="card alert danger">Errore: {err}</div>;
  if (!program) return <div className="card muted">Caricamento…</div>;

  if (active) {
    return (
      <ActiveWorkout
        detail={active}
        day={program.splits[active.workout.split as "4day" | "3day"].find((d) => d.id === active.workout.day_id)}
        onChange={async () => setActive(await api.get<WorkoutDetail>(`/workouts/${active.workout.id}`))}
        onClose={() => { setActive(null); reload(); }}
      />
    );
  }

  return (
    <>
      <div className="card">
        <h2>Nuova seduta</h2>
        <div className="grid2">
          <div className="field">
            <label>Split</label>
            <select value={split} onChange={(e) => { const s = e.target.value as "4day" | "3day"; setSplit(s); setDayId(program.splits[s][0].id); }}>
              <option value="4day">4 giorni</option>
              <option value="3day">3 giorni</option>
            </select>
          </div>
          <div className="field">
            <label>Giorno</label>
            <select value={dayId} onChange={(e) => setDayId(e.target.value)}>
              {days.map((d) => <option key={d.id} value={d.id}>{d.id} · {d.name}</option>)}
            </select>
          </div>
        </div>
        {selectedDay && <p className="small muted">{selectedDay.duration} — {selectedDay.focus}</p>}
        <button className="btn" onClick={startWorkout}>Inizia e registra carichi</button>
      </div>

      <div className="card">
        <h2>Storico sedute</h2>
        {workouts.length === 0 && <p className="muted small">Nessuna seduta registrata.</p>}
        <table>
          <tbody>
            {workouts.map((w) => (
              <tr key={w.id}>
                <td><button className="link" onClick={() => openWorkout(w.id)} style={{ fontSize: 14 }}>{w.log_date}</button></td>
                <td>{w.split} · {w.day_id}</td>
                <td className="spacer" />
                <td><button className="link" onClick={() => deleteWorkout(w.id)}>elimina</button></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <Progression />
    </>
  );
}

function ActiveWorkout({ detail, day, onChange, onClose }: {
  detail: WorkoutDetail; day: Day | undefined; onChange: () => void; onClose: () => void;
}) {
  const [exercise, setExercise] = useState(day?.exercises[0]?.name ?? "");
  const [weight, setWeight] = useState("");
  const [reps, setReps] = useState("");
  const [rir, setRir] = useState("2");

  const nextSet = detail.sets.filter((s) => s.exercise === exercise).length + 1;

  async function addSet() {
    if (!weight || !reps) return;
    await api.post("/workouts/sets", {
      workout_id: detail.workout.id, exercise, set_number: nextSet,
      weight_kg: parseFloat(weight), reps: parseInt(reps, 10), rir: rir ? parseFloat(rir) : null,
    });
    setWeight(""); setReps("");
    onChange();
  }

  return (
    <>
      <div className="card">
        <div className="row">
          <h2 style={{ margin: 0 }}>{detail.workout.day_id} · {day?.name}</h2>
          <div className="spacer" />
          <button className="btn secondary" onClick={onClose}>Chiudi</button>
        </div>
        <p className="small muted">{detail.workout.log_date} · dopo BJJ</p>
      </div>

      <div className="card">
        <h2>Aggiungi serie</h2>
        <div className="field">
          <label>Esercizio</label>
          <select value={exercise} onChange={(e) => setExercise(e.target.value)}>
            {day?.exercises.map((e) => <option key={e.name} value={e.name}>{e.priority ? "★ " : ""}{e.name}</option>)}
          </select>
        </div>
        <div className="grid2">
          <div className="field"><label>Carico (kg)</label><input type="number" inputMode="decimal" value={weight} onChange={(e) => setWeight(e.target.value)} /></div>
          <div className="field"><label>Reps</label><input type="number" inputMode="numeric" value={reps} onChange={(e) => setReps(e.target.value)} /></div>
        </div>
        <div className="field"><label>RIR</label><input type="number" inputMode="decimal" value={rir} onChange={(e) => setRir(e.target.value)} /></div>
        <button className="btn" onClick={addSet} disabled={!weight || !reps}>+ Serie {nextSet}</button>
      </div>

      <div className="card">
        <h2>Serie registrate</h2>
        {detail.sets.length === 0 && <p className="muted small">Nessuna serie.</p>}
        <table>
          <thead><tr><th>Esercizio</th><th>Set</th><th>kg</th><th>reps</th><th>RIR</th></tr></thead>
          <tbody>
            {detail.sets.map((s) => (
              <tr key={s.id}><td>{s.exercise}</td><td>{s.set_number}</td><td>{s.weight_kg}</td><td>{s.reps}</td><td>{s.rir ?? "–"}</td></tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}

function Progression() {
  const [name, setName] = useState("");
  const [data, setData] = useState<{ history: { date: string; weight_kg: number; reps: number }[]; suggestion: string | null } | null>(null);

  async function lookup() {
    if (!name.trim()) return;
    setData(await api.get(`/workouts/progression/${encodeURIComponent(name.trim())}`));
  }

  return (
    <div className="card">
      <h2>Progressione esercizio</h2>
      <div className="row">
        <input placeholder="es. Panca inclinata bilanciere" value={name} onChange={(e) => setName(e.target.value)} />
        <button className="btn" onClick={lookup}>Cerca</button>
      </div>
      {data && (
        <>
          {data.suggestion && <div className="alert good" style={{ marginTop: 10 }}>💡 {data.suggestion}</div>}
          <table>
            <thead><tr><th>Data</th><th>kg</th><th>reps</th></tr></thead>
            <tbody>{data.history.map((h, i) => <tr key={i}><td>{h.date}</td><td>{h.weight_kg}</td><td>{h.reps}</td></tr>)}</tbody>
          </table>
        </>
      )}
    </div>
  );
}
