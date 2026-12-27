---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopaedia Iranica and the 1911 Britannica. A UNKNOWN: no creed sentence of his was read. B UNKNOWN: the listed work is history. Would not plot. Draft, not reviewed."}

identity:
  id: al-baladhuri
  display_name: "Al-Baladhuri"
  roster:
    canonical_name: "Al-Baladhuri"
    rank: 426
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Ahmad ibn Yahya al-Baladhuri", certainty: 0.5, cites: [{source: S1, locator: "AHMAD B. YAHYA B. JABER"}, {source: S2, locator: "Ahmad ibn Yahya ibn Jabir"}], how_known: "Iranica and the 1911 Britannica agree on Ahmad ibn Yahya ibn Jabir. They disagree on the kunya: Iranica gives Abu'l-Hasan or Abu Bakr, Britannica gives Abu-l-Abbas. Held at 0.5.", alternatives: [{value: "Abu al-Hasan Ahmad ibn Yahya al-Baladhuri", cites: [{source: S1, locator: "ABU'L-HASAN"}], note: "Iranica."}]}
  native_name: {value: UNKNOWN, how_known: "The Arabic printing was not opened."}
  aliases:
    - {name: "al-Baladhuri", kind: other, cites: [{source: S1, locator: "Baladhuri"}]}

basics:
  birth:
    date: {value: UNKNOWN, how_known: "Iranica says the birth date must have fallen in the first three decades of the ninth century. No year was used."}
    place: {value: "Baghdad", modern_name: "Baghdad, Iraq", polity_then: "Abbasid caliphate", certainty: 0.5, cites: [{source: S1, locator: "probably born at, and spent most of his life in, Baghdad"}], how_known: "Iranica says probably born at Baghdad. Britannica says he was a Persian by birth. Held at 0.5.", alternatives: [{value: "Persia", cites: [{source: S2, locator: "Persian by birth"}], note: "The 1911 Britannica."}]}
  death:
    date: {value: "892", certainty: 0.5, cites: [{source: S1, locator: "about 279/892"}, {source: S2, locator: "died in 892"}], how_known: "Iranica says about 279/892. Britannica says he died in 892. Approximate, so 0.5. No day was used.", approx: true}
    place: {value: UNKNOWN, how_known: "The pages used do not name the place of death."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "P39: the two lasting books are not dated by the pages used. Iranica describes Futuh al-Buldan and Ansab al-Ashraf and does not give a composition year."}
  era_bucket: {value: "500 to 1399", certainty: 0.5, cites: [{source: S1, locator: "ninth century"}], how_known: "Every candidate adult year falls in this bucket (P2, P39)."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.5, cites: [{source: S1, locator: "Baghdad"}], how_known: "If the birth was at Baghdad, Iraq is Middle East and North Africa in regions.csv. The birth place is itself at 0.5."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Baghdad and Iraq"}], how_known: "Iranica says he spent most of his life in Baghdad and Iraq. Iraq is Middle East and North Africa."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Iranica uses he."}
  languages_of_work: {value: [Arabic], certainty: 0.7, cites: [{source: S1, locator: "translator from Persian to Arabic"}], how_known: "The surviving books named are Arabic."}
  occupations: {value: ["historian"], certainty: 0.7, cites: [{source: S1, locator: "historian"}], how_known: "Iranica."}

