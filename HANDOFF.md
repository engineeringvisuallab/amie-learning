# AMIE Visual Learning System - HANDOFF

Read this file first. Uploading only this zip must be enough to continue the work.

## 1. Purpose (what the owner wants)
A free, open-source learning system for students of AMIE (Institution of Engineers, Bangladesh).
Goal: students do not just memorize or practice; they truly UNDERSTAND what each subject is, what a topic is asking, why it works, and where it is used in real life.
- Teaches like the best teacher possible, and more: animation, motion graphics, and 3D that can be rotated, showing cause and effect ("this comes from that").
- Published free on GitHub (GitHub Pages or main branch) so everyone benefits.
- Also a study tool for the owner himself: he learns while building, and others benefit.
- Start with Mathematics-I. Other AMIE subjects will be added later using the SAME structure.

## 2. Source material
Past AMIE Math-I papers (Section A/B, 2021-2026), supplied as PDF/images. Topic families seen:
1. Continuity and differentiability, piecewise functions, graph sketching
2. Successive derivatives, Leibnitz theorem, derivatives of inverse trig
3. Rolle, Mean Value, Cauchy MVT, Taylor and Maclaurin, L'Hopital limits
4. Partial derivatives, chain rule, Euler homogeneous function theorem
5. Maxima/minima and real optimization (wire, tin can, profit), concavity, inflection
6. Tangent/normal, orthogonal curves, curvature, pedal equations, asymptotes, evolute, envelope
7. Vectors: dot/cross/triple products, coplanarity, reciprocal vectors, work, moment, torque, rigid-body velocity
8. 3D geometry: direction cosines, lines, planes, shortest distance, pair of planes, polar coordinates

## 3. How every lesson must be built (MOST IMPORTANT RULES)
Order = order of understanding, NOT order of the exam paper. Go simple to advanced, A to Z, BSc-level maths explained step by step, no skipped steps.
Each lesson has these parts:
1. **Plain question**: what is being asked, in everyday words.
2. **Real-life meaning**: where this is used (bridges, wires, refineries, forces, planes, roads).
3. **Visual / motion / 3D**: interactive scene with sliders; student changes a value and sees the result change.
4. **Step-by-step build-up**: each step visibly comes from the previous one (cause then effect).
5. **Exam answer (BUET-pattern, full-marks style)**: the question is ALSO fully answered the way a BUET-style examiner gives full marks, because the student must write it in the exam script. Format: Given, To find, Formula/theorem stated, numbered steps with each algebra line, boxed final answer, units, a one-line conclusion. Understanding does NOT replace this; both are required.
6. **Source tag (small, in a corner)**: e.g. "AMIE 2026 Q3(c)". Do not copy the question paper layout.
Rule: one lesson may cover several exam questions that use the same idea; list all tags.


## 3b. VOICE TEACHER (owner's big requirement - every lesson must have it)
Lessons teach by an English voice, like a real teacher, not only by clicking.
- Each lesson has a clear **Play button**. Nothing starts automatically when the page opens; the voice and animation start only after the student presses Play.
- After Play: an **English voice narrates each step while the animation / motion graphics / 3D runs by itself**, in the order of understanding: "this comes from that, which gives this". The voice and the visuals must be synchronised (each narration line triggers its animation).
- Controls: Pause/Resume, Replay, Next/Back step (manual clicking still works), speed, and a captions line showing the spoken words.
- All voice is **English**. Narration script is written per lesson (a `narration` list next to the steps), written like a patient teacher speaking to one student.
- Technical idea: free browser text-to-speech (Web Speech API, speechSynthesis) so it works on GitHub Pages with no server or cost; choose the best English voice available; each step advances when its speech ends. Browsers block sound until the user taps, which matches the Play-button design. Mention in the lesson if the device has no voice. Later option: pre-recorded audio files if better quality is wanted.
- Owner's own motivation: he wants to learn from this teacher himself; the voice teacher is the heart of the product, others benefit too.


## 3c. SPLIT-SCREEN LAYOUT (owner's requirement)
Every lesson screen has two sides working together:
- **Left (or top on phone): the REAL-LIFE EXAMPLE**: the animation / motion graphics / 3D that shows the situation (wire, force, plane, road...).
- **Right (or below on phone): the MATH SOLUTION in BUET pattern** (Given, To find, formula/theorem, numbered steps, boxed answer, conclusion), written out as **animated text, line by line, like a teacher writing on the board**, in sync with the English voice. When the voice says a step, that line appears (and the matching part of the picture highlights). Finished lines stay on screen so the whole solution is visible at the end and can be copied into the exam script.
- The key formula/term currently being spoken is highlighted. Controls (Play, Pause, Replay, speed, Next/Back) apply to both sides together.
- Content for each lesson therefore has: scene (left), solution lines (right), narration (voice), and a mapping saying which line + which visual change happens at each spoken step.

## 3d. ANSWER SCRIPT STYLE (owner's rule)
The solution panel must look exactly like a real exam answer script, written the way it must be written in the exam: heading "Ans. to the Q. No. X(y)", Given, To find, "Solution:", "Let ...", "&there4; ...", equations centred on their own line with equation numbers (1), (2), (3) at the right and later referred to ("from (2) and (4)"), stacked fractions, "Differentiating (5) w.r.t. x", "For maximum or minimum", boxed "Ans." at the end. Ruled-paper look with a red margin line. Never use bullet-point style.

## 3e. FULL KHATA RULE (owner's requirement, ALL SUBJECTS, all future lessons)
Every lesson runs three things together: (1) the side picture explains the idea, (2) the teacher writes AND DRAWS in the khata (answer script), (3) the English voice speaks in step with both.
- The khata must be complete enough to copy straight into the exam: every required figure (given figure, free body diagram, AFD/SFD/BMD, rotated stress elements, cross-section with neutral axis, stress elements, defect sketches, graphs) is drawn INSIDE the answer script, stroke by stroke, with labels, values and units. A figure shown only on the side picture does not count.
- How: <svg class="khata"> with pathLength="1" on every shape; the style is in assets/lesson-ui.css. Example: Q1FIG in tools/build_som_lessons.py.
- Before calling a lesson done, check: every part of the question answered; all asked figures and sketches present; assumptions written; formula, substitution, unit and boxed answer present; numbers re-checked.
- Never promise "full marks". Marking depends on the examiner; the aim is a script with nothing missing.
- STATUS: figures in khata done for SOM Q1 to Q10. Pending: Math-I and Fluid lessons.

## 4. Technical approach
- Website, works on phone and laptop. Three.js for 3D, canvas/SVG for 2D, plain JS. No heavy framework needed.
- One folder per lesson: lessons/<subject>/<topic>/lesson.html plus exam_answer.md.
- Shared look and shared template so new subjects are just more lessons.
- Host free on GitHub Pages.
- Site language: ENGLISH ONLY (owner decision 2026-12-20, see section 15). No Bangla anywhere on the website.

## 4b. How lessons are built (build system)
- `tools/lesson_template.html` = the shared page (CSS, voice engine, split screen, 3D + 2D drawing helpers).
- `tools/build_2026_lessons.py` = data for the 2026-paper lessons (solution lines SOL, narration N, step titles T, and a draw() function each). Run `python3 tools/build_2026_lessons.py` from the repo root; it rewrites lessons/math1/<folder>/lesson.html and adds cards to index.html.
- To add a lesson: add one `lesson(...)` block to the script (or a new script for another paper/subject) and rebuild. Older lessons (wire, moment, torque, skew lines, plane, partial derivatives, Euler, Taylor) are standalone files.
- Helpers available in draw(): 2D win/frame/clipOn/plot/pt/ln2/tx; 3D pr/arrow/dot/seg with ad/sc/cr/dt/nrm.

## 4c. Site structure (home, subject page, lessons)
- `index.html` = AMIE home: animated motion-graphics background (`assets/motion.js`), big "AMIE" title, subject cards generated from `assets/catalog.js`.
- `subjects/math1/index.html` = subject page: tab "By exam paper" (chips for each paper, a 7 x 3 question grid; built questions link to lessons, others say Coming soon) and tab "By topic" (grouped lessons + search).
- `assets/catalog.js` is GENERATED by `tools/build_catalog.py` (subjects, papers, topics, lessons with their paper/question tags). After adding any lesson, add one line there and run `python3 tools/build_catalog.py`.
- To add a NEW SUBJECT: add it to SUBJECTS in build_catalog.py (status 'live'), add its lessons data, copy `subjects/math1/index.html` to `subjects/<id>/index.html` and change `M=A.math1` / folder paths to the new subject, put lessons in `lessons/<id>/`. Home card appears automatically.
- Shared look: `assets/site.css` (dark blueprint theme, copper + teal accents). Lessons keep their own light/dark theme and link back to the subject page.

## 4c2. Subject catalog on the home page (department-wise)
- The home page asks for a DEPARTMENT first (Civil, Mechanical, EEE, Chemical, CSE), then shows Section A and Section B subjects for it. A subject shared by several departments (for example Mathematics-I, Computer Fundamentals, Industrial Administration and Management) is ONE entry reused everywhere, so one set of lessons serves all departments; cards say "also in ...".
- Section B shows Compulsory / Optional where known (Civil: 9 compulsory + 8 optional, choose 2). Other departments say the status is not confirmed.
- SOURCE AND STATUS: PRELIMINARY. Compiled from IEB exam notices and a third-party copy of the New Syllabus supplied by the owner (an AI-written summary, no subject codes). Not yet checked against the official IEB syllabus. Known gaps: no subject codes; Mechanical/EEE compulsory-optional status unknown; Chemical Section B only partly known (New: Kinetics and Reactor Design, Process Control and Instrumentation; the Old Chemical subjects are different and are NOT listed); CSE Section B unknown; Textile and ETE were removed because no approved AMIE Section B list was found; "Elementary Electrical Engineering" and "Basic Electrical Engineering" both appear in the source and may be a duplicate.
- Data lives in tools/build_catalog.py (subject dictionary S, DEPARTMENTS with secA and secB). Fix it from the official syllabus, set DRAFT = False, rerun `python3 tools/build_catalog.py`. Suggested later fields: subject code, syllabus version, chapters, animation/voice/solution status.
- To make a subject live: set status 'live', add href and its own page and lesson data (like subjects/math1).

## 4d. Lesson screen behaviour (owner's requirements)
- The lesson page is one fixed "stage" that fills the screen: controls + caption on top, the figure on the left and the answer board on the right (stacked on phones). The figure and the board never move apart.
- The answer board never grows the page: new lines appear at the bottom and older lines scroll up and out of sight (the student can still scroll the board back up).
- Teacher's pointer: while the voice speaks, a cursor with a glowing ring and a short label moves over the figure ("this is r", "slope zero here", "it rises here"). Targets are written per lesson in tools/add_ui.py (PTRS: for each step a list of [fraction_of_step, [x, y], "label"]; helpers P2(x,y) for graphs, P3(point) for 3D). A "Teacher's pointer" tick box turns it off.
- Implementation: assets/lesson-ui.css + assets/lesson-ui.js are added to every lesson by `python3 tools/add_ui.py` (it runs automatically at the end of tools/build_2026_lessons.py). New lessons must get a PTRS entry.
- Owner's later rules: the pointer is ONE arrow cursor only (no circles or pulsing rings, they tire the eyes); the voice speed defaults to Slow in every lesson.

