import { useState } from "react";
import { listExercises, shuffle } from "../lib/api";
import { useAsync } from "../lib/useAsync";
import { PracticeSession } from "../components/PracticeSession";
import { Button, Card, ErrorBox, Loading, PageHeader, inputCls } from "../components/ui";
import type { Exercise } from "../lib/types";

/** Short drills grouped by topic: conjugation, articles, prepositions, word choice, numbers and times, phrases. */
const DESC: Record<string, string> = {
  "Odmiana – czas teraźniejszy": "Regularne, nieregularne i zwrotne – wpisz poprawną formę.",
  "Odmiana – pretérito indefinido": "Co się wydarzyło: hablé, comí, fui, tuve, hice…",
  "Rodzajniki i rodzaj rzeczowników": "el / la / un / una, al / del i wyjątki (el agua, la mano, el día).",
  "Przyimki": "a, en, de, con – miejsce, kierunek, godzina, środek transportu.",
  "Wybór słowa": "muy / mucho, saber / conocer, pedir / preguntar, słowa pytające.",
  "Liczby, godziny i daty": "Liczebniki, która godzina, miesiące.",
  "Tłumaczenia – zwroty": "Gotowe zwroty do codziennych sytuacji – wpisz po hiszpańsku.",
};
export default function UseOfEnglish() {
  const { data, error, loading, reload } = useAsync(() => listExercises({ module: "use_of_english" }));
  const [run, setRun] = useState<{ title: string; items: Exercise[]; pool: Exercise[] } | null>(null);
  const [n, setN] = useState(10);
  if (loading) return <Loading />;
  if (error || !data) return <ErrorBox error={error ?? ""} onRetry={reload} />;
  if (run) return <PracticeSession title={run.title} items={run.items} pool={run.pool} source="use_of_english" onClose={() => setRun(null)} />;
  const topics = [...new Set(data.map((e) => e.topic ?? "Inne"))];
  return <div>
    <PageHeader eyebrow="Ejercicios" title="Ćwiczenia" lead={`${data.length} krótkich zadań: odmiana czasowników, rodzajniki, przyimki, liczby i zwroty. Każde ma wyjaśnienie; po błędzie poprawiasz odpowiedź, a błąd trafia do notatnika.`}
      actions={<label className="flex items-center gap-2 text-sm">Zadań w serii<select className={inputCls + " w-auto"} value={n} onChange={(e) => setN(Number(e.target.value))}>{[5, 10, 20].map((x) => <option key={x}>{x}</option>)}</select></label>} />
    <div className="grid gap-4 sm:grid-cols-2">{topics.map((t) => { const items = data.filter((e) => (e.topic ?? "Inne") === t); return <Card key={t}><h2 className="font-display text-lg font-bold">{t}</h2><p className="mt-1 text-ink-soft">{DESC[t] ?? ""}</p><p className="mt-2 text-sm">{items.length} zadań</p>
      <Button className="mt-3" size="sm" disabled={!items.length} onClick={() => { const s = shuffle(items); setRun({ title: t, items: s.slice(0, n), pool: s.slice(n) }); }}>Ćwicz</Button></Card>; })}
      <Card><h2 className="font-display text-lg font-bold">Mieszana seria</h2><p className="mt-1 text-ink-soft">Zadania ze wszystkich grup naraz.</p><Button className="mt-3" size="sm" disabled={!data.length} onClick={() => { const s = shuffle(data); setRun({ title: "Ćwiczenia – mix", items: s.slice(0, n), pool: s.slice(n) }); }}>Ćwicz</Button></Card>
    </div>
  </div>;
}
