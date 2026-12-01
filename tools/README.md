# How the atlas, journeys and index are built

The pages in the site root are generated. Change the lists here, rebuild, check, then push.

## What lives where

- `city3/`: the 3D atlas and its journeys
  - `spec_agentic.py`, `spec_app.py`: buildings, floors, rooms of the agentic and app cities
  - `spec_all.py`: city 1 additions: cloud, languages, frameworks, models, Delivery, cost, ITSM
  - `extra.py`: the rooms added on 30 Nov: every executing index option, Network building, API design, data patterns, testing, LLMOps, FinOps
  - `learn_agentic.py`, `learn_app.py`: when / why / without per room, and the play walk
  - `examples.py`: the ✓ and ✗ example per room, from the Everything On story
  - `questions.py`: interview questions mapped to rooms
  - `cities.py`: builds the 5 atlas pages and runs the one-home checks
  - `city.js`, `city.html`: the 3D engine and page template
- `viz/`: the index tables 0 to 7 and the glossary (`t0.py` to `t9.py`; `generic.py` removes the RCA worked example)
- `atlas/pkg/`: three.js r147 and OrbitControls, inlined into each atlas page
- `towers/data.json`: index rows used by `city3/blueprint3.py`

## Build order

```
cd tools/city3 && python3 cities.py /home/claude/jackofall        # 5 atlas pages
cd ../viz && for f in t0 t1 t2 t2b t3 t4 t5 t6 t7 t9; do python3 $f.py; done   # index tables (SVG)
cd .. && python3 splice.py                                         # tables into index.html
python3 roomcat.py                                                 # "Atlas catalogue: every room" section
python3 qa.py                                                     # qa.html: one lesson per agentic step, questions, interview questions by category
python3 headtags.py                                                # page head tags
python3 wfcheck.py                                                 # 26 checks
node site.js                                                       # every page loads on phone and desktop
node mem.js                                                        # texture memory, iPhone and Mac
```

Then update the `?v=` numbers on the atlas links in index.html, start.html and story.html, so phones load the new version.

## Adding an interview question

Add an entry to `IQ` in `qa.py`: the step it belongs to (its category), the question, the question in simple words, the concepts it tests, the answer points and the source. Rebuild with `python3 qa.py`.

## Notes

- Paths are written for `/home/claude/jackofall` and `/home/claude/out/v2`; change them if you build elsewhere.
- What is still missing is listed in `notes/atlas-gaps.md`.