## 4e. Second subject: Basic Fluid Mechanics (id bfm)
- Source: AMIE Basic Fluid Mechanics paper (Section A Old & New, October 2025 exam, dated 29/06/2026): 7 questions, answer any 5. Parts: Q1 abc, Q2 ab, Q3 ab, Q4 ab, Q5 ab, Q6 abc, Q7 ab (16 sub-parts, in catalog BFM_PARTS).
- Files: lessons/bfm/<topic>/lesson.html (built by tools/build_fluid_lessons.py, same template and rules as Math-I), subjects/bfm/index.html, catalog data in tools/build_catalog.py (BFM_*), pointer targets in tools/add_ui.py (PTRS).
- To add a fluid lesson: add one `lesson(...)` block to tools/build_fluid_lessons.py, add its PTRS entry in tools/add_ui.py, add a line to BFM_LESSONS in tools/build_catalog.py, then run: python3 tools/build_fluid_lessons.py && python3 tools/build_catalog.py
- Figures are drawn with plain canvas in draw(); put shared geometry (scales, positions) in the DATA block as top-level constants so PTRS can reuse it.
- Missing data in a question (for example mercury s = 13.6, gamma_w = 9.81 kN/m3): state the assumption in the 'Assumed' line of the answer script.

## 5. Owner and working rules
- Owner has NO coding experience: do the coding, explain in simple words, give ready-to-use files.
- Owner writes in romanized Bangla; ALWAYS reply in English.
- Always deliver as ONE zip with all resource files inside, plus this HANDOFF.md and PROGRESS.md (step order) so any new chat can continue from the zip alone.
- Update PROGRESS.md after every step.

## 6. Reusing for other subjects
Copy this structure: new folder lessons/<subject>/..., keep sections 1, 3, 5 unchanged (purpose, lesson anatomy, exam-answer rule), replace section 2 with that subject's past papers, and keep the same visual style.

## 7. Contents of this zip (GitHub-ready: root = repository root)
- index.html (home page listing lessons; add each new lesson here), README.md, LICENSE (MIT), PUBLISH_ON_GITHUB.md (owner's step-by-step upload guide)
- HANDOFF.md (this file), PROGRESS.md (step order and status), LESSON_TEMPLATE.md
- lessons/math1/optimization-wire/lesson.html (finished example lesson, 2D animation)
- reference/exam_answer_example_wire.md (example of the full-marks answer format)

- Owner's later rule: when delivering an update, give a zip with ONLY the changed or new files (same folder paths).
- Owner's rule (v3.2): 0.7 was too slow. Keep the default voice speed at 0.85 (the menu's "Slow").

## 8. Design v2 (2026-12-13)
- Shared header/footer: `assets/shell.js` (home + subject pages; set `data-base`). Lessons get Home link + footer from `assets/lesson-ui.js`.
- Home (`index.html`): department chips, live subjects as books whose cover opens on hover (colour in `hue` map), coming-soon lists.
- Subject pages are an open book: one renderer `assets/subject.js`, chosen by `<body data-subject="id">`. New subject = copy a subject page, change id/title, add link in shell.js.
- Cover-opening and page-turn animation: `.leaf` in site.css (off for reduced motion).
- Background (`assets/motion.js`): bridge, pipe flow, gears, circuit, beam, flask, code, maths.
- Old unused CSS (.hero, .cell, .how) remains in site.css and can be removed later.
- v2.1: owner rated v2 home worse than the original. Restored the animated AMIE hero and wave background (plus engineering drawings), added a page-turning book (`.hbook` in index.html). Checked by Chromium screenshot.

- v3 (current): owner wants the ORIGINAL home layout (hero, cards, how-it-works). index.html is the original plus the `.hbook` book on the hero's right side; it does not use shell.js. Subject pages keep the open book, header and footer. The `.hero2`, `.shelf`, `.bk` notes above no longer apply.

- v4 (current, 2026-12-14): owner likes the subject book pages and sent a reference picture for home. `index.html` rebuilt: header/footer from shell.js, AMIE hero, SVG open book with turning page, department tabs, live subjects as book covers (`look` map = colour, diagram, formula), coming-soon lists, how-it-works. v3 home notes no longer apply.
- v5: every subject on home (live and coming soon) is a book `.tome` whose `.lid` opens on hover/focus. Class renamed from `.cover`, which clashed with `.leaf.cover` on subject pages. The v4 coming-soon lists are gone.

