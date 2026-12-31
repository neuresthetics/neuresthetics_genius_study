---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 5
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, stage 3 batch Y)"
  model_used: "Grok Bot executor agent; web search plus direct reads of the cited pages"
  collected_on: 2026-10-19
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Bowdoin Yinqueshan note on chapter 1. The Han slips keep the received definition of Heaven as yin and yang, cold and heat, and the order of the seasons, and add that going with it or against it is military victory. That definition treats Heaven as weather and seasons. The slips are a Han witness to the treatise, not a statement by a historical Sun Wu. P42 still keeps the text as context only. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-07, by: "Grok Bot", summary: "Schema 1.4: contribution.primary_domain, contribution.era_bucket, and religion_conformity filled from the unmerged drafts (#6, #7, #8). Lane A labels only. LIO scores unchanged."}
    - {date: 2026-10-24, by: "Grok Bot", summary: "Deepen pass D1 (queue #131, F4 rank 133). Hunt for own-voice attribution: Lorge 2022 conclusion reaffirmed (many hands; fictional Master Sun); Boorman 2024 (Cambridge) adopts accretionist model — text developed over an extended period with no single author (S6 abstract); Wikipedia EN Sun Tzu (S5) + Art of War authorship section cite Mair (Shiji biography 'essentially fictional'), Song-era doubts, Yinqueshan slips as Han witness not Spring-and-Autumn authorship proof. No SEP/IEP entry reconstructing a personal LIO for historical Sun Wu. P42 stands: Art of War remains context only. P49 considered and not stretched (no dual scholarly reconstruction of personal A/B). P47 source_quality on S1–S6. P50 dual bio: Britannica (S1) + Wikipedia EN (S5) — traditional 544–496 BCE / Qi / Gusu left UNKNOWN (P39; contested). primary/A UNKNOWN; B/D BELOW leads held; mid UNKNOWN; not plotted. No fallacy_catalog; no figures/. Draft, not reviewed."}
    - {date: 2026-10-19, by: "Grok Bot", summary: "Audit fixes for batch Y (gs_7b46f24_Y run 1): (ST7) era_bucket '-500 to 499' (0.5) -> UNKNOWN under a strict P39 (life dates UNKNOWN; the Wu service, 512–506 B.C. in the Shiji passage Giles quotes, falls before -500; the Warring States date belongs to the text). No scored value changes."}
    - {date: 2026-10-19, by: "Grok Bot", summary: "Record created (stage 3 batch Y, order P32: F 4, rank 133). Basics from Britannica (Britannica Editors, 14 Sep 2026): the 'reputed author' of The Art of War, which is 'more likely to have been written early in the Warring States period'. Lorge (Cambridge, 2022) holds that many hands wrote it under the name of a 'fictional Master Sun'. No source read attributes the text to him, so it is context only (P42): it scores no code or axis. Giles's 1910 translation read for leads (ch. XI §26 against omens; ch. XIII §5 foreknowledge not from spirits). primary_system, A, C, E UNKNOWN; B, D BELOW_THRESHOLD as leads; mid_basin UNKNOWN. Life dates and span UNKNOWN (P39); era '-500 to 499' at 0.5. Not plotted. Draft, not reviewed."}

identity:
  id: sun-tzu
  display_name: "Sun Tzu"
  roster:
    canonical_name: "Sun Tzu"
    rank: 133
    F: 4
    models: [DeepSeek, Gemini, GPT, Grok]
    band: "core (3–4)"
    status: core
    field: military strategy
    field_bucket: "politics / law / military"
  full_name: {value: "Sun Wu", certainty: 0.5, cites: [{source: S1, locator: "Quick Facts (personal name)"}], how_known: "Britannica gives the personal name Sun Wu; Lorge calls Master Sun 'fictional' (S3), so 0.5."}
  native_name: {value: "Sunzi (pinyin)", certainty: 0.7, cites: [{source: S1, locator: "Quick Facts"}], how_known: "Britannica: pinyin romanization Sunzi ('Master Sun')."}
  aliases:
    - {name: "Sun-Tzu", kind: "roster alias"}
    - {name: "Sunzi", kind: transliteration}

