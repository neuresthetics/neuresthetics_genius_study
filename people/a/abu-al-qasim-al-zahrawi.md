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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Checked secondary pages that call him a devout Muslim and quote Ibn Rushd on anatomy increasing belief in God. Those are not his sentences. The Tasrif was not opened. A stays unknown. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Encyclopedia.com Dictionary of Scientific Biography entry and the Britannica surgery timeline. A UNKNOWN: no sentence of his on God was opened. B 3 at 0.5 from the surgical encyclopedia (P35). Would not plot. Draft, not reviewed."}

identity:
  id: abu-al-qasim-al-zahrawi
  display_name: "Abu al-Qasim al-Zahrawi"
  roster:
    canonical_name: "Abu al-Qasim al-Zahrawi"
    rank: 418
    F: 1
    models: [Grok]
    band: "single-source (1)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Abu al-Qasim Khalaf ibn Abbas al-Zahrawi", certainty: 0.7, cites: [{source: S1, locator: "Abu?l-Qasim Khalaf Ibn ?Abbas"}], how_known: "The Encyclopedia.com entry. One source. The page's diacritics are damaged."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. The Arabic form was not opened."}
  aliases:
    - {name: "Albucasis", kind: latinized, cites: [{source: S1, locator: "Abulcasis"}]}
    - {name: "Abulcasis", kind: latinized, cites: [{source: S1, locator: "Abulcasis"}]}

basics:
  birth:
    date: {value: "936", certainty: 0.5, cites: [{source: S1, locator: "ca. 936"}], how_known: "Encyclopedia.com gives about 936. Held at 0.5 because the year is approximate.", note: "Approximate year."}
    place: {value: "al-Zahra, near Cordoba", modern_name: "near Córdoba, Spain", polity_then: "al-Andalus", certainty: 0.7, cites: [{source: S1, locator: "near Cordoba"}], how_known: "The Encyclopedia.com entry. One source."}
  death:
    date: {value: "1013", certainty: 0.5, cites: [{source: S1, locator: "ca. 1013"}], how_known: "Encyclopedia.com gives about 1013. Held at 0.5.", note: "Approximate year."}
    place: {value: "al-Zahra", modern_name: "near Córdoba, Spain", certainty: 0.7, cites: [{source: S1, locator: "d. al-Zahr"}], how_known: "The Encyclopedia.com entry. One source."}
  first_lasting_contribution_year: {value: 1000, certainty: 0.5, cites: [{source: S1, locator: "about A.D. 1000"}, {source: S2, locator: "c. 1000 ce"}], how_known: "Encyclopedia.com says the Tasrif was complete about 1000. Britannica dates the work about 1000. Held at 0.5.", approx: true}
  era_bucket: {value: "500 to 1399", certainty: 0.5, cites: [{source: S1, locator: "1000"}], how_known: "1000 is in this bucket (P2). Certainty follows the approximate year."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Spain"}], how_known: "Spain is Southern Europe."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Cordoba"}], how_known: "Cordoba. Spain is Southern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.5, cites: [{source: S1, locator: "his"}], how_known: "The entry uses his. Held at 0.5 because the life is thin."}
  languages_of_work: {value: [Arabic], certainty: 0.5, cites: [{source: S1, locator: "al-Tasrif"}], how_known: "The encyclopedia is the Arabic medical text. Held at 0.5 because the page does not name the language in a clean line."}
  occupations: {value: ["physician", "surgeon", "pharmacist"], certainty: 0.7, cites: [{source: S1, locator: "physician pharmacist surgeon"}], how_known: "The Encyclopedia.com entry."}

