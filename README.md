# ¡Hablamos! – Spanish A2

A personal, single-user web app for learning Spanish from A1 to A2 (Spain Spanish, explanations in Polish). It is built on the same engine as the C1 English app: a daily lesson, spaced repetition (SRS) with typed answers, flashcards, a mandatory correction loop, a mistake notebook, tests and a backup file. It works on a phone (installable as an app, offline) and on a computer.

There is no account, server or database. All learning content ships with the app, and progress is stored **in the browser** on the device you use.

> All materials are original and written for this app.

## Content

| Module | Amount (as built) |
|---|---|
| Vocabulary (`content/vocab/v*.txt`) | 471 entries in 18 topics. Each has a translation, an example with its translation, a note, and a "listen" button (the device's own speech synthesis, `es-ES`) |
| Grammar (`content/grammar/l*.py`) | 16 lessons: ser/estar, present (regular, irregular, reflexive), gustar, hay/está, ir a / tener que, estar + gerund, pretérito perfecto, indefinido (regular and irregular), imperfecto, object pronouns, por/para, comparisons, imperative. 288 exercises |
| Exercises (`content/practice`) | 132 short drills: conjugation, articles, prepositions, word choice, numbers and times, everyday phrases |
| Reading (`content/reading`) | 6 A2 texts with a glossary and 36 questions |
| Writing (`content/writing`) | 4 text types (email, description, story, short message) with phrases, a sample text and tasks |
| Speaking (`content/speaking`) | 10 tasks (questions, monologues, role plays, photo) with model answers |

Rebuild after editing the sources:

```bash
./scripts/build-content.sh        # content/seed/*.json + src/data/content.json
npm run validate:content
```

## Spanish-specific behaviour

- Nouns are learnt **with their article** (`la casa`). A missing article counts as an error ("Brakuje: la").
- Answers **without accents or ñ** are accepted, but the app shows the correct spelling ("Zaliczone – zwróć uwagę na akcent").
- Buttons with **á é í ó ú ñ ü ¿ ¡** appear under every typed answer (handy on a Polish keyboard).

## Running locally

```bash
npm install
npm run dev
npm test
npm run build && npm run preview
npx playwright test
```

## Data and backup

- Progress lives only in the browser where you learn, under the `es2:` keys. It is separate from the C1 app even though both are hosted on the same address (`1alcapone1.github.io`).
- **Ustawienia → Kopia zapasowa** downloads everything to a `.json` file and restores it, also on another device. On an iPhone, restore inside the installed app, because it has separate storage from Safari.

## Deployment

On every push to `main`, `.github/workflows/deploy.yml` runs: typecheck → unit tests → content validation → build → e2e → deploy to GitHub Pages → check that the public page responds.
One-time setup: **Settings → Pages → Source: GitHub Actions**.
