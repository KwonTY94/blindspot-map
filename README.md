# Blindspot Map — v0.1 proof of concept

**Satellites see from above. Interviews hear from the ground. This engine turns interviews into data, sets them beside the satellite reading, and keeps every disagreement visible.**

Live demo: `https://kwonty94.github.io/blindspot-map/`

![Blindspot Map screenshot](screenshot.png)

> Prepared as a proof of concept for a Mozilla Foundation Fellowship 2027 Letter of Intent (Track I, host: LAS Art Foundation).

## The problem

Satellites increasingly decide where energy, climate and aid money goes, especially in places with little other data. But a reading from above is not the same as life on the ground, and the people who could explain the difference are rarely asked in a form that can sit on a map.

When standard AI tools summarise conflicting interviews, they smooth the disagreements away. This project does the opposite: an **anti-summary**.

## How it works

```
interview transcript ──► extraction (LLM + exact evidence quote) ──► tagged numbers and facts
                                                                         │
satellite layer ──► what the reading implies ────────────────────────────┤
                                                                         ▼
                                    conflicts, agreements, and blind spots on a shared map
```

1. **From interviews to data (qualitative → quantitative).** Each transcript is read by an LLM that extracts fields such as hours of power per day or share of households with power. Every value is linked to the exact sentence it came from, and tagged with a confidence level.
2. **From satellite to a claim (quantitative → qualitative).** Each satellite reading is turned into a plain statement of what it implies ("bright night lights are normally read as reliable grid supply"), with a *data passport* listing what the sensor cannot see.
3. **Comparison without averaging.** The engine compares interviews with the satellite and with each other. Conflicts are kept side by side with their evidence. Agreements are recorded too.
4. **Who was not heard.** The engine checks who was interviewed. In this demo, no site has an interview with a person with a disability, and the map marks that as a blind spot.

## What the demo shows

| View | What you see |
|---|---|
| **1. From above** | Satellite readings and data passports |
| **2. From interviews** | 14 transcripts with highlighted evidence, and the table of extracted values |
| **3. Conflicts** | Satellite vs interviews, and interview vs interview, computed live |
| **4. Blind spots** | Places with no interviews, and sites where no person with a disability was heard |

Four real, well-known cases:

- **Niger Delta, Nigeria**: very bright at night, largely from gas flaring. Residents report 3 to 5 hours of generator power; official records say 12 hours of grid supply. The official figure matches the satellite; the residents do not.
- **Rural western Kenya**: dark at night. A farmer reports 5 to 6 hours a day from a solar home system; a teacher estimates 7 in 10 households have solar; the local register, which counts only grid connections, says 1 in 10.
- **Lake Turkana wind farm, Kenya**: turbines visible as complete in 2017; interviews place first power delivery in 2018, when the transmission line was finished. A shopkeeper nearby still runs on diesel; the engine marks this as a difference of scope (national vs local), not a contradiction.
- **Lake Kariba, Zambia and Zimbabwe**: a visibly low reservoir in 2024; interviews report 4 to 6 hours of power a day. Satellite and voices agree.

## Use case: monitoring a forest restoration project (Timor-Leste)

`timor-leste.html` applies the same engine to a real, publicly tendered project: KOICA's *Forest Restoration and Sustainable Forest Management Capacity Development in Timor-Leste* (2026 to 2033, about US$6 million). Its project management consultant must run baseline, midline and endline surveys, monitor with GIS and drones, and report performance. That is exactly the work this tool supports.

![Timor-Leste use case](screenshot-timor.png)

The four sites and targets come from the public tender: a national nursery at Aiteas (target about 40,000 seedlings a year), community-led restoration at Sau (100 ha), and dry-land restoration at Ma'abat (100 ha) and Caibada Makasa'e (50 ha). **The satellite readings, the ten interviews and all numbers are synthetic**, imagined for a midline round in 2028.

What the engine surfaces:

| Site | From above | From interviews | What it means |
|---|---|---|---|
| Sau | Greener since baseline, read as about 80% survival | A woman farmer says half survive; the implementing partner says 82%, from roadside sample plots | Greener is not more trees; the survival count may be biased toward easy plots |
| Ma'abat | No change, read as failure | A forest guard counts 6 in 10 seedlings alive, knee-high | Too small to see at 10 m; plus a species mismatch (timber vs fruit and fodder) |
| Caibada Makasa'e | Burn scar of about 12 ha | Guard says 10 ha from field clearing; farmer says 25 ha from pasture burning | The satellite sees the fire, not its cause |
| Aiteas | Nursery built and operating | Manager reports 40,000 seedlings; villages received 12,000 | Agreement on output; distribution is a separate indicator |

And who was not heard: **no herders** at the two dry-land sites, although grazing and pasture fires are named drivers of degradation, and **no persons with disabilities** anywhere, although the tender's human rights pledge names them among the groups to protect.

A fifth view, **Project indicators**, arranges the same evidence the way a project management team reports it: one row per indicator, satellite and interviews side by side, with a status the team can act on.

## Data in this demo

Places and public facts are real and summarised. **All 14 interviews are synthetic**, written to illustrate the method. No real person is quoted.

## Repository

| Path | Contents |
|---|---|
| `index.html` | Main demo: four well-known cases in Africa |
| `timor-leste.html` | Use case: forest restoration monitoring in Timor-Leste |
| `data/timor-leste.json` | Data for the Timor-Leste use case |
| `data/demo-data.json` | Sites, satellite readings, transcripts, and extracted fields |
| `src/template.html` | Page template and the comparison engine (JavaScript) |
| `prompts/extraction-prompt.md` | The prompt used to extract fields from transcripts |
| `build.py` | Builds `index.html` and verifies every quote against its transcript |

## Data schema (one interview)

```json
{
  "id": "N1",
  "who": "Resident",
  "profile": { "gender": "woman", "age": "40s", "disability": "no" },
  "text": "... My husband runs a small generator for about three hours in the evening ...",
  "extracted": [
    { "field": "hours", "value": 3, "display": "3",
      "quote": "for about three hours in the evening", "confidence": "high" }
  ]
}
```

## Roadmap (fellowship year)

1. Co-design the open data format with LAS, artists, and researchers.
2. Replace pre-computed extraction with a Python pipeline that runs on open models, including locally, so sensitive testimony never has to leave the field team.
3. Pull satellite layers (VIIRS, Sentinel-2) automatically instead of by hand.
4. Pilot with real, consented interviews, including persons with disabilities.
5. Add a QGIS plugin and an MCP connector so practitioners can use the same data from desktop GIS or AI assistants.

## Run it

`index.html` is self-contained. Open it in a browser, or publish with GitHub Pages: **Settings → Pages → Deploy from branch → main / root**.

To edit data, change the files in `data/` and run `python3 build.py`, which rebuilds both pages and checks every quote.

To enable contributions, set `REPO` at the top of the script in `src/template.html` (and rebuild), for example `"username/blindspot-map"`.

## License

Code: MIT. Text and data: CC BY 4.0.