contribution:
  primary_domain: medicine
  era_bucket: medieval
  fields: {value: ["surgery", "surgical instruments", "pharmacology"], certainty: 0.7, cites: [{source: S2, locator: "c. 1000 ce"}], how_known: "The one dated lasting work. The coarse band is medieval."}
  lasting_original_contributions:
    - {value: "Al-Tasrif, a medical encyclopedia whose surgical section describes procedures, instruments, catgut, and cauterization", year: 1000, kind: work, lasting: "Britannica says the work detailed tonsillectomy and tracheostomy, described scalpels and forceps, and pioneered catgut for internal stitching and cauterization for hemorrhage.", certainty: 0.7, cites: [{source: S2, locator: "Al-Tasrif"}], how_known: "The Britannica surgery timeline. The text was not opened."}
  evidence_of_impact:
    - {value: "Encyclopedia.com says the surgical writings were highly regarded in the West after translation into Latin.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "highly regarded in the West"}], how_known: "The Encyclopedia.com entry."}
  major_works:
    - {value: "Al-Tasrif li-man ajiza an al-talif", year: 1000, kind: book, certainty: 0.5, cites: [{source: S1, locator: "about A.D. 1000"}], how_known: "Encyclopedia.com. The completion year is approximate."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The surgical encyclopedia is lasting original work. The later Latin use marks the recognition.", certainty: 0.7, cites: [{source: S2, locator: "surgical instruments"}], how_known: "The Britannica timeline."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Encyclopedia.com says nothing is known of his parentage, except that his forebears were of the Ansar.", certainty: 0.7, cites: [{source: S1, locator: "Ansar"}], how_known: "The Encyclopedia.com entry."}
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe a household."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1000", certainty: 0.5, cites: [{source: S1, locator: "about A.D. 1000"}], how_known: "The one dated lasting work. The year is approximate."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not quote a sentence of his on how medicine stands to religion. Encyclopedia.com says he tried to separate medical practice from alchemy, theology, and philosophy. That is the entry's summary, not a quoted sentence."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Encyclopedia.com entry and the Britannica surgery timeline. Neither quotes a confession of his. The Tasrif was not opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ISLAM, reason: "The setting is al-Andalus. That is not a confession of his that was opened."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the two reference pages. Neither quotes a sentence of his that says where God is, or that there is no God. The Tasrif was not opened."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S2, locator: "catgut"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30): the surgical encyclopedia describes procedures and treatments of the body. The instruments are devices (P33), and the listed contribution is the medical encyclopedia, not a device alone. No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the surgical work is B 3 at 0.5, with 4 as the alternative, never 4. The text was not opened.", alternatives: [{value: 4, note: "If the surgical encyclopedia is read as an exceptionless account of those procedures, B is 4. Britannica does not say that.", cites: [{source: S2, locator: "procedures"}]}], rationale: "Leans LIO, from the work alone: the procedures and the treatments are described as medical practice. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The surgical encyclopedia is one body of procedures. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. Coder's call: B 3 at 0.5 from the surgical encyclopedia. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Encyclopedia.com says his forebears were of the Ansar.", certainty: 0.7, cites: [{source: S1, locator: "Ansar"}], how_known: "The Encyclopedia.com entry. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1000", certainty: 0.5, cites: [{source: S1, locator: "about A.D. 1000"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 64, certainty: 0.5, cites: [{source: S1, locator: "ca. 936"}, {source: S1, locator: "about A.D. 1000"}], how_known: "1000 minus 936. Both years are approximate, so the age is held at 0.5."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S1, locator: "the entry"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "No sentence of his on God was opened. The Tasrif was not opened.", certainty: 0.7, cites: [{source: S1, locator: "the entry"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The lasting work describes instruments and procedures.", certainty: 0.5, cites: [{source: S2, locator: "instruments"}], how_known: "The Britannica timeline. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the entry"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the entry"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A surgical encyclopedia with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Tasrif is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Encyclopedia.com entry and the Britannica timeline do not state an adult religious affiliation of his."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 418"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Encyclopedia.com Dictionary of Scientific Biography entry and the Britannica surgery timeline."
    - "The birth and death years are approximate."
    - "The Tasrif was not opened."
    - "The Encyclopedia.com page has damaged characters."
  open_questions:
    - "A sentence of his on God, from an opened translation of the Tasrif. That could score A."
    - "A cleaner life source for the birth year."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Sami Hamarneh"
    citation: "Hamarneh, Sami. 'Al-Zahrawi, Abu'l-Qasim Khalaf Ibn Abbas.' Complete Dictionary of Scientific Biography, Encyclopedia.com. Born about 936, near Cordoba. Died about 1013. Tasrif complete about 1000. https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/al-zahrawi-abul-qasim-khalaf-ibn-abbas"
    url: "https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/al-zahrawi-abul-qasim-khalaf-ibn-abbas"
    accessed: 2026-12-26
    reliability_note: "A signed Dictionary of Scientific Biography entry, read on a page with damaged characters. Used for the life. Not used for a worldview score on A."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, review]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Kara Rogers"
    citation: "Rogers, Kara. 'History of Surgery: A Timeline.' Britannica Kids, Scholars. Al-Tasrif, about 1000. https://kids.britannica.com/scholars/article/History-of-Surgery-A-Timeline/650774"
    url: "https://kids.britannica.com/scholars/article/History-of-Surgery-A-Timeline/650774"
    accessed: 2026-12-26
    reliability_note: "A Britannica timeline. Used for the surgical contribution."
    source_quality: "reference entry"
    used_for: [contribution, worldview]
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
---

# Abu al-Qasim al-Zahrawi

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Abu al-Qasim al-Zahrawi was born about 936 near Cordoba and died about 1013 [S1]. The Tasrif was complete about 1000 [S1]. No sentence of his on God was opened. A is unknown. B is 3 at 0.5 from the surgical encyclopedia. He would not plot. The chart image was not redrawn.

## Life and work

Al-Zahra and Cordoba [S1]. The surgical encyclopedia [S2].

## Contribution and impact

The span used is the approximate year 1000. The coarse band is medieval.

## Childhood and education

The pages used do not describe the childhood.

## Adult working worldview

No sentence of his on God was opened. A is unknown. B is 3 at 0.5 from the surgical encyclopedia. He would not plot.

## Heritage (context only)

Encyclopedia.com says his forebears were of the Ansar [S1]. Context only.

## Timing

The age at the first lasting work is about 64. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work describes instruments and procedures [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. A cleaner life source for the birth year.

## Research log

- 2026-12-31: Checked secondary pages on his religion. No sentence of his on God was opened. The Tasrif was not opened. A stays unknown.
- 2026-12-26: Read the Encyclopedia.com Dictionary of Scientific Biography entry and the Britannica surgery timeline. The Tasrif was not opened.
