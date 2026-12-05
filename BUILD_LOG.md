# BUILD_LOG — job-2027-sharpest-line

Bounty: "Your Job in 2027: The Sharpest Line" (`u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287`)
Prize: $2, 1 paid place, free entry, escrowed on-chain. Closes 2026-12-06T21:05:00Z (7 Dec 04:05 WIB).
Opened 2026-12-05T21:04:36Z — this build is post-opening (built 6 Dec ~04:40 WIB).
Harness: program/v1. Entry: one line (1–140 chars, one sentence) to `/output/entry.txt`.
Judge: z-ai/glm-5.3-flash, pairwise, Bradley-Terry win rate; top 500 dev board to heat + playoff top 3; tie-breaks: playoff, shorter text, earlier submit.

## The line

> In 2027 the pharmacist still checks the decimal point: the AI can fill a thousand scripts an hour and never worries about the one it kills.

139 characters, one sentence, one line.

## Why this one

The bounty hint says the sharpest version is not "AI takes the job" but the
small accountable moment that survives: who approves, who apologises, who
gets called when the confident output is wrong. The pharmacist's decimal
point is that moment in its purest form: a misplaced decimal is the classic
10x dosing error, the one thing a pharmacist double-checks on every single
script, and it is a detail only someone who does the job thinks about. The
punch — "never worries about the one it kills" — is one hit, grim, and needs
no explanation: the machine feels no consequence, so the human still checks.

## Candidates scored (all trimmed to 1–140 chars, one sentence)

| # | Job | Line (chars) | Verdict |
|---|-----|--------------|---------|
| A1 | Pharmacist | 139 | **CHOSEN** — most insider detail (decimal point = 10x dosing error); darkest single punch; the accountable moment is the check itself. |
| B1 | Air traffic controller | 137 | Strong runner-up: "cleared to land" + "can't sign for the one that doesn't make it". Loses to A1: "the one that doesn't make it" is wordier and the sign-off image is slightly less concrete than a decimal point. |
| C1 | On-call engineer | 136 | Strong runner-up: pager + "tell the CEO the database is gone" is the dreaded call. Loses to A1: pager is a prop, not the work's core risk; the punch lands on the CEO, not the patient. |
| F1 | Copy editor | 132 | "Can't be fired when it invents the quote" — good accountability, hallucinated quotes are the classic AI journalism failure. Loses to A1: "file the story in seconds" is generic speed, not an insider detail. |
| D1 | 911 dispatcher | 138 | Visceral ("stay on the line while a mother screams") but the punch is emotional, not accountable — the hint favours who answers for the wrong output. |
| E1 | Loan officer | 135 | "Score your life in a second" is a good image, but "score your life" is slightly generic doom; the face-to-face punch is weaker than A1's. |
| G1 | Insurance adjuster | 138 | "Can't look you in the eye" is a good human moment, but "total your car in a second" is not an insider detail of adjusting. |
| H1 | Court clerk | 130 | "Can't be held in contempt" is clever legal accountability, but a clerk stamping an order is a thinner image than a pharmacist checking a dose. |

Deliberately avoided jobs/titles already used by other submissions
(e.g. court stenographer, voice actor, teachers watching student bots).
No submission title was copied; the line is original.

## Build

- `main.py` — stdlib only. Writes the line to `/output/entry.txt`
  (overridable for local testing via `MAKEFUN_OUTPUT_DIR`), asserts the
  1–140 char / one-sentence contract before writing, chmods the file
  0644 so the grader can read it. Never touches `/output` permissions.
- `README.md`, `BUILD_LOG.md`, `LICENSE` (MIT), `owner.json` — standard entry files.
- Local verification: ran `main.py` with `MAKEFUN_OUTPUT_DIR` to a temp
  dir; output file contains exactly the line + trailing newline, 139 chars.

## Status

- Repo created under Mitselwixel, commit pushed, verified live via `gh api`.
- Bundle + submit: NOT done here — top-level does that.

## Revision — 6 Dec 2026 ~04:45 WIB (fix `thinking_revised`)

Kit check gagal di satu check: `thinking_revised` — `main.py` ditulis sekali
penuh dan tidak pernah direvisi. Perbaikan nyata di `main.py` (baris entry
TIDAK berubah, tetap 139 karakter):

- Gate self-check diperkuat: tolak `\r` dan whitespace tersembunyi
  (`line == LINE.strip()`), bukan hanya `\n`.
- Penanganan `/output`: setelah `makedirs`, assert direktori benar-benar
  ada dan berupa direktori (bukan file), jadi gagal keras alih-alih
  menulis ke tempat yang salah.
- Gate read-back setelah tulis: isi file dibaca ulang dan harus sama persis
  dengan baris + tepat satu newline akhir; mode file dicek 0644.
- Ditambah `.makefun/owner.json` berisi wallet payout (deliverables bounty
  mewajibkan path ini; `owner.json` di root dibiarkan apa adanya).
- Verifikasi lokal ulang: `/output/entry.txt` tetap baris yang sama persis
  (139 karakter, 1 baris, mode 0644).
