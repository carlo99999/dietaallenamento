// Tipi condivisi col backend (mirror degli schemi FastAPI).

export interface Exercise {
  name: string;
  sets: number;
  reps: string;
  rir: string;
  rest: string;
  note: string;
  priority: boolean;
  superset: string | null;
}

export interface Day {
  id: string;
  name: string;
  duration: string;
  focus: string;
  exercises: Exercise[];
}

export interface PeriodizationWeek {
  week: number;
  focus: string;
  intensity: string;
  volume: string;
  rir: string;
  bjj: string;
}

export interface MacroRow {
  macro: string;
  g_per_kg: string;
  grams: string;
  kcal: number;
  pct: number;
}

export interface Supplement {
  name: string;
  use: string;
  dose: string;
  note: string;
}

export interface Program {
  athlete: Record<string, unknown>;
  splits: { "4day": Day[]; "3day": Day[] };
  periodization: PeriodizationWeek[];
  nutrition: {
    calories_target: number;
    calories_range: string;
    macros: MacroRow[];
    meal_example: { meal: string; food: string; note: string }[];
    glycemic_strategy: Record<string, string>;
    recommended: string[];
    limit: string[];
  };
  supplements: Supplement[];
  recovery: Record<string, string>;
  weekly_schedule_4day: { day: string; bjj: string; weights: string; note: string }[];
  tips: string[];
  split_types: string[];
}

export interface Workout {
  id: number;
  log_date: string;
  split: string;
  day_id: string;
  after_bjj: boolean;
  bjj_intensity: string | null;
  notes: string | null;
}

export interface SetEntry {
  id: number;
  workout_id: number;
  exercise: string;
  set_number: number;
  weight_kg: number;
  reps: number;
  rir: number | null;
}

export interface BodyweightData {
  history: { date: string; weight_kg: number }[];
  weekly_avg: number | null;
  weekly_trend_kg: number | null;
  target_kg: number;
  to_target_kg: number | null;
  advice: string;
}
