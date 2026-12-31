---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the Archivio Ricordi transcription of the 27 December 1869 letter to Giulio Ricordi. He says he is not speaking of the religious character of Rossini's masses, and that on that point he is a bit of an atheist, while he believes in their musical worth. The phrase is limited by 'in questo.' It does not say where God is, or that there is no God. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica Kids and the 1911 Britannica. The 27 December 1869 letter to Giulio Ricordi says that, on the religious character of Rossini's masses, he is a bit of an atheist. The phrase is limited to that point. A stays below the bar. B stays unknown. Would not plot. Draft, not reviewed."}

identity:
  id: verdi-giuseppe
  display_name: "Giuseppe Verdi"
  roster:
    canonical_name: "Giuseppe Verdi"
    rank: 308
    F: 2
    models: [GPT, Grok]
    band: "extended (2)"
    status: core
    field: music
    field_bucket: music
  full_name: {value: "Giuseppe Fortunino Francesco Verdi", certainty: 0.7, cites: [{source: S2, locator: "GIUSEPPE FORTUNINO FRANCESCO"}], how_known: "The 1911 Britannica gives the full name. Britannica Kids uses Giuseppe Verdi."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1813-10-10", certainty: 0.5, cites: [{source: S2, locator: "10th of October 1813"}, {source: S1, locator: "October 9 or 10, 1813"}], how_known: "The 1911 Britannica gives 10 October. Britannica Kids says 9 or 10 October. Held at 0.5.", alternatives: [{value: "1813-10-09", cites: [{source: S1, locator: "October 9 or 10"}], note: "Britannica Kids leaves the day open."}]}
    place: {value: "Le Roncole, near Busseto", modern_name: "Roncole Verdi, Italy", polity_then: "Duchy of Parma", certainty: 1.0, cites: [{source: S1, locator: "Le Roncole"}, {source: S2, locator: "Le Roncole"}], how_known: "Both pages."}
  death:
    date: {value: "1901-01-27", certainty: 1.0, cites: [{source: S1, locator: "January 27, 1901"}, {source: S2, locator: "27th of January 1901"}], how_known: "Two sources."}
    place: {value: "Milan, Italy", certainty: 1.0, cites: [{source: S1, locator: "Milan"}, {source: S2, locator: "Milan"}], how_known: "Two sources."}
  first_lasting_contribution_year: {value: 1851, certainty: 1.0, cites: [{source: S1, locator: "Rigoletto (1851)"}, {source: S2, locator: "1851"}], how_known: "Both pages date Rigoletto to 1851. Earlier operas are named. Rigoletto is the first both pages treat as a lasting triumph."}
  era_bucket: {value: "1850 to 1949", certainty: 1.0, cites: [{source: S1, locator: "1851"}], how_known: "1851 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 1.0, cites: [{source: S1, locator: "Italy"}, {source: S2, locator: "Italian"}], how_known: "Italy is Southern Europe."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S2, locator: "Milan"}], how_known: "The lasting operas named were produced in Italy. Later work included Paris and Cairo. The Italian span is the one used."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "composer"}], how_known: "The 1911 Britannica treats him as a man. The pronoun he is used through the article."}
  languages_of_work: {value: [Italian], certainty: 0.7, cites: [{source: S3, locator: "Caro Giulio"}], how_known: "The letter read is in Italian."}
  occupations: {value: ["composer"], certainty: 1.0, cites: [{source: S1, locator: "composers"}, {source: S2, locator: "composer"}], how_known: "Both pages."}

contribution:
  primary_domain: music
  era_bucket: 19c
  fields: {value: ["opera"], certainty: 0.7, cites: [{source: S1, locator: "operas"}, {source: S2, locator: "Rigoletto"}], how_known: "The dated window used is 1851 to 1853. The coarse band is 19c."}
  lasting_original_contributions:
    - {value: "Rigoletto", year: 1851, kind: work, lasting: "Britannica Kids says Rigoletto will be staged as long as operas are performed. The 1911 Britannica calls 1851 one of the greatest triumphs of his career.", certainty: 1.0, cites: [{source: S1, locator: "Rigoletto (1851)"}, {source: S2, locator: "1851"}], how_known: "Two sources."}
    - {value: "Il trovatore and La traviata", year: 1853, kind: work, lasting: "Britannica Kids names both among the operas that will be staged as long as operas are performed. The 1911 Britannica says the triumph of Rigoletto was sustained by these two.", certainty: 1.0, cites: [{source: S1, locator: "1853"}, {source: S2, locator: "1853"}], how_known: "Two sources. This is the latest listed lasting contribution in the window used."}
  evidence_of_impact:
    - {value: "Britannica Kids: Rigoletto, Il trovatore, La traviata, and Aida will be staged as long as operas are performed.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "as long as operas are performed"}], how_known: "Britannica Kids."}
  major_works:
    - {value: "Rigoletto", year: 1851, kind: composition, certainty: 1.0, cites: [{source: S1, locator: "1851"}, {source: S2, locator: "1851"}], how_known: "Two sources."}
    - {value: "Aida", year: 1871, kind: composition, certainty: 1.0, cites: [{source: S1, locator: "Aida (1871)"}, {source: S2, locator: "1871"}], how_known: "Two sources."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The middle-period operas are lasting original work. Both pages treat them as still performed.", certainty: 0.7, cites: [{source: S1, locator: "Rigoletto"}], how_known: "Britannica Kids."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages read do not state the family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "The 1911 Britannica says his parents kept a little inn, combined with a village shop. Britannica Kids says the family was poor.", certainty: 0.7, cites: [{source: S2, locator: "little inn"}, {source: S1, locator: "poor family"}], how_known: "The two pages."}
  household_circumstances: {value: "A poor family in Le Roncole.", certainty: 0.7, cites: [{source: S1, locator: "poor family"}], how_known: "Britannica Kids."}
  schooling:
    - {value: "Instruction from the village organist, then study under Giovanni Provesi in Busseto.", stage: other, certainty: 0.7, cites: [{source: S2, locator: "Giovanni Provesi"}], how_known: "The 1911 Britannica."}
    - {value: "Went to Milan in 1832. Rejected by the Conservatorio. Studied with Vincenzo Lavigna.", stage: other, years: "1832", certainty: 0.7, cites: [{source: S2, locator: "1832"}], how_known: "The 1911 Britannica. Britannica Kids says he was sent to Milan at eighteen."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Antonio Barezzi, who helped with his education.", certainty: 0.7, cites: [{source: S1, locator: "Antonio Barezzi"}, {source: S2, locator: "Antonio Barezzi"}], how_known: "Both pages."}
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1851-1853", certainty: 1.0, cites: [{source: S1, locator: "1851"}, {source: S2, locator: "1853"}], how_known: "From Rigoletto to Il trovatore and La traviata."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The letter read is about a mass and about musical worth. It does not rank science and religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The 1869 letter says that, on the religious character of Rossini's two masses, he is a bit of an atheist, and that he believes in their musical worth. The phrase is limited by 'in questo'. It does not say there is no God. ATHE was considered and not coded. The letter is after the 1851-1853 span. No change of view is documented.", note: "The limited atheist phrase is quoted. It does not settle a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "He says he is a bit of an atheist. Against: the sentence is about the religious character of two masses, and 'un po'' limits it."}
    - {code: CHRIST, reason: "Against: the letter sets belief in the religious character aside."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The letter says he is a bit of an atheist on the religious character of the masses. It does not say where God is, or that there is no God. A stays below the bar. Giuseppina Strepponi's letters, printed in the same volume, call him little of a believer. Those are her words, not his (P42).", note: "The 1869 sentence is the passage checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The letter is about a performance and about musical worth. It does not say whether events have exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on divine reward or punishment was scored."}
    D_authority: {value: UNKNOWN, how_known: "The letter does not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "No sentence on whether one order covers every kind of being was scored (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is unknown. UNKNOWN takes precedence (P19).", note: "He would not plot."}
  statements:
    - text: "Non parlo qui del loro carattere religioso, nè della sapienza contrappuntistica di quelle Fughe. Creda chi vuole, io son in questo un po' ateo, ma credo nel valor musicale di quei due componimenti"
      cites: [{source: S3, locator: "un po' ateo"}]
      date: "1869-12-27"
      context: "Letter from Genoa to Giulio Ricordi, on whether the projected Requiem for Rossini should be performed. He has just asked whether the new mass can stand beside Rossini's Stabat and Petite Messe."
      axes: [A_locus]
      kind: "published letter"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "Read in a web PDF of I copialettere di Giuseppe Verdi. The manuscript was not compared. The phrase is limited to the religious character of the two works."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The atheist phrase is limited to the religious character of Rossini's masses. B stays unknown. He would not plot. The 1874 sentence sometimes printed as his, about hardly believing in God, was checked: a scholarly note attributes that letter to Giuseppina Strepponi. It was not scored as his."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born at Le Roncole, near Busseto.", certainty: 0.7, cites: [{source: S2, locator: "Le Roncole"}], how_known: "The 1911 Britannica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the pages read."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1851-1853", certainty: 1.0, cites: [{source: S1, locator: "1851"}, {source: S2, locator: "1853"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 37, certainty: 0.5, cites: [{source: S2, locator: "1813"}, {source: S1, locator: "1851"}], how_known: "1851 minus 1813 (P30). The birth day is unsettled, so the age is 0.5."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No statement was scored at 3 or 4.", certainty: 0.7, cites: [{source: S3, locator: "un po' ateo"}], how_known: "The letter."}
  worldview_during_major_work: {value: "The letter is from 1869, after the span. No change of view is documented. It did not settle A.", certainty: 0.5, cites: [{source: S3, locator: "1869"}], how_known: "The letter."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is opera.", certainty: 0.7, cites: [{source: S1, locator: "operas"}], how_known: "Britannica Kids. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S2, locator: "Lavigna"}], how_known: "Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was scored that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S3, locator: "un po' ateo"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. A limited atheist phrase, with no scored locus, is not the mid-basin shape."
  notes: "The letter is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "The 1869 letter was read. He says he is a bit of an atheist on the religious character of two masses. He does not state a church affiliation in that letter."
    cites: [{source: S3, locator: "un po' ateo"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "No adult affiliation was stated, so there is nothing to compare."

institutions:
  - {value: "Milan", role: "composer", years: "from 1839", kind: other, certainty: 0.7, cites: [{source: S2, locator: "Milan"}], how_known: "The 1911 Britannica. Oberto was produced there in 1839."}
collaborators:
  - {value: "Giulio Ricordi", relation: correspondent, note: "addressee of the 1869 letter", certainty: 0.7, cites: [{source: S3, locator: "Caro Giulio"}], how_known: "The letter. Ricordi is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 308"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth day is 10 October in the 1911 Britannica, and 9 or 10 October in Britannica Kids."
    - "The letter was read in a web PDF of the Copialettere. The manuscript was not compared."
  open_questions:
    - "A letter of his that says there is no God, or that places God. That would move A."
    - "The manuscript of the 27 December 1869 letter, if the wording differs from the Copialettere."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Kids"
    citation: "Giuseppe Verdi. Britannica Kids, Students. Born October 9 or 10, 1813, Le Roncole. Died 27 January 1901, Milan. Rigoletto, 1851. https://kids.britannica.com/students/article/Giuseppe-Verdi/277569"
    url: "https://kids.britannica.com/students/article/Giuseppe-Verdi/277569"
    accessed: 2026-12-26
    reliability_note: "The Britannica students article."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Richard Alexander Streatfeild, 1911 Britannica"
    citation: "Streatfeild, Richard Alexander. Verdi, Giuseppe Fortunino Francesco. Encyclopaedia Britannica, 11th edition, 1911. Born 10 October 1813, Le Roncole. Died 27 January 1901, Milan. Rigoletto, 1851. https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Verdi,_Giuseppe_Fortunino_Francesco"
    url: "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Verdi,_Giuseppe_Fortunino_Francesco"
    accessed: 2026-12-26
    reliability_note: "The 1911 Britannica, read on Wikisource."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions]
  - id: S3
    type: primary
    kind: letter
    author: "Giuseppe Verdi"
    year: 1869
    citation: "Verdi, Giuseppe. Letter to Giulio Ricordi, Genoa, 27 December 1869. I copialettere di Giuseppe Verdi. 'Creda chi vuole, io son in questo un po' ateo.' Web PDF: https://s9.imslp.org/files/imglnks/usimg/5/5d/IMSLP719842-PMLP1147277-icopialettere00verd.pdf"
    url: "https://s9.imslp.org/files/imglnks/usimg/5/5d/IMSLP719842-PMLP1147277-icopialettere00verd.pdf"
    accessed: 2026-12-26
    reliability_note: "A web PDF of the printed Copialettere. The manuscript was not compared. The Ricordi archive transcription agrees on the atheist phrase."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing, religion_conformity, collaborators]
  - id: S4
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Giuseppe Verdi

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Giuseppe Verdi was born at Le Roncole in October 1813 and died in Milan on 27 January 1901 [S1] [S2]. Rigoletto is 1851 [S1] [S2]. In a letter of 27 December 1869 he says that, on the religious character of Rossini's masses, he is a bit of an atheist [S3]. A stays below the bar. B stays unknown. He would not plot. The chart image was not redrawn.

## Life and work

Busseto, Milan, and the middle-period operas [S1] [S2].

## Contribution and impact

The span used is 1851 to 1853. The coarse band is 19c.

## Childhood and education

The village organist, Barezzi, and Milan [S1] [S2].

## Adult working worldview

The atheist phrase is limited to the religious character of two masses [S3]. A stays below the bar. B stays unknown. He would not plot.

## Heritage (context only)

Le Roncole [S2]. Context only.

## Timing

He was about 37 in 1851 [S1] [S2].

## Lane B notes (labeled belief model)

The work is opera [S1]. No circle was scored. Belief, not a finding.

## Open questions

A letter that places God or denies God.

## Research log

- 2026-12-26: Read Britannica Kids, the 1911 Britannica, and the 1869 letter in the Copialettere. The atheist phrase did not settle A. A sentence often given as his 1874 letter was found to be attributed to Giuseppina Strepponi. The chart image was not redrawn.
- 2026-12-31: Re-read the Ricordi archive transcription of the 1869 letter. The atheist phrase stays limited to the masses. A stays below the bar.
