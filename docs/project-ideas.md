# Next project ideas

Backlog of video ideas. The project catalogue (`out/catalogue.html`, tab "Ideas") reads this file and shows it as an editable sheet. Add, edit or delete ideas there, then use "Download .md" and save the file over this one (or edit it here), and rebuild with `python3 scripts/build-catalogue.py`.

Format: one `## <category id>` heading per category (ids are in `specs/categories.json`), then one bullet per idea: `- **Title** — one-line pitch (also: id, id) [length]`. `(also: ...)` is optional and lists secondary categories. `[length]` is required and is one of the video types in `specs/video-types.json`: `short` (short-form micro explainer, 20-60 s), `mid` (mid-form focused explainer, 60-180 s) or `long` (long-form documentary or deep dive, 5-12 min), each with a 15 s margin. The pre-2.0 tags `reel`, `long-reel` and `youtube` are still read. Every idea needs research before it is briefed.

The `fitness` section (Sinew) was built from a study of foreign reference videos' titles, thumbnails and hooks plus running and muscle-growth trend research: see `docs/fitness-ideas-research.md`. Its titles are working hooks, to be re-chosen after the evidence draft; "Angle from" names the structure borrowed, never a title or script to copy.

## technology
- **What happens when you type a URL** — Follow one DNS lookup from the browser to the root servers and back, and show why it takes tens of milliseconds. [mid]
- **The padlock handshake** — How TLS lets two strangers agree on a secret in the open. Pairs with the Raft and B-tree explainers as an "internals" run. [mid]
- **Consistent hashing** — Why adding one server should not reshuffle every key, shown as a ring that only moves a little. [short]

## finance
- **How a bank run works** — Why a healthy bank can fail in days once enough people want their money at once. The 2023 Silicon Valley Bank run is the worked example. (also: news) [mid]
- **The rule of 72** — Compound interest as a doubling clock, with three rates side by side. [short]
- **Why most stock pickers lose to an index** — Fees, averages and the arithmetic of beating the market, with the numbers sourced. [mid]

## science
- **Why the sky is blue and sunsets are red** — Rayleigh scattering as light travelling through more or less air. [short]
- **Why ice floats** — The hydrogen-bond lattice that makes frozen water less dense, and what that means for lakes in winter. [short]
- **How a vaccine teaches the immune system** — The first exposure, the memory cells and the second exposure, with no jargon. [mid]

## history
- **The Broad Street pump** — John Snow's 1854 cholera map and the argument that water, not "bad air", carried the disease. (also: science) [mid]
- **The Salt March, 1930** — Twenty-four days on foot to a pinch of salt, and why a tax became a turning point. [long]
- **What we actually know about the Library of Alexandria** — Separating the record from the legend. [long]

## mathematics
- **The birthday paradox** — Why 23 people give better than even odds of a shared birthday. [short]
- **Why 0.999… equals 1** — Three short arguments, from fractions, from limits and from the number line. [mid]
- **Fourier series: drawing with circles** — Stacked rotating circles trace any closed curve. Visual-first, little narration. [mid]
- **Why tit for tat won: Axelrod's tournaments** — Part 2 of the game-theory-trust reel: play the prisoner's dilemma again and again, and the simplest entry, start nice then copy, won Axelrod's 1980 tournament and the second one. Needs research on how matches were scored, how many rounds each pairing played, who the rivals were, and why tit for tat came first while never beating its partner in a single pairing. [mid]

## news
- **How a power grid blackout cascades** — Why one failure spreads and what grid operators do to stop it. Needs a recent, well-sourced event to anchor it. (also: technology) [mid]
- **Undersea cables and the internet** — Most international traffic crosses the sea floor, so a cut changes what loads. Natural follow-up to the Korea, cloud and fridge films. (also: technology) [mid]

