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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Meyerhof and Schacht translation of the Theologus Autodidactus. The sentences that God is neither inside nor outside the world are the hero Kamil's reasoning inside the novel. Fiction does not score A (P42). A stays unknown. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Encyclopedia.com entry. A UNKNOWN: the entry calls his religion Islam, and no confession of his was opened. B 3 at 0.5 from the pulmonary circulation (P35). Would not plot. Draft, not reviewed."}

identity:
  id: ibn-al-nafis
  display_name: "Ibn al-Nafis"
  roster:
    canonical_name: "Ibn al-Nafis"
    rank: 317
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Ala al-Din Abu al-Hasan Ali ibn Abi al-Hazm al-Qurashi", certainty: 0.5, cites: [{source: S1, locator: "IBN AL-NAFIS"}], how_known: "The Encyclopedia.com heading, with the OCR marks read as far as the page allows. The name form is held at 0.5 because the page text is damaged.", alternatives: [{value: "Ibn al-Nafis", note: "The short form used by the roster.", cites: [{source: S2, locator: "Ibn al-Nafis"}]}]}
  native_name: {value: UNKNOWN, how_known: "The page read is English."}
  aliases:
    - {name: "Ibn an-Nafis", kind: transliteration, cites: [{source: S1, locator: "Ibn al-Nafis"}]}