## 9. Math-I coverage rule (owner, 2026-12-14)
Solve only the exam papers already listed in the app (2026, Oct 2024, Apr 2024, Oct 2023, Apr 2023, Oct 2022, Nov 2021). Source: Math-1_Questions.pdf (scanned): pp.1-2 Oct 2024, 3-4 Apr 2024, 5-6 Oct 2023, 7-8 Apr 2023, 9-10 Oct 2022, 11-12 Nov 2021; later pages are out of scope.
- Done: 2026 (all); Oct 2024 (ALL questions: Q1-Q7). Q5(b) is the same question as 2026 Q5(b), so `orthonormal-vectors` carries both tags.
- Apr 2024 (PDF pp.3-4): Done: Q1(a)(b)(c), Q2(a)(b)(c), Q4(a). Q2(b) = existing `taylor-series`; Q4(a) = same question as Oct 2024 Q4(a), so `o24-orthogonal-conics` carries both tags. Built with `tools/build_apr2024_lessons.py` (same method as the Oct 2024 builder, folders a24-*, pointers in `tools/a24_pointers.py`; run `python3 tools/build_apr2024_lessons.py && python3 tools/build_catalog.py`).
- Next: Apr 2024 Q3(a)(b)(c), Q4(b)(c), Q5(a)(b)(c), Q6, Q7 (read PDF p.4 bottom for Q6(c) and Q7), then Oct 2023, Apr 2023, Oct 2022, Nov 2021. Before building each question, compare with existing lessons: same question = just add the year tag (catalog line in `tools/build_catalog.py` + the `tag=` of that lesson's builder block); a different function/numbers = new lesson. Known: Apr 2024 Q4(b) is the cardioid r = a(1 + cos theta) pedal equation (different from Oct 2024 Q4(b)); Apr 2024 Q3(b) is u = sin^-1(x/y) + tan^-1(y/x).
- How to add an Oct 2024 lesson: add a `q(...)` (one plotted function) or `q2(...)` (own canvas drawing code, own answer-script lines with eq/fr/pd/box helpers) block in `tools/build_oct2024_lessons.py`; add its pointer targets to `tools/o24_pointers.py` (PTR_O24, same format as PTRS in add_ui.py; pointer notes without a spot on the figure use [300,108]); add a line in LESSONS of `tools/build_catalog.py`. Then run `python3 tools/build_oct2024_lessons.py && python3 tools/build_catalog.py`. The builder passes PTR_O24 to add_ui.patch(); `tools/add_ui.py` is never run directly and was not changed (it would stop with 'no pointer targets' for o24-* lessons). Step titles (T) are plain text, not HTML.
- All 19 o24-* lessons now have teacher's pointers. Checked in headless Chromium (no page errors, pointer targets inside the canvas, steps stepped through, Play run to the end with a stub voice, phone width). The real spoken voice was NOT RUN.
- Readings to confirm with the owner: Apr 2024 Q2(c) exponent read as 2/x (answer e^2; if it is 1/x the answer is e); Oct 2024 Q3(b) u = tan^-1[(x^3+y^3)/(x+y)] (exponents 3 read from the scan); Q3(c) f = x^3-3x^2+x-2; Q4(c) x^3+x^2y-xy^2-y^3-3x-y-1=0 (asymptotes y=x, x+y=1, x+y=-1). Oct 2024 Q7(c): the scan has a scribble on the middle denominator of the first line; read as (y+6)/4. If it is a different number, the plane changes (N = d1 x d2).

## 10. Chemistry (subject id chem, v4.2, 2026-12-17)
- Source: AMIE Section A (New) Chemistry papers: Oct 2024 (dated 10/03/2025), Apr 2024 (21/05/2024), Apr 2022 (14/05/2022). Each paper: 7 questions, answer any 5. Q1-Q6 have (a)(b)(c) (Apr 2022: (a)-(d)); Q7 = short notes (any four), shown as Q7(a)-(e) on the subject page (the 2024 papers print them as (i)-(v)).
- Coverage: all 75 printed question parts are answered. 12 voice lessons (lessons/chem/*) cover 47 parts; the other 28 parts show the printed question with a 'Show solution' list on the subject page (same mechanism as Math-I, data in assets/questions_chem.js). tools/build_chem_questions.py checks that no part is missing.
- Data (single source): tools/chem_data.py (papers, topics, lesson tags, printed questions), tools/chem_solutions.py (quick solutions). Lesson code: tools/build_chem_lessons.py (one `lesson(...)` block per lesson, plus shared helpers Tx, Ln, Dt, Bx; same template and add_ui.patch as the other subjects). Teacher's pointers: tools/chem_pointers.py (PTR_CHEM). tools/add_ui.py and tools/build_catalog.py are NOT changed.
- To add or change a chemistry lesson: edit its block, its PTR_CHEM entry and its line in LESSONS (tools/chem_data.py), then run in this order:
  python3 tools/build_chem_lessons.py && python3 tools/add_chem_catalog.py && python3 tools/build_chem_questions.py
- tools/add_chem_catalog.py patches ONLY the chem entry inside assets/catalog.js (all other subjects stay as they are). If tools/build_catalog.py is run (it rewrites the whole catalog), run add_chem_catalog.py again afterwards. Note: the owner's catalog.js has hand edits that build_catalog.py does not reproduce (for example the oct2023 tag on o24-leibnitz-xcoslog); do not re-run build_catalog.py without checking.
- The printed question is shown above the solution in every chemistry lesson (same card as Math-I, built into build_chem_lessons.py, not by add_questions.py).
- Shared files touched (small, design unchanged): assets/subject.js (a paper may carry its own `parts`; other subjects unchanged), assets/shell.js (Chemistry link), index.html (Chemistry book cover in the `look` map), assets/site.css (one appended rule so that the question/solution cards on the book page are readable: they were dark text on a dark card, also for Math-I), subjects/chem/index.html (copy of the bfm page that also loads questions_chem.js).
- Lesson style: plain question, real life, moving figure, step-by-step voice, answer script with numbered equations, boxed answer, check step. Extra teaching aids: analogies, common-mistake warnings, a one-line exam tip, a check of the answer by a second method. Lesson list: pcl5-kp-derivation, n2o4-kp-numerical, first-order-kinetics, second-order-kinetics, raoult-vapour-pressure, boiling-point-elevation, cell-potential-nernst, buffer-henderson, phase-rule-diagram, vsepr-hydrogen-bond (3D, drag to turn), bohr-radius, heat-of-reaction-kirchhoff.
- Facts to remember: Oct 2024 Q1(c) prints an unbalanced equation; it is solved as 2H2O <-> 2H2 + O2 (Kp = 8.4e-7 atm) and the question card says so. Zn half-cell: E0 = 0.763 V is an oxidation potential: E = +0.822 V (oxidation), -0.822 V (reduction); both are written. Apr 2022 Q4(d) is printed with '2n++', read as Zn2+. Methane: delta n = 1 - 2 = -1, so delta U = -17.30 kcal.

## 4d. Breadcrumb dropdowns, on-demand PDF, credit, footer tip (v2.9, 2026-12-19)
- **Breadcrumb dropdowns** (assets/lesson-ui.js, last IIFE; style `.crumb` in lesson-ui.css): every lesson top line is `Subject > [year or All topics] > [question] [PDF]`. It loads catalog.js, questions.js, questions_chem.js by itself (no change in lesson.html files). Choosing a question opens `../<folder>/lesson.html?paper=<id>&q=<key>`. Questions without a lesson are disabled ("lesson coming soon").
- **PDF is made in the browser, NO PDF files are stored in the repo** (keeps the site light). Button = link to `pdf.html?sub=<subject>&paper=<paper>` (lesson breadcrumb and the paper tab of subject pages, assets/subject.js). pdf.html reads each lesson's SOL through a hidden iframe (needs the hosted site; it does not work from a local folder), question text from assets/questions*.js, figures from assets/exam_figures.js, builds cover + contents + one question per page, then opens the print dialog: choose "Save as PDF". Chrome/Edge recommended (page footer uses @page margin boxes). Watermark "AMIE Learning with Ayatullah": 45 degrees, 2 per page-height, positions differ page to page (`watermark()` in pdf.html; page breaks may shift it a little). Add `&noprint=1` to the URL to skip the auto print (testing).
- **Figures**: written in tools/exam_figures.py (`reg(subject, folder, (svg, caption))`, helpers tools/figlib.py: Fig, Fig3 oblique 3-D, fit3). After editing run `python3 tools/build_exam_figures_js.py` to regenerate assets/exam_figures.js (this file IS stored, about 140 KB). Preview: `python3 tools/preview_figs.py [folder ...]`. DONE: 29 Math-I lessons. SOM lessons draw figures inside the khata (no entry needed). PENDING: Fluid and Chemistry figures, and Math-I lessons not yet listed.
- **Not complete yet**: Math-I Apr 2024, Oct 2023, Apr 2023, Oct 2022, Apr 2022, Nov 2021 have a full solution only where a lesson exists; the others print as "Short outline only". Next: full exam-style solution + figure for those questions, year by year.
- **Credit**: "Developed by AYATULLAH" (link https://engineeringvisuallab.github.io/evlab/engineers/ayatullah-imani) in the footer of home, subject pages (assets/shell.js), lessons (assets/lesson-ui.js) and the PDF.
- **Footer tip on every page** (home, subject, lesson, PDF cover and every PDF page): "To score good marks in the exam, you must practise a lot, at least 5 times." Places: assets/shell.js, assets/lesson-ui.js + `.tip` in lesson-ui.css, cover and @page footer in pdf.html.

## 11. Mathematics-II (subject id math2, v5.0, 2026-12-19)
- Source: AMIE Section A (New) Mathematics-II papers: Oct 2024 (dated 11/03/2025) and Oct 2023 (dated 28/11/2023); 7 questions each, answer any 5, 17 printed parts per paper (34 in all). Scans: Mathematics-2_Board_Questions_11-3-2025_and_2023_.pdf.
- OWNER RULE: in every Math-II solution (and every other subject), the question is shown FIRST exactly as printed in the exam paper (same wording, (a)(b)(c) layout, marks in the right margin), then the solution steps below it.
- Data (single source): tools/math2_data.py (papers, topics, LESSONS list, printed questions as exam-card HTML, CONFIRM list of doubtful readings). Build: python3 tools/build_math2.py (writes assets/questions_math2.js and patches only the math2 entries of assets/catalog.js; re-run it after any run of build_catalog.py).
- Subject page: subjects/math2/index.html (copy of the chem page, loads questions_math2.js). subject.js shows math2 questions as exam-style cards (.exq in site.css) with "Solution coming soon"; the PDF button is hidden until the first lesson exists.
- Next: solutions, one question at a time, only when the owner says "start". Add a lesson block, add its tag in LESSONS of tools/math2_data.py, run build_math2.py. Questions already show above the solution on subject pages; lesson pages must show the same exam card above the board.
- Readings to confirm with the owner (small scan, watermark): Oct 2024 Q2(a) powers sin^5 and tan^5(x/2) (could be 3); Q2(b) numerator read as sin x (hidden by the watermark); Q3(a) first factor (1+1/n) has no power in the scan, the others have 1/n; Q4(a) y = x^2 (could be x^3); Q6(a) right side x^2 + 4x (sign blurred).
- Checked in jsdom only (no errors; both paper pages show 17 cards; home shows the Math-II book). Not seen on a real screen.

### 11b. Mathematics-II answers added (2026-12-19)
- All 34 printed parts now have a full exam-style answer script (tools/math2_solutions.py, shown under the question as "Show solution": ruled paper, red margin, boxed Ans.). Figures for sketch questions come from tools/math2_figs.py (inline SVG). Format: quick answer scripts like Chemistry, NOT voice lessons; LESSONS in math2_data.py is still empty.
- Every final answer was checked with sympy (differentiation of integrals, substitution into every ODE, numeric checks for areas, volumes, Simpson and trapezoid). 5 doubtful scan readings are marked on the website with a yellow "Reading to confirm" box (list CONFIRM in tools/math2_data.py, also a Reading note inside the answer where the answer changes). Alternative answers are in the notes: Q2(a) powers 3 (2/3 and 1 - ln 2), Q4(a) y = x^3 (pi/7), Q6(a) x^2 - 4x (y = (3 - 3x)e^x + x^2 - 2).
- MISTAKE / DOUBT LOG: (1) the scan readings above. (2) Oct 2023 Q4(a) region is ambiguous: the answer takes the region enclosed between the two curves above the x-axis, (3 pi - 8)a^2/12; the note gives the other reading (3 pi - 4)a^2/6. (3) Oct 2023 Q6(b) as printed has x^4 y''' + 2x^3 y'' - x^2 y' + x y = 1, which is not Cauchy form; it was divided by x to get x^3 y''' + 2x^2 y'' - x y' + y = 1/x (looks like the intended equation). (4) While building, an arithmetic slip (half circle area taken as pi a^2/4) was caught by the sympy check and fixed.
- site.css now has .exq .fr (fraction style). Before this, .fr existed only in the lesson template and pdf.html, so question cards on other subject pages may show unstyled fractions. Check the Chemistry and Mathematics-I subject pages.
- Not checked in a real browser (only jsdom and a WeasyPrint preview, which does not support inline-flex). Open subjects/math2/index.html once and look at fractions, figures and the ruled paper.
- Next, if the owner wants: voice lessons for chosen questions (add to LESSONS, run build_math2.py), PDF download button for math2 (hidden for now).

### 11c. Premium UI layer + WhatsApp (2026-12-19)
- New files: assets/premium.css, assets/premium.js (loaded by assets/shell.js on home, subject pages and sheets; delete the two loader lines in shell.js to switch the layer off), assets/wa.js (WhatsApp button; loaded by premium.js and, for lessons, by the last lines of assets/lesson-ui.js).
- WhatsApp: always-visible round button, bottom right, on home, subjects, sheets and every lesson (not printed). Number is kept out of the page text (built in wa.js / shell.js; only the button shows) with a pre-filled "advice / feedback" message that includes the page title. The same number is in the footer button ("Advice & feedback"). The number is written in assets/wa.js and assets/shell.js.
- PDF website link: pdf.html cover now prints "Website: https://engineeringvisuallab.github.io/amie-learning" (clickable) and the printed page footer carries engineeringvisuallab.github.io/amie-learning. The developer credit (AYATULLAH) stays as text. The home page and the footer show the same site URL; index.html has canonical and Open Graph tags for it.
- Look: glass sticky header with brand mark, reading-progress bar, search palette (Ctrl+K or "/", searches all lesson titles), compact mobile menu, animated aurora hero, gradient call-to-action, stat cards that count up (departments, live subjects, lessons, exam papers, from the catalog), reveal on scroll, richer book covers, pill-shaped "Show solution" buttons, new 3-column footer (about + site link, subject links, WhatsApp). Home cards now say "Questions with answers" for subjects without lessons and "1 lesson" in the singular. Fixed the empty orange pill that appeared in the Math-II header.
- Class-name warning: site.css already uses .stat/.stats and .in, so the new classes are .kpi/.kpis and .seen. Keep that in mind before renaming.
- Tested with headless Chromium screenshots (desktop 1280, mobile 390), no page errors. Not tested on a real phone or in Safari.
- Ideas not done yet: Bengali/English toggle, bookmarks and "continue where you left off" (localStorage), installable app (manifest and service worker), dark/light switch for lessons, sharing buttons, a real logo file.

## 12. Physics (subject id physics, v5.1, 2026-12-19)
- Source: AMIE Section A (Old & New) Physics papers: Oct 2025 (dated 04/07/2026, photos 2026_1.jpg and 2026_2.jpg), Apr 2025 (dated 18/11/2025) and Oct 2024 (dated 17/03/2025) (both from Physics_Board_Questions.pdf, 4 pages). Each paper: 7 questions, answer any 5, every question has (a)(b)(c) = 21 printed parts per paper (63 in all). All new: nothing of Physics existed before.
- OWNER RULE (same as Math-II): in every Physics solution the question is shown FIRST exactly as printed (same wording, (a)(b)(c) layout, marks in the right margin), then the solution steps below it.
- Data (single source): tools/physics_data.py (papers, topics, LESSONS list, printed questions as exam-card HTML, CONFIRM list of doubtful readings). Build: python3 tools/build_physics.py (writes assets/questions_physics.js and patches only the physics entries of assets/catalog.js; re-run it after any run of build_catalog.py). It also checks that every paper has all 21 parts and that the marks add up to 140 (7 x 20).
- Subject page: subjects/physics/index.html (copy of the math2 page, loads questions_physics.js). assets/subject.js shows physics questions as exam-style cards (flag EX = math2 or physics) with "Solution coming soon"; the PDF button is hidden until the first lesson exists. Also touched: assets/shell.js (Physics link), index.html (Physics book cover in the `look` map), assets/lesson-ui.js (loads questions_physics.js for the breadcrumb), pdf.html (loads questions_physics.js).
- Next: solutions, one question at a time, only when the owner says "start". Add a lesson block, add its tag in LESSONS of tools/physics_data.py, run build_physics.py. Lesson pages must show the same exam card above the board.
- Readings to confirm with the owner: see CONFIRM in tools/physics_data.py (Apr 2025 Q4(c) 2*pi*t/10, Apr 2025 Q6(c) sigma, Apr 2025 Q4(b) 'same time', Oct 2025 Q6(c) cm^3 / cm^2 units, Oct 2025 Q7(c) field value). Same question repeats: Apr 2025 Q5(c) = Oct 2024 Q4(c); the Carnot-engine derivation is in all three papers; Gauss law line charge appears in Oct 2024 Q5(b) and Oct 2025 Q7(b).
- Checked in jsdom only (no errors; each paper page shows 21 cards; home shows a live Physics book). Not seen on a real screen.
- Step PH2 (2026-12-19): solutions started, serial order from the newest paper. Lesson 1 = lessons/physics/kinetic-theory-molecule-energy (Oct 2025 Q1(a), Q1(b), Q1(c): assumptions, derivation of PV = 1/3 mN c^2 and mean K.E. = 3/2 kT, numerical E = 6.31e-21 J at 305 K with k = 1.38e-23 assumed). Built by tools/build_physics_lessons.py (same template, voice, khata board and teacher's pointer as Chemistry; pointer targets in tools/physics_pointers.py PTR_PHY; the printed question card is built in, above the board). To add a Physics lesson: add a lesson(...) block to build_physics_lessons.py, its PTR_PHY entry, its line in LESSONS of tools/physics_data.py, then run: python3 tools/build_physics_lessons.py && python3 tools/build_physics.py
- Step PH3 (2026-12-19): lesson 2 = lessons/physics/carnot-engine-efficiency: Oct 2025 Q2(a)(b)(c) plus the same derivation tagged for Apr 2025 Q2(b) and Oct 2024 Q2(b) (their printed question cards are all shown at the top of the lesson). Q2(c) of the other two papers (450/350 K numerical, steam and ice point) and their Q2(a) (thermal equilibrium, reversible/irreversible) are NOT covered yet: they need their own small lessons or tags. P-V figure uses gamma = 5/3 and T2 = T1/2 so that the four corners are clearly apart. Next: Oct 2025 Q3 (lens deviation, equivalent focal length of two lenses, principal points).
- Step PH4 (2026-12-19): ALL Physics solutions finished. 18 lessons cover all 63 printed question parts of Oct 2025, Apr 2025 and Oct 2024 (checked by script: 63 of 63, no 'Solution coming soon' left). Lesson list and tags: tools/physics_data.py LESSONS. Lesson code is split by topic in tools/physics_lessons_a.py (thermo: vdw-equation, equipartition-specific-heats, thermal-equilibrium-reversibility), _b.py (optics: lens-combination, single-slit-diffraction, youngs-double-slit), _c.py (newtons-rings, simple-harmonic-motion, damped-vibrations, lissajous-figures), _d.py (wave-motion-energy, reverberation), _e.py (electric-field-line-charge, gauss-law-sheets, ohms-law-current-density, biot-savart-force-on-wire); the first two lessons (kinetic-theory-molecule-energy, carnot-engine-efficiency) are in tools/build_physics_lessons.py. build_physics_lessons.py exec()s every tools/physics_lessons_*.py. Pointers are in each part file (PTR_PHY) and tools/physics_pointers.py.
- Rebuild everything: python3 tools/build_physics_lessons.py && python3 tools/build_physics.py (the second one prints WARNING if a lesson file is missing).
- Questions where the printed paper looks wrong and the lesson says so: Oct 2025 Q4(c) (screen 2.6 cm gives a non-visible wavelength; answered as printed, note says 2.6 m would give 8e-7 m), Apr 2025 Q5(c) and Oct 2024 Q4(c) (wave equation printed without x; read as 0.15x for the wave velocity, stated in the solution), Oct 2025 Q6(c) (cm printed, metres used in Sabine's formula), Oct 2024 Q1(c) (translational 3/2 RT as the answer, 5/2 RT noted). Apr 2025 Q4(c) uses 2*pi*t/10 (t is hard to see in the scan).
- Checked: jsdom for every lesson (no errors, pointer targets inside the canvas, question cards, footer note) and pictures of every step drawn with node-canvas. NOT checked: the spoken voice, the PDF download page (pdf.html needs a web address, not a folder), a real browser.
- Checked: jsdom (no errors, 7 steps, pointer targets inside the canvas, question card and footer note present) and node-canvas pictures of every step. The real spoken voice was NOT RUN.

## 13. Engineering Materials (subject id engmat, v5.2, 2026-12-19)
- Source: AMIE Section A (Old & New) Engineering Materials papers: Oct 2024 (dated 22/03/2025) and Apr 2023 (dated 24/06/2023). Scans: resources/Materials_Board_Questions.pdf (6 pages: pp.1-2 Oct 2024, pp.3-5 Apr 2023, p.6 = Tables 1-5 for Apr 2023 Q6(a)). Each paper: 7 questions, answer any 5. Oct 2024: Q1-Q6 have (a)(b), Q7 = five short notes (one part, key Q7) = 13 printed parts. Apr 2023: Q1-Q3 have (a)(b)(c), Q4-Q6 (a)(b), Q7 = short notes = 16 parts. 29 parts in all, 140 marks per paper (7 x 20). All new: nothing of Materials existed before.
- OWNER RULE (same as Math-II and Physics): in every Materials solution the question is shown FIRST exactly as printed (same wording, (a)(b)(c) layout, marks in the right margin), then the solution steps below it.
- Data (single source): tools/materials_data.py (papers, topics, LESSONS list, printed questions as exam-card HTML, CONFIRM list of doubtful readings). Build: python3 tools/build_materials.py (writes assets/questions_engmat.js and patches only the engmat entries of assets/catalog.js; re-run it after any run of build_catalog.py; it checks every part is present and each paper adds up to 140 marks). Q7 uses part code '-' (key 'Q7', no letter).
- Subject page: subjects/engmat/index.html (copy of the physics page, loads questions_engmat.js). Also touched: assets/subject.js (EX flag now includes engmat: question cards with 'Solution coming soon'), assets/shell.js (Engineering Materials link), index.html (engmat book cover in the `look` map), assets/lesson-ui.js and pdf.html (load questions_engmat.js). The PDF button is hidden until the first lesson exists. Lesson folders will be lessons/engmat/<topic>/lesson.html.
- Apr 2023 Q6(a) card carries the printed Tables 1-5 inside a 'Tables' dropdown (Table 4: only the non-air-entrained rows, matching the standard ACI 211.1 values; Table 3, 5 re-checked against the scan).
- Readings to confirm with the owner: see CONFIRM in tools/materials_data.py (Apr 2023 scan partly hidden by watermark; Apr 2023 Q5(a) Specification column has only three values: 98 at 25 mm, 45 at 9.5 mm, 6 at 2.36 mm; Oct 2024 Q6(a) 'Find Aggregate' kept as printed).
- Same or overlapping questions (build one lesson, add the other tags to its qs list): Oct 2024 Q4(b) = Apr 2023 Q2(b) (plastics); Oct 2024 Q5(a) = Apr 2023 Q4(a) (workability); Oct 2024 Q2(b) = Apr 2023 Q4(b) (strength of concrete); Oct 2024 Q1(a) ~ Apr 2023 Q2(a) (corrosion); Oct 2024 Q5(b) ~ Apr 2023 Q3(a) (painting defects); Oct 2024 Q3(b)(i) ~ Apr 2023 Q1(b) (cement types); Oct 2024 Q2(a) ~ Apr 2023 Q3(b) (ferrocement repair).
- Numerical questions (need real calculation, Tables, units, assumptions in an 'Assumed' line): Oct 2024 Q4(a) (blend FM, Cc, Cu), Oct 2024 Q6(a) (field mix ratio, bags/tonnes/litres for 25 ft beam 15 x 24 in.), Apr 2023 Q5(a) (blend ratio to meet specification), Apr 2023 Q6(a) (ACI 211.1 mix design, 32 MPa).
- Next: solutions, one question at a time, only when the owner says 'start'. Suggested serial order: Oct 2024 Q1(a) first. Add a lesson block (new tools/build_materials_lessons.py, same template/voice/khata board/teacher's pointer as Physics; pointer targets in a new tools/materials_pointers.py), add its tag in LESSONS of tools/materials_data.py, run build_materials.py.
- Checked in jsdom only: Oct 2024 page shows 13 cards, Apr 2023 page 16, home lists Engineering Materials, no script errors. Not seen on a real screen.
- Step EM2 (v5.3, 2026-12-19): solutions started. Lesson 1 = lessons/engmat/corrosion-reinforcement (Oct 2024 Q1(a), 10 marks: causes of corrosion, why prevention matters, factors, and the 3-stage process in reinforced concrete: film lost by carbonation/chlorides, corrosion cell with anode/cathode reactions, rust expands 2-6 times, cracks, spalling). 7 voice steps; the answer script has a drawn khata sketch of the corrosion cell. Built by tools/build_materials_lessons.py (copy of the Physics builder: same template, voice, khata board, teacher's pointer; the printed question card is built in above the board). Pointer targets: tools/materials_pointers.py (PTR_EM). To add a Materials lesson: add a lesson(...) block to build_materials_lessons.py (before the 'assemble' line), its PTR_EM entry, its line in LESSONS of tools/materials_data.py (add the other year tags for repeated questions, e.g. Apr 2023 Q2(a) for corrosion if the owner accepts it as the same question), then run: python3 tools/build_materials_lessons.py && python3 tools/build_materials.py
- Note for Q1(a) answer: no sketch is asked, the corrosion-cell sketch is an extra for marks. Apr 2023 Q2(a) (causes of corrosion + prevention MEASURES) is NOT the same question: it asks for prevention measures, which this lesson does not cover; a short extra step or a second lesson is needed.
- Next in serial order: Oct 2024 Q1(b) (timber defects and preservation), then Q2(a), Q2(b) ... Q7.
- Checked: headless Chromium (no page errors; all 7 steps stepped through; desktop and phone width; breadcrumb lists Q1(a) as built, others 'lesson coming soon'; question card present). The real spoken voice was NOT RUN.
- Header v5.4 (2026-12-19, owner request): the long row of subject links is replaced by three dropdowns in assets/shell.js: Department (from catalog departments) > Section A/B > Subject (live subjects open their page, unbuilt ones are shown 'coming soon' and disabled; Section B shows Compulsory/Optional). The current subject page selects its own department/section; the chosen department is remembered in the browser (localStorage 'amieDept'). The footer lists only Home and Back to top. New subjects appear automatically from assets/catalog.js (no change in shell.js). CSS appended at the end of assets/site.css. Checked in headless Chromium (desktop and phone width), no errors.
- Step EM3 (v5.5): lesson 2 = lessons/engmat/timber-defects-preservation (Oct 2024 Q1(b), 10 marks: shakes (heart, star, cup, ring, radial) with khata sketch, knots, rind gall, enemies and preservatives, surface methods, hot-and-cold, pressure (Bethell, Lowry/Rueping), sap displacement). Built the same way as lesson 1. Checked in headless Chromium (no errors); real voice NOT RUN.
- STILL TO DO (serial order, one lesson per question, question card first): Oct 2024 Q2(a), Q2(b), Q3(a), Q3(b), Q4(a)*, Q4(b), Q5(a), Q5(b), Q6(a)*, Q6(b), Q7; then Apr 2023 Q1(a), Q1(b), Q1(c), Q2(a) (+prevention measures), Q2(c), Q3(b), Q3(c), Q5(a)*, Q5(b), Q6(a)*, Q6(b), Q7; repeated ones get extra tags on an existing lesson (see overlaps above). * = numerical, needs full calculation with the printed data and Tables.
- Step EM4 (v5.6): lesson 3 = lessons/engmat/ferrocement-slab-repair (Oct 2024 Q2(a): advantages of ferrocement, 8-step repair of a spalled slab, khata sketch). Done so far: Oct 2024 Q1(a), Q1(b), Q2(a). Next: Oct 2024 Q2(b) (age, curing, w/c on strength; tag Apr 2023 Q4(b) too), then Q3(a) ... as in the STILL TO DO list above. Real voice NOT RUN.
- Step EM5 (v5.7): lesson 4 = lessons/engmat/concrete-strength-factors (Oct 2024 Q2(b) AND Apr 2023 Q4(b), same question: age, curing, w/c ratio with graphs, ACI Table 2 values). Done so far: Oct 2024 Q1(a), Q1(b), Q2(a), Q2(b); Apr 2023 Q4(b). Next: Oct 2024 Q3(a) (C3A, C3S, C2S, C4AF functions + hydration-rate sketches). Real voice NOT RUN.
- Step EM6 (v5.8): lesson 5 = lessons/engmat/cement-compounds (Oct 2024 Q3(a): functions of C3S, C2S, C3A, C4AF, heat values, order of rate, khata sketch of strength-vs-age curves). Done so far: Oct 2024 Q1(a), Q1(b), Q2(a), Q2(b), Q3(a); Apr 2023 Q4(b). Next: Oct 2024 Q3(b) (PCC vs OPC; rapid hardening vs quick setting; also covers Apr 2023 Q1(b)(i)-(ii) partly: high early strength vs OPC, low heat vs OPC). Real voice NOT RUN.
- Step EM7 (v5.9): lesson 6 = lessons/engmat/cement-types-compared (Oct 2024 Q3(b) AND Apr 2023 Q1(b): PCC vs OPC, rapid hardening vs quick setting, high early strength vs OPC, low heat vs OPC; typical textbook values, check against class notes). Done so far: Oct 2024 Q1(a), Q1(b), Q2(a), Q2(b), Q3(a), Q3(b); Apr 2023 Q1(b), Q4(b). Next: Oct 2024 Q4(a) (numerical: blended aggregate FM, Cc, Cu, mix 2:4:6). Real voice NOT RUN.
- Step EM8 (v5.10): lesson 7 = lessons/engmat/blended-aggregate-fm-cc-cu (Oct 2024 Q4(a), numerical, 10 marks). Worked values (checked by script): combined % passing at 25/19/9.5/4.76/2.36/1.18/0.6/0.3 mm = 98.17/77.17/43.33/19.33/6.00/3.33/1.00/0.00; FM = 6.50 (sum 649.84, sieves 38 to 0.15 mm, 100 % retained on 0.15 assumed); D10 = 2.91, D30 = 6.47, D60 = 13.37 mm (log interpolation); Cu = 4.59; Cc = 1.08 (well graded for gravel: Cu > 4, 1 < Cc < 3). Assumed: dashes = 100 % passing. Apr 2023 Q5(a) (blend to a specification) is a DIFFERENT question: find the mix ratio of A, B, C. Done so far: Oct 2024 Q1(a), Q1(b), Q2(a), Q2(b), Q3(a), Q3(b), Q4(a); Apr 2023 Q1(b), Q4(b). Next: Oct 2024 Q4(b) (plastics, tag Apr 2023 Q2(b)). Real voice NOT RUN.
- Step EM9 (v5.11): lesson 8 = lessons/engmat/plastics-building-material (Oct 2024 Q4(b) AND Apr 2023 Q2(b), 8 marks there: properties, shortcomings, thermoplastic vs thermosetting table, molecule animation; typical textbook values). Done so far: Oct 2024 Q1(a), Q1(b), Q2(a), Q2(b), Q3(a), Q3(b), Q4(a), Q4(b); Apr 2023 Q1(b), Q2(b), Q4(b). Next: Oct 2024 Q5(a) (workability, tag Apr 2023 Q4(a)). Real voice NOT RUN.

## 14. Formula, Abbreviation and Units sheets (v6.0, 2026-12-19)
- OWNER RULE: every subject on the site (all 63 in assets/catalog.js, live AND coming soon) gets ONE standard sheet: important formulas, abbreviations (with full form), units, and unit derivation step by step (for example Pa = N/m2 = kg/(m.s2)). It is standard for the whole subject, NOT tied to a paper, a year or a particular question.
- Data (single source): tools/sheets_data/<subject_id>.py (a DATA dict: title, intro, formulas = groups of [topic, formula], abbr, units = [quantity, symbol, unit, in base units, how it comes], conv). Build: `python3 tools/build_sheets.py` (checks the shape, writes assets/sheets/<id>.js and assets/sheets_list.js = list of ready sheets).
- Page: sheets/index.html?sub=<id> + assets/sheet.js + assets/sheet.css (own css, site.css unchanged). Has search, jump links, and Print / Save as PDF (browser print, print styles hide header and buttons). Unknown or not-yet-written sheet shows 'being written'.
- Where the link shows: live subject pages (assets/subject.js, v6.2 owner layout: left page = title, search box, then the 'Formulas, Abbreviations & Units' entry, then the paper list; it is NOT a row on the right page; loads sheets_list.js itself; the book opens on the latest paper by default) and home page coming-soon book cards (index.html, only when the sheet exists). Live book covers are links, so no button there.
- Batch plan: (ALL 63 SUBJECTS NOW DONE, v7.0; the lines below are the history) batch 1 = the 7 live subjects (math1, math2, physics, chem, bfm, som, engmat): DONE. Batch 2 (Civil, part 1) DONE: mechanics, pmm, surveying, c-struct, c-rcc, c-geo. Batch 3 (Civil, part 2) DONE: eng-econ, draw-civil, c-design, c-hydro, c-transport, c-water, c-pcm, comp-fund. Civil still to do: c-steel, c-rail, c-channel, c-soildyn, c-waste, c-socio, c-prof, c-geology. Next batches, department-wise from catalog.js: Civil, Mechanical, EEE, Chemical, CSE (skip subjects that already have a file). To add a subject: copy a data file, rename to the catalog id, fill it, run build_sheets.py.
- Content source: standard textbook coverage of the subject, not the official IEB syllabus (the catalog is DRAFT). Values to re-check when the syllabus is confirmed: engmat ACI 318 target-strength rule, bfm minor-loss coefficients.
- Checked in headless Chromium (Playwright): all 7 sheets load, tables and search work, subject-page link works on paper tab and All topics, not-ready sheet shows the message, phone width 390 has no sideways scroll, no script errors. Print to a real PDF was NOT RUN.
### 14b. Stacked fractions and the reuse files (v7.0, 2026-12-20)
- Owner rule: fractions in formulas are drawn with a horizontal bar (numerator over denominator), not with a slash. Data files still use plain text with ' / ' or '/'. tools/fraction.py converts them at build time into markers (open bracket, numerator, separator, denominator, close bracket, Unicode U+27E6 / U+00A6 / U+27E7). assets/sheet.js (function rich) draws the marker as a fraction, and also draws X_abc as a subscript. assets/sheet.css has the .fr styles. Search uses the plain text.
- The converter only touches the formula column and the 'In base units' column. It skips units such as m/s, kg/m3, J/(mol.K), exponent fractions such as R^(2/3), and prose. When a prose word comes just before a slash, write the numerator in brackets in the data file: '(weight in air) / (weight in air - weight in water)'. Check a new sheet in the browser after writing it.
- Some sheets reuse another data file through import and then add or change groups: elem-elec and e-energy use basic-elec; e-digital uses dld; e-station uses m-power; m-thermo uses thermal; m-fluid uses bfm; ch-control uses m-control. Change the base file and all of them follow after build_sheets.py.
- All 63 catalog subjects now have a sheet. Live subjects show the entry on the left page of the book (under the search box); coming-soon subjects show the 'Formula & Units sheet' link on their home book card.
- Content note: written from standard textbook coverage (not the official IEB syllabus). Code based formulas (ACI 318, AISC 360, UBC/BNBC 1993 seismic form, IRC) should be checked against the edition used in the exam. Real PDF print of a sheet was NOT RUN (the browser print dialog is used).

## 14. One pattern for question and solution pages (v6.4, 2026-12-20)
- OWNER RULE: every subject shows the printed question and the answer in the SAME font and size: Times New Roman 17px, question card as exam paper ((a)(b)(c) label on the left, marks in brackets at the right margin, line-height 2.1), answer board lines 17px.
- Shared CSS now lives in assets/lesson-ui.css (.exq, .exr, .exb, .exl, .exm and #sol .ln). Lesson files no longer need an inline .exq style (old inline copies are harmless).
- Lesson question cards of math1 (47) and chem (12) were rewritten from the old plain card (.examq) to the exam card (.exq) inside <!--examq--> ... <!--/examq-->. New lessons of any subject must use the same markup: tag line 'Question - AMIE <paper> Q. No. n(x) - m marks', then <div class="exr"><div class="exb"><b class="exl">(x)</b>text</div><span class="exm">(m)</span></div>.
- assets/subject.js: all subjects now draw question cards in the exam style (plain text from questions.js / questions_chem.js is wrapped by exwrap()); chem short solutions still open under 'Show solution'. assets/site.css: solution details font 16px -> 17px.
- NOT done on purpose (owner said skip): fractions (numerator/denominator, .fr) and units styling.
- OPEN: bfm (16 lessons) and som (13 lessons) have no printed question text in the repo, so their lessons and subject pages cannot show the exam-style question card yet. Needs the printed paper text (owner to supply the PDF/photos), then add assets/questions_bfm.js and questions_som.js in the physics format and a <!--examq--> block in each lesson.
- NOTE: the old generator scripts of math1/chem lessons are not in tools/, so regenerating those lessons would bring back the old plain card; patch the generator first.

## 15. English only (v6.5, 2026-12-20)
- OWNER RULE: the website (menus, buttons, header, footer, home and subject pages, answer board) is always in English. EXCEPTION since section 16: an optional Bangla version of the TEACHER narration inside a lesson.
- Removed: the language button in the header (assets/premium.js), the Bangla dictionary (assets/i18n.js is now an English-only stub that can be deleted; nothing loads it any more) and the Bangla message set of the WhatsApp box (assets/wa.js).
- Checked by script: no Bengali characters or escapes remain in any website file.

## 16. Optional Bangla teacher voice in a lesson (v6.6, 2026-12-20, SAMPLE)
- OWNER DECISION: default is English. A student can switch a lesson to Bangla. UPDATED 2026-12-20 (owner): the Bangla version is PURE Bangla script, with NO English text and no digits at all; technical words, letters and numbers are written in Bangla script (কিউ ওয়ান, তিনশো পাঁচ কেলভিন). English mode stays English only. Bangla is spoken sentence by sentence with the Bangla voice (assets/lang-voice.js). tools/add_bn_voice.py refuses any Latin letter or digit. The answer board (exam script), pointer labels, buttons and titles stay English always.
- Files: assets/lang-voice.js (shared, does everything) + lessons/<subject>/<lesson>/narration_bn.js (window.AMIEBN = one Bangla string per step, SAME number and order as N in lesson.html). A lesson gets the switch only if its lesson.html has, after <!--ui-end-->: <script src="narration_bn.js"></script><script src="../../../assets/lang-voice.js"></script>. A rebuild of the lesson by a generator script removes this line, so add it to the generator too.
- How it works: the switch (English | Bangla, remembered in localStorage amieLessonLang) replaces N[] in place with the Bangla text (so caption, timing and lesson-ui.js keep working) and wraps speechSynthesis.speak(): the text is cut into Bangla runs (spoken with a bn voice, lang bn-BD) and English runs (spoken with the lesson's English voice), played one after the other; the lesson goes to the next step when the last run ends. speechSynthesis.cancel is wrapped to stop the chain.
- Needs a Bangla voice on the device (Android Chrome: Google Bangla; iPhone: Bengali; Windows: language pack). If none exists the Bangla parts may stay silent; the Bangla caption is always shown.
- MALE VOICE FIRST (owner request 2026-12-20): the end of assets/lesson-ui.js (loaded by every lesson, before lang-voice.js) wraps speechSynthesis.speak(): it picks the best MALE voice by name for English and for Bangla (David, Mark, Guy, Daniel...; Pradeep, Bashkar...), else the first voice with pitch 0.8. Two drop-downs in the voice bar (English voice, Bangla voice, remembered as amieVoice_en / amieVoice_bn) let the student choose any voice. Real male voices depend on the device; a guaranteed male voice everywhere needs pre-recorded audio files (not done, files would be large).
- Owner approved the sample after testing on his phone (2026-12-20). Add Bangla to a lesson with: python3 tools/add_bn_voice.py lessons/<subject>/<lesson> narration.json (writes narration_bn.js and adds the two script tags). Lessons with Bangla so far: physics/kinetic-theory-molecule-energy, physics/carnot-engine-efficiency. Next in order: the other physics lessons, then the other subjects, one lesson per step.
- First sample details: lessons/physics/kinetic-theory-molecule-energy (7 steps). Tested with a mocked speechSynthesis in jsdom (order of runs, voices, step advance, switching back). NOT yet tested on a real phone: owner to test voice quality, pauses between runs and the Bangla wording. After the owner's OK: write narration_bn.js for the other lessons one by one.


## 17. GAP-CLOSING WORK PLAN (v7.0, 2026-12-20) - make every subject match the main system
- WHY: audit of the zip found: Mathematics-II has 0 voice lessons (34 printed parts, only quick "Show solution" scripts); Chemistry has 12 lessons for 47 of 75 parts (28 parts only a short numbered list); Math-I covers 2026 and Oct 2024 fully but only 7/8/1/1 parts of Apr 2024, Oct 2023, Apr 2023, Oct 2022 and nothing of Apr 2022 and Nov 2021; Engineering Materials 1 of 29 parts; SOM and BFM have no printed-question cards; khata figures (drawn inside the answer script) exist only in SOM; Bangla teacher voice only in 2 physics lessons.
- OWNER ORDER (2026-12-20): do ONE step at a time, in this order, starting with Math-II ("age math 2 ta koro"). After each step update PROGRESS.md and deliver a zip with ONLY the changed/new files.
- STEP A = Mathematics-II voice lessons (all 34 parts). Same system as Physics: tools/build_math2_lessons.py (builder, copy of build_physics_lessons.py), tools/math2_lessons_*.py (lesson blocks), tools/math2_pointers.py (PTR_M2). Each lesson = printed question card first (exam style), plain question, real-life meaning, moving graph with teacher's pointer, answer script with numbered equations and boxed Ans., English voice, check step (differentiate the answer, or substitute into the ODE). Reuse the sympy-checked answers in tools/math2_solutions.py (do not re-derive differently). Rebuild: python3 tools/build_math2_lessons.py && python3 tools/build_math2.py. Lesson list (folder = tags):
  A1 integral-sqrt-quadratic = Oct24 Q1(a)
  A2 integral-tan-half-substitution = Oct24 Q1(b)
  A3 integral-by-parts-quotient = Oct24 Q1(c)
  A4 integral-partial-fractions-ab = Oct23 Q1(a)
  A5 integral-sqrt-completing-square = Oct23 Q1(b)
  A6 integral-exponential-half-angle = Oct23 Q1(c)
  A7 reduction-sin-and-tan-powers = Oct24 Q2(a)
  A8 reduction-sin-m-cos-n = Oct23 Q2(a)
  A9 definite-integral-properties = Oct24 Q2(b), Oct23 Q2(b)
  A10 limit-of-sum-as-integral = Oct24 Q3(a), Oct23 Q3(a)
  A11 beta-gamma-relation = Oct24 Q3(c)
  A12 gamma-half-gaussian = Oct23 Q3(c)
  A13 area-between-curves = Oct24 Q3(b), Oct23 Q3(b)
  A14 volume-of-revolution = Oct24 Q4(a), Oct23 Q4(c)
  A15 cardioid-length-and-area = Oct24 Q4(b), Oct23 Q4(b)
  A16 area-parabola-circle = Oct23 Q4(a)
  A17 trapezoid-and-simpson = Oct24 Q4(c), Oct23 Q5(a)
  A18 form-ode-eliminate-constants = Oct24 Q5(a)
  A19 first-order-ode-oct24 = Oct24 Q5(b)(i)(ii)
  A20 first-order-ode-oct23 = Oct23 Q5(b)(i)(ii), Q7(a)
  A21 constant-coefficient-ode = Oct24 Q6(a), Oct23 Q6(a)
  A22 cauchy-euler-ode = Oct24 Q6(b), Oct23 Q6(b)
  A23 ode-y-absent-and-factorised-operators = Oct24 Q7(a)(b), Oct23 Q7(b)
  (a lesson with two papers = two question cards at the top and the two answers in the script, as in physics/carnot-engine-efficiency). Keep the owner's doubt notes (CONFIRM list, HANDOFF 11b) and show them in the lesson too.
- STEP B = Chemistry: the 28 parts that still have only a short list: full voice lessons (tools/chem_data.py LESSONS, tools/build_chem_lessons.py, tools/chem_pointers.py), exam-card + answer-script style, then exam figures for the PDF.
- STEP C = Math-I: Apr 2024 Q3, Q4(b)(c), Q5, Q6, Q7; then Oct 2023, Apr 2023, Oct 2022, Apr 2022, Nov 2021 (see section 9; compare with existing lessons first, same question = add the year tag only).
- STEP D = Engineering Materials: Oct 2024 Q1(b) onward, then Apr 2023 (section 13).
- STEP E = SOM and BFM printed-question cards (owner must supply the paper PDF/photos), then the exam card in each lesson.
- STEP F = khata figures (drawn inside the answer script) for Math-I, Physics, Chemistry, BFM (section 3e).
- STEP G = Bangla teacher voice for the other lessons (section 16), one lesson at a time.
- Rules that never change: English-only website; question first exactly as printed; answer script style 3d; real spoken voice cannot be tested here, say so; no word like "full marks" promise.

- STATUS (2026-12-20): A1 to A23 ALL DONE (Step A18-A23 below). Math-II voice lessons are complete. Lessons are written with gl() in tools/math2_lessons_0.py (see tools/math2_lessons_b.py as the example); the old A1 block in math2_lessons_a.py is unchanged. How to add one: append a lesson(...) block to tools/math2_lessons_a.py (copy A1: SOL, N, T, draw), add its PTR_M2 entry in tools/math2_pointers.py, add its tuple in LESSONS of tools/math2_data.py, then run python3 tools/build_math2_lessons.py && python3 tools/build_math2.py. Graph helpers in draw(): win, frame, plot, clipOn, Ln, Tx, Dt, GX, GY; define curves in DATA as top-level consts so PTR_M2 can reuse them (XM() = moving point).

- STEP A18-prep (2026-12-20, v7.2): ODE graph helpers added to the factory (tools/math2_lessons_0.py, inside DRJS; tested in a throwaway lesson, headless Chromium, no page errors, slope field + tangent + RK4 curve + family all drawn; the throwaway lesson is NOT in the zip). Use them in the `show=` list of a gl() step:
  ['field', f, nx, ny, 'mute']              slope field of y' = f(x,y): nx x ny short marks (existing item)
  ['ode', f, x0, y0, 'red', width, dash, 0]  solution curve through (x0,y0) by RK4, drawn both ways across the window; x0,y0 may be functions (moving start); a dot marks the start unless the last item is 0; 6th item truthy = dashed
  ['tang', f, x0, y0, 'good', halfwidth]     short tangent segment with slope f(x0,y0) at (x0,y0) (x0,y0 may be functions)
  ['fam', g, [c values], 'wire', width]      family of curves y = g(x,c) for each constant c (for 'eliminate the constants' and general solutions; c list may be a function)
  f is written as (x,y)=>... and g as (x,c)=>... ; implicit or vertical-slope cases (y = 2px + p^2 y) are drawn as ['f',x=>...] or ['p',...] curves instead.
  Next: build A18 form-ode-eliminate-constants (Oct24 Q5(a), 6 lines in math2_solutions) with a ['fam'] picture, then A19 ... A23, 1-2 lessons per step.

- Step A18-A23 (2026-12-20, v7.3): Mathematics-II ODE lessons built, ALL 34 printed Math-II parts now have a voice lesson (23 lessons): form-ode-eliminate-constants (Oct24 Q5(a)), first-order-ode-oct24 (Oct24 Q5(b)(i)(ii)), first-order-ode-oct23 (Oct23 Q5(b)(i)(ii) + Q7(a)), constant-coefficient-ode (Oct24 Q6(a) + Oct23 Q6(a)), cauchy-euler-ode (Oct24 Q6(b) + Oct23 Q6(b)), ode-y-absent-and-factorised-operators (Oct24 Q7(a)(b) + Oct23 Q7(b)). New file tools/math2_lessons_e.py (uses the ODE helpers of the factory); tools/math2_data.py LESSONS got 6 lines (topics 'First order differential equations' for A18-A20, 'Higher order differential equations' for A21-A23); pointer targets are generated by gl() into PTR_M2. Rebuilt with: python3 tools/build_math2_lessons.py && python3 tools/build_math2.py (output: 23 math2 lessons, 34 parts, no missing solutions).
  CHECKED: every answer re-checked with sympy (substituted back into its ODE, residual 0) and with RK4 for the implicit answers (Oct24 Q5(b)(i): F constant along the curve to 1e-12; Oct24 Q5(b)(ii) formula = RK4 solution; Oct23 Q5(b)(ii) slope of ln y + sqrt(x/y) = C equals the equation). Headless Chromium (Playwright): all 40 steps of the 6 lessons stepped through, no page errors, question cards present (2 cards for the 2-paper lessons), every step picture looked at (contact sheets). Real spoken voice NOT RUN. Phone width (390 px) checked for ALL 23 math2 lessons: no page errors, no sideways scroll.
  Pictures: slope fields only where the equation is y' = f(x,y) (Oct24 Q5(b)(i)(ii), Oct23 Q5(b)(i)(ii)); the family-of-curves item ['fam'] for the others; Q7(a) Oct23 (y = 2px + p^2 y) is drawn as the parabola family y^2 = 2cx + c^2 with the tangent slope p = c/y (the check 2px + p^2 y = y is printed live). Live numbers (residual of the ODE, F constant) are printed in the legend; two nearby numbers are shown to 3 decimals because the moving point changes between the two reads.
  Readings kept from the earlier notes: Oct24 Q6(a) right side x^2 + 4x (alternative x^2 - 4x is shown as a dashed curve in the last step of that part); Oct23 Q6(b) is printed x^4 y''' + ... = 1, the lesson says it was divided by x to get Cauchy's form x^3 y''' + 2x^2 y'' - x y' + y = 1/x (step 5 of cauchy-euler-ode); answer ordering of constants A = -c1/4 etc. as in math2_solutions.py.
  NEXT (owner decision pending): the Math-II voice lessons are complete. Next in the plan is STEP B (Chemistry, the 28 parts without a full lesson), and the question-card style fix the owner asked for (see below). Owner asked 2026-12-20: finish Math-II first (done now).
- OWNER NOTE 2026-12-20: the line 'Gamma(1/2) = root pi and the area under the bell curve e^(-x^2)' with '7 marks' (a lesson TITLE in the 'By topic' list of the subject page, assets/subject.js from LESSONS titles) looks unlike a real exam line. Owner prefers the exam-card look (label (a) on the left, marks (7) at the right margin, printed wording) wherever a question is shown. TO DO: find where topic-list rows are drawn (assets/subject.js) and show the printed question card there instead of the lesson title for every subject.
- Step EM10 (v7.5): papers added to engmat by appending to tools/materials_data.py (helpers qa/pt hide marks when show=False; PAPERS reordered newest first). Rebuild: python3 tools/build_materials.py. Page-to-paper map of the book scan: Oct 2023 = pp.5-7; Oct 2022 = pp.61+64; Apr 2022 = pp.49+53; Nov 2021 = pp.39+42; Oct 2019 = pp.29+31; Apr 2019 = pp.22+23; Oct 2018 = pp.20+24; Apr 2018 = pp.14+16. Book answers sit in the other pages and cross-refer by paper (e.g. 'See Solution Nov-21 Q.N 3(a)'), which is how the untitled pages were assigned. Owner rule for the next step: solve every paper except Apr 2023 (owner did it); the PDF is not needed for solving.

## Math-I Apr 2023 batch 2 (2026-12-22)
- DONE: Apr 2023 Q3(b), Q3(c), Q4(a), Q4(b), Q4(c), Q5(a), Q5(b) = lessons/math1/y23-* (7 new lessons), built by `python3 tools/build_apr2023_b2.py` (template: y23-limit-cos/lesson.html; it also patches only the math1 part of assets/catalog.js).
- Same questions tagged for Apr 2022: Q2(a) (y23-asymptotes), Q3(a) (y23-subtangent-subnormal), Q3(b), Q4(a) (slope only asked), Q4(c).
- REMAINING: Apr 2023 Q5(c), Q6(a)(b)(c), Q7(a)(b) (6); Apr 2022: 16 (Q6(c) = Apr 2023 Q6(c), tag it); Oct 2022: 20; Nov 2021: 21.
- DOUBTS: Q3(c) function is marked 'scan unclear' (check hard copy). Q4(b) gives no money unit.
- KNOWN ISSUE (not changed): 11 older math1 lessons use topic names that are not in math1.topics, so they do not show in 'All topics'.
- Checked: headless Chromium, desktop 1280 and phone 390 width, no page errors. Real voice NOT RUN.

## Math-I Apr 2023 batch 3 (2026-12-22)
- DONE: Apr 2023 Q5(c), Q6(a)(b)(c), Q7(a)(b) = 6 lessons, `python3 tools/build_apr2023_b3.py` (reuses build_apr2023_b2.py). Q6(c) also tagged Apr 2022 Q6(c). Apr 2023 is now COMPLETE.
- REMAINING: Apr 2022: 15, Oct 2022: 20, Nov 2021: 21. Next: Oct 2022.
- Checked in headless Chromium (desktop + phone width), no page errors. Real voice NOT RUN.

## Math-I Oct 2022 batch 1 (2026-12-22)
- DONE: Oct 2022 Q1(a)(b)(c), Q2(a)(b)(c), Q3(b) = lessons/math1/z22-* (7), `python3 tools/build_oct2022_b1.py` (reuses build_apr2023_b2.py). Q3(a) already existed.
- REMAINING: Oct 2022: 13 (Q3(c), Q4-Q7), Apr 2022: 15, Nov 2021: 21.
- DOUBT: Q1(c) needs a > 0, c > 0 (not printed); assumed in the answer.
- KNOWN ISSUE (not changed): some older lesson titles contain HTML entities (e.g. y23-taylor-sinpix) that show as raw text in the dropdown / Next button.
- Checked in headless Chromium (desktop + phone width), no page errors. Real voice NOT RUN.

## Math-I Oct 2022 batch 2 (2026-12-22)
- DONE: Q3(c), Q4(a)(b)(c) = z22-euler-function, z22-evolute-parabola, z22-tin-can, z22-envelope-intercepts; `python3 tools/build_oct2022_b2.py`.
- REMAINING: Oct 2022: 9 (Q5-Q7), Apr 2022: 15, Nov 2021: 21. Total 45. Next: Q5(a)(b)(c).
- NOTE: envelope has no matching topic in math1.topics; filed under "Tangent & normal".
- Checked: headless Chromium 1280 and 390 width, no page errors, no sideways scroll. Voice NOT RUN.

## Math-I Oct 2022 batch 3 (2026-12-22)
- DONE: Q5(a)(b)(c), Q6(a) = z22-perpendicular-bisectors, z22-linear-independence-uvw, z22-sin-sum-vector, z22-box-product-cross; `python3 tools/build_oct2022_b3.py`.
- REMAINING: Oct 2022: 5 (Q6(b)(c), Q7), Apr 2022: 15, Nov 2021: 21. Total 41.
- Checked: headless Chromium 1280/390 load. Voice NOT RUN.

## Math-I Oct 2022 batch 4 (2026-12-22)
- DONE: Q6(b)(c), Q7(a)(b)(c) (5 z22 lessons), `python3 tools/build_oct2022_b4.py`. Oct 2022 is COMPLETE.
- DOUBTS: Q6(b) assumes the lines meet; Q7(a), Q7(c) check hard copy.
- REMAINING: Apr 2022: 15, Nov 2021: 21. Total 36.
- Checked: headless Chromium 1280/390 load. Voice NOT RUN.

## Math-I Apr 2022 batch 1 (2026-12-22)
- DONE: Q1(a)(b)(c), Q2(b)(c), Q3(c) = a22-* (6), `python3 tools/build_apr2022_b1.py`.
- REMAINING: Apr 2022: 9 (Q4(b), Q5, Q6(a)(b), Q7), Nov 2021: 21. Total 30.
- Checked: headless Chromium 1280/390 load. Voice NOT RUN.

## Math-I Apr 2022 batch 2 (2026-12-22)
- DONE: Q4(b), Q5(a)(b)(c), Q6(a)(b), Q7(a) = a22-* (7), `python3 tools/build_apr2022_b2.py`.
- REMAINING: Apr 2022: Q7(b)(c) (2), Nov 2021: 21. Total 23.
- Checked: headless Chromium 1280/390 load. Voice NOT RUN.

## Math-I Apr 2022 batch 3 + Nov 2021 batch 1 (2026-12-22)
- DONE: Apr 2022 Q7(b)(c) (Apr 2022 COMPLETE); Nov 2021 Q1(a)(b)(c), Q2(a)(b) = n21-*. Scripts: build_apr2022_b3.py, build_nov2021_b1.py.
- REMAINING: Nov 2021: 16 (Q2(c), Q3-Q7).
- Checked: headless Chromium 1280/390 load. Voice NOT RUN.

## Math-I Nov 2021 batch 2 (2026-12-22)
- DONE: Q2(c), Q3(a)(b)(c), Q4(a)(b)(c) = n21-* (7), `python3 tools/build_nov2021_b2.py`.
- DOUBT: Q2(c) scan unclear, check hard copy.
- REMAINING: Nov 2021: 9 (Q5-Q7).
- Checked: headless Chromium 1280/390 load. Voice NOT RUN.

## Math-I Nov 2021 batch 3 (2026-12-22)
- DONE: Q5, Q6, Q7 (9), `python3 tools/build_nov2021_b3.py`. Nov 2021, Apr 2022, Oct 2022 are COMPLETE (all 49 planned lessons).
- DOUBTS to check on hard copy: Oct 2022 Q7(a)(c), Nov 2021 Q2(c), Q6(c).
- Checked: headless Chromium 1280/390 load. Voice NOT RUN.

## BFM/SOM question cards (2026-12-22)
- DONE: printed question card added to BFM Oct 2025 and SOM Oct 2024 lessons, `python3 tools/add_fluid_som_cards.py`. Lesson answers not re-verified against the paper.
- NEW PAPERS received, no lessons yet: BFM Oct 2024, Apr 2024, Oct 2022.

## BFM Oct 2024 batch 1 (2026-12-22)
- DONE: Q1(b), Q3(b), Q4(b), Q5(b), Q6(c), Q7(b) = lessons/bfm/bf24-*; Q1(a), Q4(a) tagged on old lessons. `python3 tools/build_bfm2024_b1.py`.
- REMAINING: Q1(c), Q2(b) (figure unclear), Q2(a), Q3(a), Q5(a), Q6(a)(b), Q7(a); Apr 2024 (17), Oct 2022 (16).

### 14c. Symbol meanings under every formula (v7.1, 2026-12-20)
- Owner rule: a student must be able to read 'F = m a' and know what F, m and a are. Every formula now has a small legend under it ('F = force (N)  m = mass (kg)  a = acceleration (m/s2)'). A page button 'Symbol meanings: on/off' hides or shows them. Search also finds a formula by a word in the legend (for example 'acceleration').
- Source of the meanings: tools/sheets_data/sym/<subject id>.txt, one file per subject (63 files). Format, one per line:  `key = meaning (unit)`.  `a, b = meaning` defines two keys at once.  `@include other-name` inherits another file (used by elem-elec, e-energy, e-digital, e-station, m-thermo, m-fluid, ch-control).  `## Group title` starts a part that applies only to that formula group (the title must be the same as the group title in the data file); `## *` goes back to the subject level. IMPORTANT: put subject-level lines BEFORE the first '## ' line, or write '## *' first, because lines after a '## ' belong to that group.
- Engine: tools/symbols.py (read it first). It finds symbols in the formula text, skips units (kg/m3, 9.81 m/s2, 'in km/h'), skips English words and all-capital abbreviations of 3+ letters, splits glued products (nRT = n, R, T), gives V1, V2 ... the meaning of V plus 'value 1/2', handles dy, dx, dT, d(...) as small changes, 'e^' as Euler's number, and merges neighbours with the same meaning (P1, P2 = ...). Only symbols that are defined are shown.
- Build: `python3 tools/build_sheets.py` puts the legend into assets/sheets/<id>.js as the third item of each formula row. Check coverage with `python3 tools/sym_coverage.py [id ...]`: it prints symbols that still have no meaning (at v7.1: 0 missing in 2143 rows except prose).
- v7.2 (2026-12-22): merged into the latest website. All 'as stated' / 'read context' lines in tools/sheets_data/sym/ replaced by exact meanings, many per formula group ('## Group title'). In a dictionary, 'key = -' now means: show no legend for this key (tools/symbols.py). Checked in headless Chromium: 63 sheets load, no script errors; coverage 2143 of 2143 rows. Meanings were spot-checked on random rows only (about 250), so more wrong meanings may remain: the second sample still found several. Fix any reported one with a '## Group title' line, then run build_sheets.py. The abbreviation lists still have a few '(read the context)' entries (not touched).

- v7.3 (2026-12-22): every legend of mechanics, pmm, surveying, c-struct, c-rcc and c-geo read row by row and wrong meanings fixed. Still to review this way: the other 57 sheets (next: eng-econ, draw-civil, c-design, c-hydro, c-transport, c-water).

- v7.4 (2026-12-22): every legend of eng-econ, draw-civil, c-design, c-hydro, c-transport and c-water read row by row and wrong meanings fixed (12 of 63 sheets reviewed this way).

- v7.5 (2026-12-22): every legend of c-pcm, comp-fund, c-steel, c-rail, c-channel and c-soildyn read row by row and fixed (18 of 63 sheets reviewed this way). Load factors are written 1.0×W so that W is not read as watts.

- v7.6 (2026-12-22, owner request): in pdf.html a new question no longer starts on a new page; it continues on the same page after a double line. The question heading and printed question are kept together. Cover and contents stay on their own pages.

- v7.7 (2026-12-22): pdf.html prints parts that share one lesson together (all question cards, then the solution once).

- v7.8 (2026-12-22): pdf.html question box uses the exam card layout (part label left, marks at the right margin).

- v7.9 (2026-12-22): legends of c-waste, c-socio, c-prof, c-geology, m-auto and m-control read row by row and fixed (24 of 63 sheets reviewed this way; all Civil sheets done).

- v7.10 (2026-12-22): legends of m-design, m-fluid, m-heat, m-mfg, m-power and m-theory read row by row and fixed (30 of 63 sheets reviewed this way).

- v7.11 (2026-12-22): legends of m-thermo, m-refrig, m-tools, basic-elec, elem-elec and e-circuit read row by row and fixed (36 of 63 sheets reviewed this way).

- v7.12 (2026-12-22): legends of e-digital, e-energy, e-measure, e-network, e-protect and e-station read row by row and fixed (42 of 63 sheets reviewed this way).

- v7.13 (2026-12-22): legends of e-trans, e-analysis, e-bio, elem-electronics, ch-control and ch-kinetics read row by row and fixed (48 of 63 sheets reviewed this way).

- v7.14 (2026-12-23): legends of the last 15 sheets (chem, physics, math1, math2, bfm, thermal, som, engmat, database, dld, draw-meec, dsa, ind-admin, oop, spl) read and fixed. All 63 sheets have now been reviewed once, row by row.

- SOM questions (2026-12-23): printed Oct 2024 and Oct 2025 questions with drawn SVG figures are in assets/questions_som.js (tools/build_som_questions.py); shown on the subject page and in pdf.html. No question PDF is stored. Oct 2025 has no solutions yet. Doubt: Oct 2025 Q3 prints M0 = 15 kN/m (kept as printed; a moment should be kN-m). Lesson pages do not yet show these cards.

- Figures (2026-12-23): owner rejected scan crops; all SOM and Fluid figures are drawn SVG (tools/bfm_figs.py, tools/build_som_questions.py). Doubt: Fluid Oct 2025 Q1(c) weight exponent is unclear in the scan (drawn as 16x10^3 kg). BFM Oct 2025 (paper id 2026) and Oct 2024 question text is in assets/questions_bfm.js. Doubt: Oct 2024 Q6(c) prints 'outlet section is 1.6 m below the center of the outlet section' (should say inlet). Oct 2025 Q1(c) figure units look like m (110 m dia, 100 m); kept as scanned.

- Fluid questions added for Apr 2024, Oct 2023, Apr 2023 (with drawn figures). Pending: Oct 2022, Apr 2022, Nov 2021, Oct 2019 (last two scans are incomplete or poor). Kept as printed: Apr 2024 Q1(b) 'rmp' (rpm).

## BFM Oct 2024 batch 2 (2026-12-23)
- DONE: Q2(a), Q3(a), Q5(a), Q6(a), Q6(b), Q7(a) = lessons/bfm/bf24-*; `python3 tools/build_bfm2024_b2.py`. Back link of all bf24 lessons now goes to Fluid Mechanics.
- WAITING for a clear photo from the owner: Q1(c) (value of H not readable/missing) and Q2(b) (meaning of the 1.2 m dimension unclear).
- REMAINING after that: Apr 2024 (17), Oct 2023 (16), Apr 2023 (16). Checked: headless Chromium 1280/390. Voice NOT RUN.

## BFM Apr 2024 batch 1 (2026-12-23)
- DONE: Q1(a)(b)(c), Q2(a), Q3(a)(b), Q4(a)(b) = lessons/bfm/bfa24-*; Q2(b) tagged on pump-jet-power. `python3 tools/build_bfm_apr2024_b1.py`.
- ASSUMED, to confirm: Q3(a) P is perpendicular to the 5 m arm; Q3(b) central opening vented, no spill.
- NEXT: Apr 2024 batch 2 = Q5(a)(b), Q6(a)(b)(c), Q7(a)(b)(c). Still waiting: Oct 2024 Q1(c), Q2(b) photos. Voice NOT RUN.

## BFM Apr 2024 batch 2 (2026-12-23)
- DONE: Q5(a)(b), Q6(b)(c), Q7(a)(b)(c) = lessons/bfm/bfa24-*; Q6(a) tagged on bf24-dimensional-benefits. `python3 tools/build_bfm_apr2024_b2.py`. Apr 2024 is COMPLETE.
- ASSUMED: Q5(b) 15 m is z1 - z2, pipe roughness 0.15 mm; Q6(c) air 1.2 and water 1000 kg/m3.
- NEXT: Oct 2023 (16), Apr 2023 (16). Still waiting: Oct 2024 Q1(c), Q2(b) photos. Voice NOT RUN.

## BFM Oct 2023 batch 1 (2026-12-23)
- DONE: Q1(a)(b)(c), Q2(a), Q3(a)(b), Q4(a)(b) = lessons/bfm/bfo23-*. `python3 tools/build_bfm_oct2023_b1.py`.
- ASSUMED: Q4(b) zero pressure at the midpoint of the horizontal tube and at A. Q2(b) waits (same unclear figure as Oct 2024 Q2(b)).
- NEXT: Oct 2023 batch 2 = Q5(a)(b)(c), Q6(a)(b), Q7(a)(b) (5(b), 5(c), 7(b) repeat old lessons). Then Apr 2023. Voice NOT RUN.

## BFM Oct 2023 batch 2 (2026-12-23)
- DONE: Q5(a), Q6(b), Q7(a) = lessons/bfm/bfo23-*; tags: Q5(b) pitot-static-tube, Q5(c) orifice-coefficient, Q7(b) bf24-cd-nozzle. `python3 tools/build_bfm_oct2023_b2.py`.
- ASSUMED: Q6(b) net head 25-13 = 12 m, roughness 0.046 mm.
- Q6(a) = bfo23-pump-pi. Oct 2023 is COMPLETE except Q2(b). NEXT: Apr 2023 (16). Voice NOT RUN.

## BFM Apr 2023 batch 1 (2026-12-23)
- DONE: Q1(a)(b)(c), Q2(b), Q3(b), Q4(b) = lessons/bfm/bfs23-*; tags Q2(a) bfo23-inclined-surface, Q3(a) bf24-metacentre, Q4(a) rotating-fluid-paraboloid. `python3 tools/build_bfm_apr2023_b1.py`.
- Fixed broken question text of Apr 2023 Q4(a) (tools/build_bfm_questions.py); wording to be checked with the paper.
- ASSUMED: Q1(b) liquid B surfaces at 3.4 and 3.0 (figure unclear).
- NEXT: Apr 2023 batch 2 = Q5-Q7 (7). Voice NOT RUN.

## BFM older papers (2026-12-23, chat)
- Added question cards with drawn figures: Oct 2022, Apr 2022, Nov 2021, Oct 2019 (Q1-Q3 only; page 2 not supplied). No lessons yet. Nov 2021 and Oct 2019 scans are poor: check numbers and figures.

## BFM Oct 2022 batch 1 (2026-12-23, chat)
- DONE: Q1(b)(c), Q2(b), Q3(a)(b) = lessons/bfm/bfz22-* (`python3 tools/build_bfm_oct2022_b1.py`). Tagged Oct 2022 Q1(a), Q2(a), Q4(a), Q5(a)(b) and Apr 2022 Q6(a) to existing lessons.
- ASSUMED: Q2(b) point 2 is a total head tube (as drawn); roots V1 = 1.29 or 16.5 m/s, 1.29 taken. Voice NOT RUN.
- NEXT: Oct 2022 Q4(b), Q5(c), Q6(a)(b), Q7(a)(b); then Apr 2022, Nov 2021, Oct 2019.

## BFM Oct 2022 batch 2 (2026-12-23, chat)
- DONE: Q4(b), Q5(c), Q6(a)(b), Q7(a)(b) (`python3 tools/build_bfm_oct2022_b2.py`). Oct 2022 is complete. Voice NOT RUN.
- ASSUMED: Q4(b) exits 2 and 3 are free jets (p = 0).
- NEXT: Apr 2022, then Nov 2021, Oct 2019.

## BFM Apr 2022 batch 1 (2026-12-23, chat)
- DONE: all numerical parts + Q2(a), Q4(b) = lessons/bfm/bfy22-* (12, `python3 tools/build_bfm_apr2022_b1.py`). Voice NOT RUN.
- ASSUMED: Q4(a) 1.2 m = piezometric head difference; Q5(b) 2400 kPa gauge, ε = 0.15 mm; Q6(b) ρ_air 1.2.
- NEXT: Apr 2022 Q3(a), Q5(a), Q7(a) (theory), then Nov 2021, Oct 2019.