## fitness
- **The lifting that makes you a faster runner** — Runner's strength: three reviews agree that heavy resistance work (roughly 70-90% of 1RM, 2-3 sessions a week, 10+ weeks) improves running economy. Open on one stride as a single-leg hop, end on a two-day plan. Thumb: "LIFT → RUN", barbell ghost over a mid-stride Tibi. Kit: jog, split-squat, romanian-deadlift, calf-raise. About 8 min. (also: science) [long]
- **Running is a one-leg hop. Train it like one.** — Runner's strength: why split squats, step-ups and single-leg hinges match the job better than a leg press. Matched-phase split screen of a jog stride beside a split squat. Thumb: "ONE LEG", one leg lit, the other ghosted. Kit: jog, split-squat. About 2.5 min. [mid]
- **A two-day lifting plan for runners. Or skip it.** — Runner's strength: a minimal weekly template (squat pattern, hinge, single leg, calf, trunk), 30 minutes, placed away from key runs, with a number to hit before moving up each stage. Thumb: "2 DAYS", a week strip with two dumbbell ticks. Angle from foreign reference videos' "Start with this calisthenics workout. Or don't." About 8 min. [long]
- **The slow fix for sore Achilles and calves** — Runner's strength: heavy slow resistance and isometric holds against eccentric-only work. What the trials show and what they do not (prevention evidence is thin, and the film must say so). A 12-week ladder with a pain rule, no diagnosis. Thumb: "SLOW FIX", an Achilles drawn as a cable with one frayed strand. Kit: calf-raise, seated-calf-raise. Angle from foreign reference videos' "The boring fix that rebuilds tendons". About 8 min. (also: science) [long]
- **Can you lift and run in the same week?** — Runner's strength: the interference effect. Reviews find that running, not cycling, blunts strength and size gains, with the clearest interference in trained people and in same-session work. Tests the popular "six hours apart" rule, which has no peer-reviewed support in what was found so far. Thumb: "RUN vs LIFT", a tug of war. About 3 min. (also: science) [mid]
- **Do jumps make you a better runner?** — Runner's strength: plyometrics against heavy lifting. A 2023 meta-analysis found jumps helped economy at speeds up to about 12 km/h while heavy loads helped more at higher speeds. The tendon shown as a spring. Thumb: "POGO", Tibi on a coil. About 2.5 min. (also: science) [mid]
- **Why your legs got stronger but your pace did not** — Runner's strength: gym strength does not transfer by magic. Specificity, speed of force and where the gains actually show up. Needs research on transfer. Angle from foreign reference videos' blog "Why your muscles grow but your strength doesn't". Thumb: "NO TRANSFER", a strong leg that does not reach the ground. About 2.5 min. [mid]
- **If you only lift once a week as a runner** — Runner's strength: one session, one hinge, one single-leg move, one calf move, and why that order. Thumb: "ONLY 1", a single dumbbell. Kit: romanian-deadlift, split-squat, calf-raise. About 45 s. [short]
- **How many one-leg calf raises is enough?** — Runner's strength: a 60-second self-test and a standard to beat. Needs published norms; do not invent a number. Thumb: "TEST IT", a calf with a rep counter. Kit: calf-raise. About 45 s. [short]
- **Sore does not mean it worked** — Muscle: why soreness is a poor progress signal, and the other ways to make a lift harder than one more rep (load, range, tempo, rest, sets, frequency). Thumb: "SORE ≠ GROWN", a crossed-out ouch on an arm. Angle from foreign reference videos' "Being wrecked doesn't mean you're getting stronger". About 8 min. [long]
- **Three ways your sets do not count** — Muscle: proximity to failure, junk volume and short rests. A meta-regression found training at or near failure improved growth; shown with a rep counter and a reps-in-reserve dial. Thumb: "NOT COUNTED", a counter stuck at zero. Angle from foreign reference videos' "If you train like this, you won't grow muscle". About 8 min. (also: science) [long]
- **Two dumbbells, no gym, real muscle** — Muscle: a push, pull and squat ladder with a number to hit at each rung, and what the load-and-failure research says about light against heavy. Angle from foreign reference videos' most-viewed recent upload, "Try this at home and tell me you still need a gym" (about 620k views). Thumb: "2 DUMBBELLS", a pair beside a greyed-out rack. Kit: dumbbell-bench-press, one-arm-row, split-squat. About 8 min. (also: science) [long]
- **What happens to your body in your first 6 weeks of lifting** — Muscle: five systems on five clocks (nerves, strength, muscle, tendon, bone), why week two feels flat, and which signal to trust. Angle from foreign reference videos' "first 6 weeks of exercise" (about 187k views). Thumb: "WEEK 2", a flat line under a rising nerve curve. About 8 min. (also: science) [long]
- **Do partial reps past failure build muscle?** — Muscle: a 2026 ten-week calf-raise study (16 untrained men) found equal growth, about 8% each, from full-range sets and from sets with partials past failure. Reviews keep full range as the default and lengthened partials as a targeted tool. Thumb: "HALF REPS?", a calf split in two. Kit: calf-raise. About 2.5 min. (also: science) [mid]
- **How many sets per muscle per week?** — Muscle: more weekly sets tend to mean more growth, with diminishing returns. A muscle fills as 5, 10 then 20 sets pass. Some key papers are preprints, so the dossier must grade them. Thumb: "HOW MANY?", a curve flattening. About 3 min. (also: science) [mid]
- **Is a chin-up just a heavy curl?** — Muscle: what the biceps do in a chin-up against a curl, across grips. Needs primary EMG evidence before any claim. Angle from foreign reference videos' "The heaviest dumbbell you'll ever curl is you" (about 59k views). Thumb: "HEAVY CURL", a dumbbell beside a bar hang. Kit: pull-up, dumbbell-curl, incline-curl. About 2.5 min. [mid]
- **How much protein, in actual food?** — Muscle: the roughly 1.6 g per kg a day plateau in the meta-analyses, turned into one real day of meals for a 70 kg person. Thumb: "1.6", a huge number on a plate. About 2.5 min. (also: science) [mid]
- **Creatine, without the hype** — Muscle: what a daily dose does for strength and size, who it helps (including runners) and what is myth. Needs research. Thumb: "WORTH IT?", a scoop. About 45 s. [short]
- **Does muscle memory exist?** — Muscle: how fast size comes back after a layoff, and why. The human evidence is debated, so grade it. Thumb: "IT REMEMBERS", an arm with a ghost of its old size. About 45 s. [short]
- **What a bad week of sleep costs your gains** — Muscle: what the sleep-restriction studies show for strength, recovery and appetite. Needs research. Thumb: "3 AM", a clock beside a flat bicep. About 45 s. [short]
- **Run slower to run faster? Zone 2, sub-threshold and the Norwegian hype** — Run faster: Zone 2 went mainstream, then drew pushback. Norwegian singles (sub-threshold running) is the new craze, and most of its evidence is coaching blogs and anecdote, so the film grades each claim. Thumb: "TOO SLOW?", a heart-rate dial at easy pace. About 9 min. (also: science) [long]
- **It looks like an easy jog. Your aerobic engine disagrees.** — Run faster: the talk test and what conversational pace actually trains. Angle from foreign reference videos' "It looks like a push-up. Your hips disagree." Thumb: "TALK TEST", a speech bubble on a runner. Kit: jog. About 45 s. [short]
- **The 80/20 rule in plain numbers** — Run faster: a randomised trial of 30 recreational runners saw 5% against 3.6% 10K gains for polarised against moderate-intensity training. Small sample, so show the arithmetic and the doubt. Thumb: "80/20", a pie of easy and hard. About 2.5 min. (also: science) [mid]
- **Just run slower and stop overthinking pace** — Run faster: the beginner pace trap and one rule, finish able to talk. Angle from foreign reference videos' "Just squat and stop overthinking". Thumb: "SLOWER", a snail-pace pace chart. Kit: jog, walk. About 45 s. [short]
- **VO2 max or lactate threshold: which one sets your pace?** — Run faster: two numbers, one picture each, and which to train when. Thumb: "WHICH ONE?", two gauges. About 3 min. (also: science) [mid]
- **Strides: the 20-second habit** — Run faster: short fast reps after an easy run, what they train and how to start. Thumb: "20 SEC", a stopwatch. Kit: sprint. About 45 s. [short]
- **Hill sprints in eight seconds** — Run faster: why very short, very hard climbs build speed with little mileage. Needs research. Thumb: "8 SEC", a hill and a stopwatch. Kit: sprint. About 45 s. [short]
- **Is 180 steps a minute a myth?** — Run faster: where the cadence target came from, what preferred cadence does, and when changing it helps. Needs research. Thumb: "180?", a metronome. Kit: jog. About 45 s. [short]
- **Super shoes: how much faster, really?** — Run faster: foam, plate and the size of the effect, against what runners actually wear (Strava's most-used shoe in 2025 was the ASICS Novablast, not a racing shoe). Thumb: "THE SHOE", a shoe cut open. About 2.5 min. [mid]
- **Why you are out of breath in the first mile** — Run faster: warm-up, going out too fast and what is happening in the lungs and legs. Needs research. Thumb: "MILE 1", a gasping lung gauge. About 45 s. [short]
- **What happens to your body in your first 6 weeks of running** — Run longer: aerobic gains arrive fast, tendons and bone more slowly, the shin-splint window, and run-walk as a bridge. Angle from foreign reference videos' "first 6 weeks of exercise". Thumb: "WEEK 3", a lung bar racing ahead of a bone bar. Kit: jog, walk. About 8 min. (also: science) [long]
- **How to run your first 10K without stopping** — Run longer: a run-walk progression with a number to hit before each step up, for the beginner pulled in by run clubs and a race date. Thumb: "0 → 10K", a route line. Kit: walk, jog. About 8 min. [long]
- **Eating on the run: how many grams of carbs?** — Run longer: 60, 90 and 120 g an hour. One study cut gut discomfort 44% with ten days of practice, and the 120 g figure is lab data with race benefit unproven. Thumb: "GUT TRAINING", a stomach as a gauge. About 3 min. (also: science) [mid]
- **The wall is a fuel gauge** — Run longer: glycogen, pacing and fuelling told as one marathon in chapters. Needs research and a sourced timeline. Thumb: "THE WALL", a fuel gauge at E. Kit: jog. About 10 min. (also: science) [long]
- **Side stitches: what we know and what we do not** — Run longer: the leading explanations, how weak the evidence is, and what runners try. Needs research. Thumb: "STITCH?", a rib-cage cutaway. About 45 s. [short]
- **The 10-minute block after every run** — Recovery: a minimum-dose strength finisher, and what a short daily dose can and cannot do. Angle from foreign reference videos' blog "Why 9 minutes is enough to build real strength". Thumb: "10 MIN", a timer. Kit: calf-raise, plank. About 2.5 min. [mid]
- **Three boring exercises, 30 days, runners only** — Recovery: a 30-day challenge (calf raise, split squat, side plank) with a single-leg test before and after. Angle from foreign reference videos' "I dare you to do these 3 boring exercises for 30 days" (about 318k views). Thumb: "BORING", a yawn beside a strong leg. Kit: calf-raise, split-squat, plank. About 3 min. [mid]
- **Rest days: what gets repaired, and when** — Recovery: a 24, 48 and 72 hour timeline for muscle, tendon and energy stores. Needs research. Thumb: "DAY 2", a calendar. About 45 s. [short]
- **Should you stretch before you run?** — Recovery: what static stretching does to the next effort and what a dynamic warm-up does instead. Needs research. Thumb: "STRETCH?", a crossed-out hamstring pull. About 45 s. [short]
- **Is walking enough?** — Recovery: Strava's 2025 report put walking second to running as the most-recorded activity. What a daily walk buys, and what it does not. Thumb: "JUST WALK?", a pace dial. Kit: walk. About 45 s. [short]
- **Coming back after a month off** — Recovery: what you lose, how fast it returns and a ramp that does not hurt, for runners and lifters. Needs research. Thumb: "WEEK 1", a restart arrow. About 3 min. (also: science) [mid]
- **Hybrid training for beginners: Hyrox without wrecking your legs** — Runner's strength: run clubs and Hyrox are driving a new crowd to lift and run in the same week. Ties to the interference-effect film; evidence specific to Hyrox is thin. Thumb: "HYBRID", a sled and a shoe. About 3 min. [mid]

## mythology
- **The race to the end of a pillar of fire** — Brahma and Vishnu race up and down an endless column of fire; one lies, a ketaki flower backs him up, and Shiva steps out of the pillar. Why the ketaki is kept out of Shiva worship. Shiva Purana (Vidyeshvara Samhita) and Linga Purana; Mahagatha tale 11, index in docs/sources/mahagatha/. [short]
- **Why the moon waxes and wanes** — Chandra favours Rohini over her twenty-six sisters, their father Daksha curses him to fade, and Shiva turns the curse into a monthly cycle at Somnath. Shiva Purana and Skanda Purana (Prabhasa Khanda); Mahagatha tale 19. [short]
- **The day Vishnu lost his head** — The gods send termites to gnaw the bowstring of the sleeping Vishnu; it snaps and beheads him, and he returns as horse-headed Hayagriva. Devi Bhagavata Purana, Book 1; Mahagatha tale 53. [short]
- **Why we blink** — King Nimi and sage Vashishtha curse each other out of their bodies; offered his body back, Nimi chooses to live in the eyelids of every creature. Bhagavata and Vishnu Puranas; Mahagatha tale 69. [short]
- **The mountain that is still waiting** — The Vindhya grows until it blocks the sun; Agastya asks it to bow until he returns from the south, and never comes back. Devi Bhagavata Purana, Book 10; Mahagatha tale 76. [short]

## storytelling
- **The Voyager Golden Record** — What was put on a record meant for someone else, and who chose it. (also: science) [long]
- **One raindrop, one monsoon** — A narrative-first journey from sea to cloud to a street in July. Mood over explanation. [mid]
- **The tea stall at 1 a.m.** — A quiet portrait piece built around one scene and one sound bed. Builds on the masala-chai look. [short]