basics:
  birth:
    date: {value: UNKNOWN, how_known: "Britannica gives only 'flourished 5th century bce' (S1). Wikipedia EN reports traditional 544 BC (S5) via Sima Qian tradition; modern scholarship treats the Shiji biography as essentially fictional (Mair via S5) and life dates stay UNKNOWN (P39)."}
    place: {value: UNKNOWN, how_known: "Britannica body gives none (S1). Wikipedia EN traditional birth in Qi (S5) — contested biography; not filled (P39/P50)."}
  death:
    date: {value: UNKNOWN, how_known: "Britannica silent (S1). Wikipedia EN traditional 496 BC (S5); contested; UNKNOWN (P39)."}
    place: {value: UNKNOWN, how_known: "Wikipedia EN traditional Gusu, Wu (S5); contested Shiji tradition; not filled."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "The Art of War is undated; Britannica places its writing more likely early in the Warring States period (475–221 BCE) (P39)."}
  era_bucket: {value: UNKNOWN, how_known: "No dated lasting work (P39). P39 fills era only when every year of the adult life falls in one bucket, at the certainty of the life dates; his life dates are UNKNOWN, Britannica places his service in Wu 'near the end of the Spring and Autumn period (770–476 bce)', and Giles's introduction (S2, quoting the Shiji) has the general Sun Wu advising Ho Lu on the Ch'u campaign of 512 B.C. and the entry into Ying in 506 B.C., before -500, while Britannica's 'flourished 5th century bce' falls after it. The Warring States date belongs to the unattributed text (P42), not his life. So UNKNOWN (batch Y audit, ST7; Pythagoras, Confucius and Gautama alike)."}
  region_of_birth: {value: "East Asia", certainty: 0.5, cites: [{source: S1, locator: "opening"}], how_known: "China (P3); Britannica gives no birthplace."}
  region_of_work: {value: "East Asia", certainty: 0.7, cites: [{source: S1, locator: "opening ('served the state of Wu')"}], how_known: "Britannica."}
  sex_as_recorded: {value: "male", certainty: 0.5, cites: [{source: S1, locator: "text"}], how_known: "As recorded; the figure may be fictional (S3)."}
  languages_of_work: {value: ["Classical Chinese"], certainty: 0.5, cites: [{source: S2, locator: "title page ('Translated from the Chinese')"}], how_known: "Coder's reading."}
  occupations: {value: ["military strategist", "general"], certainty: 0.5, cites: [{source: S1, locator: "opening"}], how_known: "Britannica, as tradition."}

