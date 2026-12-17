# Extraction prompt (v0.1)

Used to turn each interview transcript into tagged, evidence-linked fields. In v0.1 the extraction was run with an LLM using this prompt and then checked by hand.

---

You are extracting facts from one field interview about energy access.

Rules:

1. Extract only what the speaker actually says. Do not infer, average, or correct.
2. For every value, copy the **exact sentence fragment** it comes from into `quote`. The quote must appear word for word in the transcript.
3. If the speaker gives a range or a condition ("five hours, when it works"), keep the condition in `display`.
4. If the speaker reports what records or other people say, keep that in `display` (for example "12 (official records)"), because it is a different kind of claim from lived experience.
5. If a field is not mentioned, leave it out. Never fill a gap.
6. Rate `confidence` as high (stated directly), medium (estimated or second-hand), or low (speaker is unsure).
7. If disability is mentioned, record whether it is first-hand or secondhand.

Fields:

| Field | Type | Meaning |
|---|---|---|
| `hours` | number | Hours of power per day |
| `access_share` | number (%) | Share of households with power |
| `delivery_year` | number | Year power was first delivered |
| `source` | text | Main power source: grid, generator, solar, other |
| `grid` | text | Grid connection in practice |
| `disability` | text | Whether and how disability is mentioned |

Output JSON:

```json
[
  { "field": "hours", "value": 3, "display": "3", "quote": "for about three hours in the evening", "confidence": "high" }
]
```

---

## Validation

`build.py` and the test script check that every `quote` appears exactly in its transcript and that no two quotes overlap.