basics:
  birth:
    date: {value: UNKNOWN, how_known: "The entry says he was born in the thirteenth century, near Damascus, and that at death he had reached about eighty lunar years. No birth year was given."}
    place: {value: "al-Qurashiyya, near Damascus", modern_name: "near Damascus, Syria", polity_then: "Ayyubid Syria", certainty: 0.5, cites: [{source: S1, locator: "al-Qurashiyya"}], how_known: "The entry. The polity is held at 0.5 because the birth year is unknown.", alternatives: [{value: "Qarash, beyond the Oxus", note: "The entry says other authorities derive the nisba from a village beyond the Oxus.", cites: [{source: S1, locator: "Oxus"}]}]}
  death:
    date: {value: "1288-12-17", certainty: 0.7, cites: [{source: S1, locator: "17 December 1288"}], how_known: "The entry. One source. The Hijri date given is 21 Dhu al-Qada 687."}
    place: {value: "Cairo", modern_name: "Cairo, Egypt", certainty: 0.7, cites: [{source: S1, locator: "Cairo"}], how_known: "The entry. One source."}
  first_lasting_contribution_year: {value: 1242, certainty: 0.5, cites: [{source: S1, locator: "1242"}], how_known: "The entry says a manuscript of the anatomy commentary fixes a terminus ante quem of 1242 for the account of the lesser circulation. The year is held at 0.5 because it is a terminus, not a stated composition year."}
  era_bucket: {value: "500 to 1399", certainty: 0.5, cites: [{source: S1, locator: "1242"}], how_known: "1242 is in this bucket (P2). The year is held at 0.5."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.5, cites: [{source: S1, locator: "Damascus"}], how_known: "Syria is Middle East and North Africa. Held at 0.5 because the birthplace itself is disputed."}
  region_of_work: {value: "Middle East and North Africa", certainty: 0.7, cites: [{source: S1, locator: "Damascus"}, {source: S1, locator: "Cairo"}], how_known: "Damascus and Cairo. Both are Middle East and North Africa."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The entry uses he."}
  languages_of_work: {value: [Arabic], certainty: 0.7, cites: [{source: S1, locator: "Kitab"}], how_known: "The book titles given are Arabic."}
  occupations: {value: ["physician", "jurist", "teacher"], certainty: 0.7, cites: [{source: S1, locator: "medicine"}, {source: S1, locator: "fiqh"}], how_known: "The entry."}

contribution:
  primary_domain: medicine
  era_bucket: medieval
  fields: {value: ["pulmonary circulation", "anatomy commentary", "medicine"], certainty: 0.5, cites: [{source: S1, locator: "1242"}, {source: S1, locator: "1288"}], how_known: "From the 1242 terminus to his death in 1288. The coarse band is medieval. Certainty 0.5 because the start year is a terminus."}
  lasting_original_contributions:
    - {value: "The account of the pulmonary circulation, in the Commentary on Anatomy in the Canon of Ibn Sina", year: 1242, kind: discovery, lasting: "The entry says this book gives the earliest known account of the pulmonary blood circulation, and that a manuscript fixes a terminus ante quem of 1242.", certainty: 0.5, cites: [{source: S1, locator: "pulmonary blood circulation"}], how_known: "The entry quotes the account in English. The Arabic was not opened. He is a scientist under P30: the lasting work is a result about the movement of blood."}
  evidence_of_impact:
    - {value: "The entry says the account predates the published accounts of Servetus and Colombo by three centuries.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "Servetus"}], how_known: "The entry."}
  major_works:
    - {value: "Commentary on Anatomy in the Canon", year: 1242, kind: book, certainty: 0.5, cites: [{source: S1, locator: "1242"}], how_known: "The entry. The year is the terminus."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The pulmonary circulation is lasting original work in medicine. The entry marks the priority.", certainty: 0.7, cites: [{source: S1, locator: "earliest known account"}], how_known: "The entry."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The entry does not name the household religion of childhood."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "The birthplace is given, with a dispute about the nisba. The household is not described."}
  schooling:
    - {value: "Medicine at the Nuri Hospital in Damascus. A teacher named is al-Dakhwar.", stage: other, certainty: 0.7, cites: [{source: S1, locator: "Nuri Hospital"}], how_known: "The entry. The years are not given."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Muhadhdhab al-Din al-Dakhwar, named as a teacher.", certainty: 0.7, cites: [{source: S1, locator: "al-Dakhwar"}], how_known: "The entry."}
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1242-1288", certainty: 0.5, cites: [{source: S1, locator: "1242"}, {source: S1, locator: "1288"}], how_known: "From the terminus of the anatomy commentary to his death. The start year is held at 0.5."}
  nominal_affiliations:
    - {value: "The entry says he lectured on fiqh at the Masruriyya school, and that al-Subki includes him among Shafi'i scholars.", certainty: 0.7, cites: [{source: S1, locator: "Shafi"}], how_known: "The entry. A school of law is not a confession of his own words."}
  self_described_science_religion_relation: {value: "The entry says he tells us that his religion and his mercy toward animals prevented him from practicing anatomy. The Arabic was not opened.", certainty: 0.5, cites: [{source: S1, locator: "prevented him from practicing anatomy"}], how_known: "The entry's report of his words. Held at 0.5 because the sentence was not opened in his text."}
  primary_system: {value: UNKNOWN, how_known: "Checked the Encyclopedia.com entry. It calls his religion Islam, and it reports that religion prevented anatomy. No confession of his was opened. A reported religion is not scored as his code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ISLAM, reason: "The entry calls his religion Islam, and names Shafi'i law. His own confession was not opened. Not scored."}
    - {code: CLASS_THEISM, reason: "Not stated in his words on the page used."}
    - {code: ATHE, reason: "Against: the entry reports a religion."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the Encyclopedia.com entry. It does not quote a sentence of his that says where God is, or that there is no God. The Meyerhof and Schacht translation, read on 2026-12-31, gives Kamil's conclusion that Allah is neither inside nor outside the world. That is a character in a novel, not scored (P42).", cites: [{source: S3, locator: "neither inside nor outside the world"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "no passage between these two cavities"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30). The quoted account says the blood must pass by way of the lung, because there is no passage through the septum. That is a result about the body. No sentence was read that says the order of nature has no exceptions or names one exception. P35: the circulation is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the account is read as an exceptionless account of that circulation, B is 4. The entry does not say that.", cites: [{source: S1, locator: "must, therefore"}]}], rationale: "Leans LIO, from the work alone: the blood moves by a stated path through the lung. Not a statement that events have no exceptions, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "The entry quotes him: in determining the use of each organ he will rely on verified examinations, whether or not the opinion agrees with predecessors. That ranks examination against earlier books. It does not rank revelation against observation. The Arabic was not opened.", note: "The examination sentence was the passage checked."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The circulation is one bodily path. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "But there is no passage between these two cavities, the substance of the heart there being impermeable. It neither contains a visible passage, as some people have thought, nor does it contain an invisible passage which would permit the passage of blood, as Galen thought."
      cites: [{source: S1, locator: "no passage between these two cavities"}]
      context: "The Encyclopedia.com entry's English quotation from the Commentary on the Canon, on the path of the blood."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "Read in the reference entry's English. The Arabic was not opened. Used as the work behind the P35 score, not as a no-exception claim."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay unknown. The entry's Islam line is not his confession. Coder's call: B 3 at 0.5 from the circulation. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The nisba is disputed. No further label was taken."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1242-1288", certainty: 0.5, cites: [{source: S1, locator: "1242"}, {source: S1, locator: "1288"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The birth year is unknown, so the age cannot be computed."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work. No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored B is an inference. A is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the entry"}], how_known: "The page read."}
  worldview_during_major_work: {value: "No confession of his on God was opened for the span.", certainty: 0.7, cites: [{source: S1, locator: "the entry"}], how_known: "The page read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work traces a path of the blood through the lung.", certainty: 0.7, cites: [{source: S1, locator: "pulmonary"}], how_known: "The entry. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Nuri Hospital"}], how_known: "The medical study is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was opened that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the entry"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A circulation with the locus unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The entry's religion line is not a Lane B finding."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Encyclopedia.com entry calls his religion Islam and names Shafi'i law. No confession in his own words was opened."
  conformity_pressure:
    level: unknown
    evidence: "The entry reports that religion prevented him from anatomy. That is a stated legal and religious limit on a practice, reported by the entry. It was not coded as a sanction for dissent, because his own sentence was not opened."
  practice_gap:
    gap: unknown
    evidence: "No stated affiliation in his own words to compare."

institutions:
  - {value: "Nuri Hospital, Damascus", role: "student and practitioner of medicine", kind: other, certainty: 0.7, cites: [{source: S1, locator: "Nuri Hospital"}], how_known: "The entry."}
  - {value: "Masruriyya School, Cairo", role: "lecturer on fiqh", kind: "religious body", certainty: 0.7, cites: [{source: S1, locator: "Masruriyya"}], how_known: "The entry."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 317"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on one Encyclopedia.com entry, and the page text is damaged in places."
    - "The birth year is unknown."
    - "The anatomy commentary was read only in the entry's English quotation."
  open_questions:
    - "A confession of his on God. That could score A."
    - "Open the anatomy commentary in Arabic for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Encyclopedia.com. 'Ibn al-Nafis.' Born al-Qurashiyya, near Damascus, thirteenth century. Died Cairo, 17 December 1288. Pulmonary circulation, terminus ante quem 1242. https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/ibn-al-nafis"
    url: "https://www.encyclopedia.com/science/dictionaries-thesauruses-pictures-and-press-releases/ibn-al-nafis"
    accessed: 2026-12-26
    reliability_note: "A reference entry. One source for the life facts. The page text is damaged, so the full name and the birthplace stay at 0.5. Used for the life and the quoted anatomy passage."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions]
  - id: S2
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [identity, review]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Ibn al-Nafis; translated by Max Meyerhof and Joseph Schacht"
    year: 1968
    citation: "Ibn al-Nafis. The Theologus Autodidactus. Edited and translated by Max Meyerhof and Joseph Schacht. Oxford: Clarendon Press, 1968. Read as a web PDF. The hero Kamil concludes that Allah is neither inside nor outside the world. https://islamtheologyscience.wordpress.com/wp-content/uploads/2012/09/theologus-autodidactus-of-ibn-al-nafis.pdf"
    url: "https://islamtheologyscience.wordpress.com/wp-content/uploads/2012/09/theologus-autodidactus-of-ibn-al-nafis.pdf"
    accessed: 2026-12-31
    reliability_note: "A scholarly translation of his novel. The God sentences are the hero's. Not used to score A (P42)."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Ibn al-Nafis

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Ibn al-Nafis was born near Damascus in the thirteenth century and died on 17 December 1288 in Cairo [S1]. The anatomy commentary gives the pulmonary circulation, with a terminus of 1242 [S1]. No confession of his on God was opened. A is unknown. B is 3 at 0.5 from the work. He would not plot. The chart image was not redrawn.

## Life and work

Damascus and Cairo [S1].

## Contribution and impact

The span used is 1242 to 1288. The coarse band is medieval.

## Childhood and education

Medicine at the Nuri Hospital [S1]. The household religion was not stated.

## Adult working worldview

No confession of his on God was opened. A is unknown. The circulation supports B 3 at 0.5. He would not plot.

## Heritage (context only)

No heritage line was taken from the page used.

## Timing

The birth year is unknown, so the age at the first lasting work is unknown. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work traces a path of the blood [S1]. No circle was scored. Belief, not a finding.

## Open questions

A confession of his on God. The Arabic commentary.

## Research log

- 2026-12-31: Read the Meyerhof and Schacht translation of the theological novel. The locus sentences are the hero's. A stays unknown.
- 2026-12-26: Read the Encyclopedia.com entry. The Arabic commentary was not opened.
