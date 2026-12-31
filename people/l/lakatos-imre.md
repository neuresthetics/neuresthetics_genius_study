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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read John Worrall's Oxford DNB life. Worrall says Lakatos was a convinced atheist. That is the biographer's sentence, not his. ATHE stays a candidate and is not scored. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Stanford Encyclopedia and MacTutor. A UNKNOWN: neither page gives a sentence of his on God. B UNKNOWN: the lasting work is philosophy of science, and no statement on physical events was read. Would not plot. Draft, not reviewed."}

identity:
  id: lakatos-imre
  display_name: "Imre Lakatos"
  roster:
    canonical_name: "Imre Lakatos"
    rank: 318
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: philosophy of science
    field_bucket: philosophy
  full_name: {value: "Imre Lakatos", certainty: 1.0, cites: [{source: S1, locator: "Imre Lakatos"}, {source: S2, locator: "Imre Lakatos"}], how_known: "The Stanford Encyclopedia and MacTutor."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Imre Lipsitz", kind: "birth name", cites: [{source: S1, locator: "Imre Lipsitz"}]}

basics:
  birth:
    date: {value: "1922-11-09", certainty: 1.0, cites: [{source: S1, locator: "November 9, 1922"}, {source: S2, locator: "9 November 1922"}], how_known: "Both sources."}
    place: {value: "Debrecen, Hungary", modern_name: "Debrecen, Hungary", polity_then: "Kingdom of Hungary", certainty: 1.0, cites: [{source: S1, locator: "Debrecen"}, {source: S2, locator: "Debrecen, Hungary"}], how_known: "Both sources."}
  death:
    date: {value: "1974-02-02", certainty: 0.7, cites: [{source: S2, locator: "2 February 1974"}], how_known: "MacTutor. The Stanford Encyclopedia says he died in 1974 and does not give the day. One source for the day."}
    place: {value: "London, England", modern_name: "London, United Kingdom", certainty: 0.7, cites: [{source: S2, locator: "London, England"}], how_known: "MacTutor. One source."}
  first_lasting_contribution_year: {value: 1963, certainty: 0.7, cites: [{source: S2, locator: "1963-64"}], how_known: "MacTutor says Proofs and Refutations was published in 1963-64 in four parts. The start of that range is 1963 (P12)."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1963"}], how_known: "1963 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 1.0, cites: [{source: S1, locator: "Hungary"}, {source: S2, locator: "Hungary"}], how_known: "Hungary is Eastern Europe."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "London"}, {source: S2, locator: "London School of Economics"}], how_known: "The lasting work is the London years. The United Kingdom is Northern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The Stanford Encyclopedia uses he."}
  languages_of_work: {value: [English, Hungarian], certainty: 0.7, cites: [{source: S2, locator: "translating mathematics books into Hungarian"}], how_known: "The London papers are English. MacTutor says he translated mathematics books into Hungarian."}
  occupations: {value: ["philosopher", "professor"], certainty: 0.7, cites: [{source: S1, locator: "philosopher of mathematics and science"}], how_known: "The Stanford Encyclopedia."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["philosophy of mathematics", "philosophy of science", "research programmes"], certainty: 0.7, cites: [{source: S2, locator: "1963"}, {source: S1, locator: "1970"}], how_known: "From Proofs and Refutations in 1963 to the methodology paper of 1970 and the death in 1974. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Proofs and Refutations", year: 1963, kind: work, lasting: "MacTutor says the papers were circulated widely, and that the book appeared in 1976 after his death.", certainty: 0.7, cites: [{source: S2, locator: "Proofs and Refutations"}], how_known: "MacTutor. He is not a scientist under P30: the lasting work is philosophy of mathematics and of science."}
    - {value: "Falsification and the Methodology of Scientific Research Programmes", year: 1970, kind: work, lasting: "The Stanford Encyclopedia calls the methodology a radical revision of Popper's demarcation criterion.", certainty: 0.7, cites: [{source: S1, locator: "1970"}], how_known: "The Stanford Encyclopedia."}
  evidence_of_impact:
    - {value: "The Stanford Encyclopedia says his influence in the philosophy of science has been immense, and that a prize for the best book in the field is named for him.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "influence"}], how_known: "The Stanford Encyclopedia."}
  major_works:
    - {value: "Proofs and Refutations", year: 1963, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1963"}], how_known: "MacTutor. The papers were not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The research-programme methodology is lasting original work in philosophy of science.", certainty: 0.7, cites: [{source: S1, locator: "immense"}], how_known: "The Stanford Encyclopedia."}

childhood:
  family_religion: {value: "Born into a Jewish family.", certainty: 0.7, cites: [{source: S2, locator: "Jewish family"}], how_known: "MacTutor. Childhood, not the adult code."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Parents Jacob Marton Lipsitz and Margit Herczfeld. The parents parted when he was very young. He was largely brought up by his grandmother and his mother.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "Jacob Marton Lipsitz"}], how_known: "The Stanford Encyclopedia."}
  household_circumstances: {value: "Debrecen. The mother worked as a beautician.", certainty: 0.7, cites: [{source: S1, locator: "beautician"}], how_known: "The Stanford Encyclopedia."}
  schooling:
    - {value: "Debrecen University from 1940, graduated 1944 in physics, mathematics, and philosophy.", stage: university, years: "1940-1944", certainty: 0.7, cites: [{source: S1, locator: "1940"}, {source: S1, locator: "1944"}], how_known: "The Stanford Encyclopedia."}
  early_mathematics: {value: "advanced mathematics", note: "The Stanford Encyclopedia says he won mathematics competitions at school.", certainty: 0.7, cites: [{source: S1, locator: "mathematics competitions"}], how_known: "The Stanford Encyclopedia."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "In 1944 his mother and grandmother were forced into the Debrecen ghetto and died in Auschwitz.", certainty: 0.7, cites: [{source: S1, locator: "Auschwitz"}], how_known: "The Stanford Encyclopedia."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1963-1974", certainty: 0.7, cites: [{source: S2, locator: "1963"}, {source: S2, locator: "1974"}], how_known: "From Proofs and Refutations to his death. The 1976 book is posthumous."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Stanford Encyclopedia and MacTutor. Neither gives a sentence of his on God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Worrall says he was a convinced atheist. That is not Lakatos's sentence. Not scored."}
    - {code: JUDA, reason: "The family of birth. Not an adult confession."}
    - {code: EMPIR, reason: "The philosophy of science is not by itself a worldview code."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Stanford Encyclopedia and MacTutor. Neither says where God is, or that there is no God. Worrall's DNB life calls him a convinced atheist. That is reported speech, not his sentence.", cites: [{source: S4, locator: "convinced atheist"}]}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the lasting work is philosophy of science, not a theory of a physical system. No statement on whether events have exceptions was read. The papers were not opened."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay unknown. He would not plot. The wartime and Stalinist record is in the life sources and is not a worldview score. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born into a Jewish family. He later changed the birth name.", certainty: 0.7, cites: [{source: S2, locator: "Jewish family"}], how_known: "MacTutor. Context only."}
  religious_heritage_by_birth: {value: "Jewish", certainty: 0.7, cites: [{source: S2, locator: "Jewish family"}], how_known: "MacTutor. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1963-1974", certainty: 0.7, cites: [{source: S2, locator: "1963"}, {source: S2, locator: "1974"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 41, certainty: 0.7, cites: [{source: S1, locator: "1922"}, {source: S2, locator: "1963"}], how_known: "1963 minus 1922, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the entry"}, {source: S2, locator: "the biography"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the entry"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is philosophy of science. No geometric form was scored.", certainty: 0.7, cites: [{source: S1, locator: "research programmes"}], how_known: "The Stanford Encyclopedia. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was scored. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the entry"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. Both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Jewish birth is heritage."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Stanford Encyclopedia and MacTutor do not state an adult religious affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The pages record Nazi persecution of Jews and later political imprisonment. That is racial and political persecution. It was not coded as a sanction for religious dissent as such."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation of his own to compare."

institutions:
  - {value: "University of Debrecen", role: "student, graduated 1944", kind: university, years: "1940-1944", certainty: 0.7, cites: [{source: S1, locator: "Debrecen University"}], how_known: "The Stanford Encyclopedia."}
  - {value: "London School of Economics", role: "from assistant lecturer in 1960 to professor of logic", kind: university, years: "1960-1974", certainty: 0.7, cites: [{source: S1, locator: "London School of Economics"}], how_known: "The Stanford Encyclopedia."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 318"}], how_known: "The study roster."}
  controversies:
    - {value: "The Stanford Encyclopedia records the wartime suicide of Eva Izsak, pressed by Lakatos, and his later Stalinist work. That is not a worldview score.", certainty: 0.7, cites: [{source: S1, locator: "Eva Izsak"}], how_known: "The Stanford Encyclopedia."}
  data_quality_flags:
    - "The birth name is Lipsitz on the Stanford page and Lipschitz on MacTutor. The Stanford form was used, and the disagreement is noted."
    - "MacTutor says he left Hungary after an invasion in 1953. The Stanford Encyclopedia says he left in 1956. The flight year was not used as a scored fact."
    - "The papers were not opened."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "Open the methodology paper for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Stanford Encyclopedia of Philosophy"
    citation: "Stanford Encyclopedia of Philosophy. 'Imre Lakatos.' Born Imre Lipsitz, 9 November 1922, Debrecen. Died 1974. Proofs and Refutations. Methodology of Scientific Research Programmes. https://plato.stanford.edu/entries/lakatos/"
    url: "https://plato.stanford.edu/entries/lakatos/"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia entry. Used for the life, the work, and the check for a sentence on God."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, review]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "J. J. O'Connor and E. F. Robertson"
    citation: "O'Connor, J. J., and Robertson, E. F. 'Imre Lakatos.' MacTutor History of Mathematics. Born 9 November 1922, Debrecen. Died 2 February 1974, London. Proofs and Refutations, 1963-64. https://mathshistory.st-andrews.ac.uk/Biographies/Lakatos/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Lakatos/"
    accessed: 2026-12-26
    reliability_note: "A university biography. Used with the Stanford entry for the birth, and alone for the death day and place."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, heritage, timing, institutions]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S4
    type: secondary
    kind: encyclopedia
    author: "John Worrall"
    citation: "Worrall, John. 'Lakatos, Imre [formerly Imré Lipsitz] (1922–1974).' Oxford Dictionary of National Biography. PDF at https://mathshistory.st-andrews.ac.uk/DNB/lakatos.pdf"
    url: "https://mathshistory.st-andrews.ac.uk/DNB/lakatos.pdf"
    accessed: 2026-12-31
    reliability_note: "A signed national biography. The atheist sentence is Worrall's. Not used to score an axis."
    source_quality: "reference entry"
    used_for: [worldview]
---

# Imre Lakatos

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Imre Lakatos was born on 9 November 1922 in Debrecen and died on 2 February 1974 in London [S1] [S2]. Proofs and Refutations begins in 1963 [S2]. No sentence of his on God was read. A is unknown. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Debrecen, Budapest, Cambridge, and the London School of Economics [S1] [S2].

## Contribution and impact

The span used is 1963 to 1974. The coarse band is 20c_late.

## Childhood and education

A Jewish family in Debrecen [S2]. That does not set the adult code.

## Adult working worldview

No sentence of his on God was read. A is unknown. B is unknown. He would not plot.

## Heritage (context only)

The Jewish family of birth is context only [S2].

## Timing

He was 41 in 1963. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is philosophy of science [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The methodology paper.

## Research log

- 2026-12-26: Read the Stanford Encyclopedia entry and the MacTutor biography. Neither page gives a sentence on God.
- 2026-12-31: Read Worrall's DNB life. The atheist sentence is the biographer's. A stays UNKNOWN.