contribution:
  primary_domain: politics_statecraft
  era_bucket: ancient
  fields: {value: ["military strategy"], certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "Britannica."}
  lasting_original_contributions:
    - {value: "The Art of War (Bingfa), attributed", year: UNKNOWN, kind: work, lasting: "'the earliest known treatise on war and military science'; its stress on politics and war 'greatly influenced some modern strategists', including Mao Zedong (S1)", certainty: 0.5, cites: [{source: S1, locator: "opening; body"}, {source: S3, locator: "abstract"}], how_known: "He is the 'reputed author' (S1); the work 'is more likely to have been written early in the Warring States period' (S1), and Lorge holds 'Many hands wrote, compiled, and edited the work' (S3). So 0.5, and the text is context only for his worldview (P42)."}
  evidence_of_impact:
    - {value: "Mao Zedong and the Chinese communists took many tactics from The Art of War", kind: "institutional or technological lineage", certainty: 0.7, cites: [{source: S1, locator: "body"}], how_known: "Britannica."}
  major_works: []
  honours: []
  definition_fit: {value: "arguable", rationale: "The work clearly meets the bar; whether a single person wrote it is doubtful (S1, S3).", certainty: 0.5, cites: [{source: S1, locator: "opening"}], how_known: "Coder's reading, as for Homer."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Nothing known."}
  family_religious_practice: {value: UNKNOWN, how_known: "Nothing known."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Nothing known."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Nothing known."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Nothing known."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Nothing known."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "Equals timing.major_work_period (UNKNOWN, P39)."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "Nothing attributable."}
  primary_system: {value: UNKNOWN, how_known: "Nothing attributable to him. The Art of War is context only (P42): no source read attributes it to a historical Sun Wu as sole author (S1 'reputed author'; S3 Lorge 'many hands' / 'fictional Master Sun'; S6 Boorman accretionist 'no single author'; S5 Mair via Wikipedia: Shiji biography essentially fictional). Even read as context it names no god or doctrine; its 'Heaven' is 'night and day, cold and heat, times and seasons' (S2 ch. I §7). Candidate considered: CHNFOLK (rejected: no evidence). Deepen D1: P49 not stretched — no dual scholarly reconstruction of a personal system for historical Sun Wu (no SEP/IEP Sunzi entry)."}
  secondary_system: {value: UNKNOWN, how_known: "None."}
  candidate_codes_considered:
    - {code: CHNFOLK, reason: "Rejected: no evidence; the text forbids omens (S2 ch. XI §26), context only."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Nothing attributable; the text's 'Heaven' is weather and seasons (S2 ch. I §7), context only (P42). Deepen D1: modern scholarship (S3, S6, S5) reaffirms multi-hand / accretionist / fictional-Master-Sun models — no own-voice locus. P49 considered and not stretched (no Confucius-style dual reconstruction of personal A)."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Context only (P42), a lead: 'Prohibit the taking of omens, and do away with superstitious doubts' (S2 ch. XI §26) and 'foreknowledge cannot be elicited from spirits' (ch. XIII §5) treat events as known from men, not portents; a reading toward 3. Not his words by any source read. Deepen D1: authorship hunt did not convert the lead into a scored value."}
    C_ledger: {value: UNKNOWN, how_known: "Nothing read (P19)."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "Context only (P42), a lead toward 4: 'this foreknowledge cannot be elicited from spirits; it cannot be obtained inductively from experience, nor by any deductive calculation. Knowledge of the enemy's dispositions can only be obtained from other men' (S2 ch. XIII §§5–6): spies, not divination. Scope is military intelligence only. Deepen D1: still context only."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read (P7, P19)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN (P19)."}
  statements:
    - text: "Now this foreknowledge cannot be elicited from spirits; it cannot be obtained inductively from experience, nor by any deductive calculation."
      cites: [{source: S2, locator: "ch. XIII §5"}]
      context: "On the use of spies: knowledge of the enemy 'can only be obtained from other men' (§6)."
      axes: [D_authority, B_cause]
      kind: other
      verified_against: "primary transcription"
      verified_on: 2026-10-19
      note: "Context only (P42): the text is not attributed to him by any source read. Giles's 1910 translation in the Project Gutenberg text (web copy); Giles's interleaved commentary removed."
    - text: "Prohibit the taking of omens, and do away with superstitious doubts. Then, until death itself comes, no calamity need be feared."
      cites: [{source: S2, locator: "ch. XI §26"}]
      context: "On the conduct of an army deep in hostile territory."
      axes: [B_cause]
      kind: other
      verified_against: "primary transcription"
      verified_on: 2026-10-19
      note: "Context only (P42); as above."
  changes_over_life: []
  coder_notes: "Coder's call. Treated like Homer (P42 multi-hand / tradition attribution): the text is handed down under his name but modern sources read do not attribute it to a historical Sun Wu as sole author, so it scores nothing (P42). Unlike Homer's poems the treatise is expository, so its passages on omens and spirits are recorded as leads (B, D BELOW_THRESHOLD) rather than left UNKNOWN; A has nothing even as context. Deepen D1: Lorge + Boorman + Wikipedia/Mair reaffirm accretionist / fictional Master Sun; P49 not stretched (no SEP/IEP personal-LIO reconstruction). Chart-moving NO: A UNKNOWN, unplotted either way. No fallacy_catalog; figures not refreshed."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Nothing known."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Nothing known."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Nothing known."}
  childhood_catechism: {value: UNKNOWN, how_known: "Nothing known."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "No dated lasting contribution (P39)."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "No dated lasting contribution (P39)."}
  first_evidence_of_lio_type_views: {value: "no LIO-type views found", certainty: 0.5, cites: [{source: S1, locator: "opening"}], how_known: "Nothing attributable (P42)."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", certainty: 0.5, cites: [{source: S1, locator: "opening"}], how_known: "As above."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "Nothing attributable."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "Not read for this.", certainty: 0.5, cites: [{source: S2, locator: "text"}], how_known: "Coder's reading."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S2, locator: "text"}], how_known: "Not read."}
  circle_present: {value: "unclear", rationale: "Text not attributable.", certainty: 0.5, cites: [{source: S1, locator: "opening"}], how_known: "Coder's reading."}
  reading: "Intelligence from men, not spirits, in an unattributed text."
  notes: ""

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Art of War is not treated as his statement. The file does not attribute it to a historical Sun Wu as sole author."
    cites: [{source: S1, locator: "opening"}]
  conformity_pressure:
    level: unknown
    evidence: "No religious sanction (death, prison, exile, prosecution, censorship, excommunication, or loss of post) is recorded in the file."
  practice_gap:
    gap: unknown
    evidence: "No stated affiliation to compare."
institutions:
  - {value: "State of Wu", role: "general and strategist (traditional)", years: UNKNOWN, kind: employer, certainty: 0.5, cites: [{source: S1, locator: "opening"}], how_known: "Britannica, as tradition."}
collaborators: []

review:
  roster_status_reason: {value: "Core in v8 (F 4).", certainty: 0.7, cites: [{source: S4, locator: "roster.csv, rank 133"}], how_known: "Study roster."}
  controversies:
    - {value: "Authorship and historicity: 'reputed author' (S1); 'many hands' and a 'fictional Master Sun' (S3); accretionist 'no single author' (S6); Shiji biography 'essentially fictional' (Mair via S5)", certainty: 0.7, cites: [{source: S1, locator: "opening"}, {source: S3, locator: "abstract"}, {source: S6, locator: "chapter abstract"}, {source: S5, locator: "Life (Mair)"}], how_known: "S1, S3, S5, S6."}
  data_quality_flags:
    - "S3 and S6 read as Cambridge chapter abstracts only (full monographs not page-checked)."
    - "Britannica's Quick Facts give two 'Flourished' values (5th century BCE; 400–301 BCE); the body's 'flourished 5th century bce' is used."
    - "P49 considered and not stretched: no dual scholarly reconstruction of personal A/B for historical Sun Wu."
  open_questions:
    - "Optional unread: full Lorge 2022 monograph body; Mair Columbia 2007 introduction page-check; Gawlikowski & Loewe 1993 ECT bibliographical guide — unlikely to unlock own-voice scoring under P42."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Editors (revised by Ethan Teekah)"
    citation: "Britannica Editors. \"Sun Tzu.\" Encyclopaedia Britannica (14 Sep 2026). https://www.britannica.com/biography/Sunzi. Read live 2026-10-19."
    url: "https://www.britannica.com/biography/Sunzi"
    accessed: 2026-10-19
    reliability_note: "Editors' article, most recently revised by Ethan Teekah."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, worldview, timing, institutions, review]
  - id: S2
    type: primary
    kind: "scholarly edition"
    author: "Sun Tzu (attributed); trans. Lionel Giles"
    citation: "Sun Tzŭ on The Art of War. Translated from the Chinese with Introduction and Critical Notes by Lionel Giles. 1910. Project Gutenberg eBook #132."
    url: "https://www.gutenberg.org/ebooks/132"
    accessed: 2026-10-19
    reliability_note: "Scholarly translation (web copy, not scan-checked). Attributed text, context only for his worldview (P42). The Gutenberg front matter gives the year (1910) but no publisher."
    source_quality: "unofficial web copy"
    used_for: [basics, worldview, lane_b]
  - id: S3
    type: secondary
    kind: "scholarly book"
    author: "Peter Lorge"
    citation: "Lorge, Peter. Sun Tzu in the West: The Anglo-American Art of War. Cambridge: Cambridge University Press, 2022. Conclusion (doi:10.1017/9781108902687.011)."
    url: "https://doi.org/10.1017/9781108902687.011"
    accessed: 2026-10-19
    reliability_note: "Signed scholarly monograph; only the chapter abstract was read (via the DOI record), so used for the authorship question only. Deepen D1: abstract reaffirmed."
    source_quality: "scholarly edition or monograph"
    used_for: [identity, contribution, worldview, review]
  - id: S4
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-10-19
    reliability_note: "Study's own roster."
    source_quality: "study roster"
    used_for: [identity, review]
  - id: S5
    type: tertiary
    kind: encyclopedia
    author: "Wikipedia contributors"
    citation: "Wikipedia contributors. \"Sun Tzu.\" Wikipedia, The Free Encyclopedia. https://en.wikipedia.org/wiki/Sun_Tzu. Read live 2026-10-24."
    url: "https://en.wikipedia.org/wiki/Sun_Tzu"
    accessed: 2026-10-24
    reliability_note: "P50 dual bio with Britannica (S1). Traditional dates/places (544–496 BCE; Qi; Gusu) and authorship section (Mair on Shiji fiction; Song doubts; Yinqueshan) used as leads; life years/places stay UNKNOWN under P39. Not used to score A/B (P42)."
    source_quality: "reference entry"
    used_for: [basics, contribution, worldview, review]
  - id: S6
    type: secondary
    kind: "book chapter"
    author: "Scott Boorman"
    citation: "Boorman, Scott. \"Background: Historical and Textual.\" In Three Faces of Sun Tzu: Analyzing Sun Tzu's Art of War, A Manual on Strategy, 23–46. Cambridge: Cambridge University Press, 2024. doi:10.1017/9781108686877.003. Chapter abstract / summary only."
    url: "https://doi.org/10.1017/9781108686877.003"
    accessed: 2026-10-24
    reliability_note: "Signed Cambridge monograph chapter; abstract/summary only this pass. Explicitly accretionist: text developed over an extended period with no single author — strengthens P42 block."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview, review]
---

# Sun Tzu

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter, like `[S1, p. 12]`.

## Summary

Sun Tzu (fl. 5th century BCE), reputed author of The Art of War [S1]. Deepen D1: modern scholarship treats the text as multi-hand / accretionist and Master Sun as fictional or unrecoverable as sole author [S3; S6; S5]; Art of War stays context only (P42). primary_system and A UNKNOWN; B and D BELOW_THRESHOLD leads only; mid_basin UNKNOWN. Not plotted. Chart-moving NO.

## Life and work

General of Wu by tradition [S1].

## Contribution and impact

The Art of War, attributed [S1; S3].

## Childhood and education

Nothing known.

## Adult working worldview

Nothing attributable as own voice (P42). Art of War passages forbidding omens and seeking knowledge from men, not spirits, remain context-only leads for B and D [S2]. Deepen D1: Lorge, Boorman, and Mair (via Wikipedia) reaffirm no single-author attribution; P49 not stretched [S3; S6; S5].

## Heritage (context only)

Nothing known.

## Timing

Undated (P39).

## Lane B notes (labeled belief model)

Everything in this section is Lane B: labeled belief, not a finding. Not read [S2].

## Open questions

- Optional full-monograph page-check (Lorge 2022; Mair 2007; Gawlikowski & Loewe 1993) — unlikely to unlock own-voice scoring under P42.

## Research log

- 2026-10-19: Read Britannica, the Lorge chapter abstract and Giles's translation (chs. I, XI, XIII).
- 2026-10-24: Deepen D1 — reaffirmed Lorge 2022 abstract (fictional Master Sun; many hands); added Boorman 2024 Cambridge chapter abstract (accretionist, no single author); Wikipedia EN Sun Tzu for P50 dual bio and Mair/Yinqueshan authorship leads; no SEP Sunzi entry; kept primary/A UNKNOWN and B/D BELOW leads; P47/P49/P50. No figures/. No fallacy_catalog.
- 2026-12-31: Read the Bowdoin Yinqueshan note on Heaven as yin and yang, cold and heat, and the seasons. The treatise stays context only. A stays UNKNOWN.