contribution:
  primary_domain: history
  era_bucket: medieval
  fields: {value: ["history", "genealogy"], certainty: 0.7, cites: [{source: S1, locator: "Fotuh"}, {source: S1, locator: "Ansab"}], how_known: "The Futuh and the Ansab. The coarse band is medieval. No dated window was available, so the band follows the ninth-century life."}
  lasting_original_contributions:
    - {value: "Kitab Futuh al-Buldan", year: UNKNOWN, kind: work, lasting: "Iranica says the book contains original and indispensable information on the Arab conquests of Iran, second in importance only to Tabari.", certainty: 0.7, cites: [{source: S1, locator: "fotuh al-boldan"}], how_known: "Iranica. The book was not opened. No composition year was on the page."}
    - {value: "Ansab al-Ashraf", year: UNKNOWN, kind: work, lasting: "Iranica says the surviving manuscript is almost as long as Tabari's history.", certainty: 0.7, cites: [{source: S1, locator: "Ansab al-asraf"}], how_known: "Iranica. The book was not opened. Haji Khalifa, as cited by Iranica, says he died before finishing it."}
  evidence_of_impact:
    - {value: "Iranica ranks the two major works as sources for early Islamic history second only to Tabari.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "second only to the history of Tabari"}], how_known: "Iranica."}
  major_works:
    - {value: "Futuh al-Buldan", year: UNKNOWN, kind: book, certainty: 0.7, cites: [{source: S1, locator: "fotuh al-boldan"}], how_known: "Iranica."}
    - {value: "Ansab al-Ashraf", year: UNKNOWN, kind: book, certainty: 0.7, cites: [{source: S1, locator: "Ansab"}], how_known: "Iranica."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Futuh al-Buldan and Ansab al-Ashraf are lasting original work in history.", certainty: 0.7, cites: [{source: S1, locator: "leading Arab historian"}], how_known: "Iranica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Grandfather Jabir ibn Dawud, a secretary in the government administration in Egypt.", role: other, certainty: 0.7, cites: [{source: S1, locator: "Jaber b. Dawud"}], how_known: "Iranica."}
  household_circumstances: {value: UNKNOWN, how_known: "The pages used do not describe the childhood household."}
  schooling:
    - {value: "Study in Syria, including Damascus, Antioch, and Homs, and with Iraqi historians including Muhammad ibn Sa'd.", stage: other, certainty: 0.7, cites: [{source: S1, locator: "Damascus, Antioch, and Homs"}], how_known: "Iranica."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Muhammad ibn Sa'd, al-Mada'ini, and Mus'ab al-Zubayri, named as teachers or sources.", certainty: 0.7, cites: [{source: S1, locator: "Mohammad b. Sa'd"}], how_known: "Iranica."}
  languages_in_childhood: {value: UNKNOWN, how_known: "The pages do not name the childhood languages."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "P39: the lasting books are undated, so the span stays UNKNOWN."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how history stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "No sentence of his that places or denies God was opened. Court service under Abbasid caliphs is not a creed."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Not stated."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his that says where God is, or that there is no God. The books were not opened."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. He would not plot. P50 was lifted on 2026-12-06. Britannica's story that he died of the drug baladhur was not used: Iranica traces the nisba to his grandfather."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Iranica calls him an Arab historian. Britannica says he was a Persian by birth. The two pages disagree, so the field stays unknown."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "P39: undated lasting books."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The first lasting year is unknown."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "Baladhuri"}], how_known: "The pages read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No adult sentence of his on God was opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The listed work is history. No sentence of his was read that treats nature as a geometric order.", certainty: 0.5, cites: [{source: S1, locator: "historian"}], how_known: "Iranica. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Baladhuri"}], how_known: "The pages read. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "Baladhuri"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with A and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The history books are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Abbasid court", role: "companion of the caliph al-Mutawakkil", kind: "government or state body", certainty: 0.7, cites: [{source: S1, locator: "nadim"}], how_known: "Iranica."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 426"}], how_known: "The study roster."}
  controversies:
    - {value: "Iranica and the 1911 Britannica disagree on the kunya, the birth, and the cause of death.", certainty: 0.7, cites: [{source: S1, locator: "Abu'l-Hasan"}, {source: S2, locator: "Persian by birth"}], how_known: "The two reference pages."}
  data_quality_flags:
    - "The birth year is unknown."
    - "The lasting books are undated on the pages used."
    - "Britannica's death-by-baladhur story was not used."
  open_questions:
    - "A creed sentence in Futuh al-Buldan or Ansab al-Ashraf. That could score A."
    - "A composition year for either book."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "C. E. Bosworth, Encyclopaedia Iranica"
    citation: "Bosworth, C. E. Baladhuri, Abu'l-Hasan or Abu Bakr Ahmad b. Yahya b. Jaber. Encyclopaedia Iranica, Vol. III, Fasc. 5, pp. 570-571. Published 15 December 1988. Probably born at Baghdad. Died about 279/892. Futuh al-Buldan. Ansab al-Ashraf. https://www.iranicaonline.org/articles/baladori-abul-hasan/"
    url: "https://www.iranicaonline.org/articles/baladori-abul-hasan/"
    accessed: 2026-12-26
    reliability_note: "A signed scholarly encyclopedia entry. Used for the life, the books, and the court connection. The books themselves were not opened."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions, review]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "G. W. Thatcher, Encyclopaedia Britannica, 1911"
    citation: "Thatcher, G. W. Baladhuri. Encyclopaedia Britannica, 11th edition, 1911. Abu-l-Abbas Ahmad ibn Yahya ibn Jabir al-Baladhuri. Persian by birth. Lived at the court of al-Mutawakkil and al-Musta'in. Died in 892. Futuh ul-Buldan. Ansab ul-Ashraf. https://en.wikisource.org/wiki/1911_Encyclopaedia_Britannica/Baladhuri"
    url: "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Bal%C4%81dhur%C4%AB"
    accessed: 2026-12-26
    reliability_note: "The 1911 Britannica, read on Wikisource. Used where it agrees with Iranica, and named as the alternative where it disagrees. The death-by-drug sentence was not used."
    source_quality: "reference entry"
    used_for: [identity, basics, review]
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

# Al-Baladhuri

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Al-Baladhuri was a ninth-century historian. Iranica says he probably lived in Baghdad and died about 892 [S1]. Futuh al-Buldan and Ansab al-Ashraf are the lasting books [S1]. A and B are unknown. He would not plot. The chart image was not redrawn.

## Life and work

Study in Syria and Iraq, and a place at the Abbasid court [S1].

## Contribution and impact

The lasting books are undated on the pages used.

## Childhood and education

The childhood household is not described. Study with Ibn Sa'd and others [S1].

## Adult working worldview

No creed sentence of his was opened. A and B are unknown. He would not plot.

## Heritage (context only)

Iranica and Britannica disagree on Arab and Persian birth, so the heritage field stays unknown.

## Timing

The first lasting year and the age are unknown.

## Lane B notes (labeled belief model)

The listed work is history [S1]. No circle was scored. Belief, not a finding.

## Open questions

A creed sentence in the books. A composition year.

## Research log

- 2026-12-26: Read Encyclopaedia Iranica and the 1911 Britannica on Wikisource.
