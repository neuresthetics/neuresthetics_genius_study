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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Gaudí Club reprint of Mosén Gil Parés, from El Propagador, June 1927. Parés reports that Gaudí said God had given him the grace to see things clearly, and that in adversity he said God wants it and that a Providence watches over us. Those are the chaplain's reports of his words. Reported speech does not score A alone. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica biography, read in a 2022 archive copy. A BELOW_THRESHOLD: the article says he became increasingly pious and was on his way to vespers, and it quotes no sentence of his on God. B UNKNOWN: architecture is not a theory of natural systems. Would not plot. Draft, not reviewed."}

identity:
  id: gaudi-antoni
  display_name: "Antoni Gaudi"
  roster:
    canonical_name: "Antoni Gaudi"
    rank: 469
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: architecture
    field_bucket: arts
  full_name: {value: "Antoni Gaudi i Cornet", certainty: 0.7, cites: [{source: S1, locator: "Antoni Gaudi i Cornet"}], how_known: "The Britannica biography. One source."}
  native_name: {value: UNKNOWN, how_known: "The page read is English. The Catalan form is given in Latin letters."}
  aliases:
    - {name: "Antonio Gaudi y Cornet", kind: other, cites: [{source: S1, locator: "Antonio Gaudi y Cornet"}]}

basics:
  birth:
    date: {value: "1852-06-25", certainty: 0.7, cites: [{source: S1, locator: "June 25, 1852"}], how_known: "The Britannica biography. One source."}
    place: {value: "Reus, Spain", modern_name: "Reus, Spain", polity_then: "Spain", certainty: 0.7, cites: [{source: S1, locator: "Reus"}], how_known: "The Britannica biography. One source."}
  death:
    date: {value: "1926-06-10", certainty: 0.7, cites: [{source: S1, locator: "June 10, 1926"}], how_known: "The Britannica biography. One source."}
    place: {value: "Barcelona", modern_name: "Barcelona, Spain", certainty: 0.7, cites: [{source: S1, locator: "Barcelona"}], how_known: "The Britannica biography. One source."}
  first_lasting_contribution_year: {value: 1883, certainty: 0.7, cites: [{source: S1, locator: "1883"}], how_known: "The article says he was commissioned to build the church of the Holy Family in 1883. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1883"}], how_known: "1883 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Spain"}], how_known: "Spain is Southern Europe."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Barcelona"}], how_known: "Barcelona. Spain is Southern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [Catalan], certainty: 0.5, cites: [{source: S1, locator: "Catalan architect"}], how_known: "Inferred from the Catalan identification. Held at 0.5."}
  occupations: {value: ["architect"], certainty: 0.7, cites: [{source: S1, locator: "architect"}], how_known: "The Britannica biography."}

contribution:
  primary_domain: architecture
  era_bucket: 20c_early
  fields: {value: ["architecture", "Sagrada Familia", "equilibrated structure"], certainty: 0.7, cites: [{source: S1, locator: "1883"}, {source: S1, locator: "1926"}], how_known: "From the 1883 commission to his death in 1926. Counting 1883 through 1926, more years fall in 1900-1949 than in 1850-1899, so the coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "The Expiatory Temple of the Holy Family, and the equilibrated structures of his later Barcelona buildings", year: 1883, kind: work, lasting: "The article says much of his career was occupied with the Sagrada Familia, and that by the 1960s he came to be revered for the imagination of his designs.", certainty: 0.7, cites: [{source: S1, locator: "Sagrada Familia"}], how_known: "The Britannica biography."}
  evidence_of_impact:
    - {value: "The article says the uncompleted church was consecrated as a basilica in 2010.", kind: "institutional or technological lineage", certainty: 0.7, cites: [{source: S1, locator: "2010"}], how_known: "The Britannica biography."}
  major_works:
    - {value: "Expiatory Temple of the Holy Family", year: 1883, kind: artwork, certainty: 0.7, cites: [{source: S1, locator: "1883"}], how_known: "The Britannica biography. The start year is the commission."}
    - {value: "Casa Mila", year: 1905, kind: artwork, certainty: 0.7, cites: [{source: S1, locator: "1905-10"}], how_known: "The Britannica biography."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The buildings are lasting original work. The article marks the later reverence.", certainty: 0.7, cites: [{source: S1, locator: "revered"}], how_known: "The Britannica biography."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The article does not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "The youngest of five children. His father was one of a long line of coppersmiths.", certainty: 0.7, cites: [{source: S1, locator: "coppersmiths"}], how_known: "The Britannica biography."}
  household_circumstances: {value: "Of humble origins, born in Reus.", certainty: 0.7, cites: [{source: S1, locator: "humble origins"}], how_known: "The Britannica biography."}
  schooling:
    - {value: "Provincial School of Architecture in Barcelona, graduated 1878.", stage: university, years: "to 1878", certainty: 0.7, cites: [{source: S1, locator: "1878"}], how_known: "The Britannica biography."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1883-1926", certainty: 0.7, cites: [{source: S1, locator: "1883"}, {source: S1, locator: "1926"}], how_known: "From the church commission to his death."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not quote a sentence of his on how building stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Checked the Britannica biography. It says that working on the church he became increasingly pious, and that he was on his way to vespers when he was struck. Those are practice. No confession of his was quoted.", note: "CHRIST is the lead, and it is not scored."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The piety and the vespers. Not his sentence. Not scored."}
    - {code: ATHE, reason: "Against: the article describes increasing piety."}
    - {code: CLASS_THEISM, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The article says he became increasingly pious and was going to vespers. It does not quote a sentence of his that says where God is. The evidence is present and stays below the bar.", note: "The piety sentences were the passages checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is an architect. The buildings are not a theory or result about physical or natural systems (P30, P33). No statement on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements: []
  changes_over_life:
    - {value: "The article says that working on the church he became increasingly pious, and that after 1910 he abandoned virtually all other work.", certainty: 0.7, cites: [{source: S1, locator: "increasingly pious"}], how_known: "The Britannica biography. Practice, not a scored change of locus."}
  coder_notes: "Coder's call: A and the code stay below the bar. Piety and vespers are not a locus. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The article calls him a Catalan architect.", certainty: 0.7, cites: [{source: S1, locator: "Catalan"}], how_known: "The Britannica biography. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1883-1926", certainty: 0.7, cites: [{source: S1, locator: "1883"}, {source: S1, locator: "1926"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 31, certainty: 0.7, cites: [{source: S1, locator: "1852"}, {source: S1, locator: "1883"}], how_known: "1883 minus 1852."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar and B is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "The article describes increasing piety. No sentence of his on God was quoted.", certainty: 0.7, cites: [{source: S1, locator: "increasingly pious"}], how_known: "The Britannica biography."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work uses helicoidal piers, hyperboloid vaults, and equilibrated structure.", certainty: 0.7, cites: [{source: S1, locator: "helicoidal piers"}], how_known: "The Britannica biography. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1878"}], how_known: "The architecture training is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The page read. Lane B only."}
  reading: "Lane B, as belief, not a finding. An architect with A below the bar and B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The buildings are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Britannica biography describes piety and vespers. It does not quote a stated adult affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The article does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Provincial School of Architecture, Barcelona", role: "student, graduated 1878", kind: university, years: "to 1878", certainty: 0.7, cites: [{source: S1, locator: "Provincial School of Architecture"}], how_known: "The Britannica biography."}
  - {value: "Expiatory Temple of the Holy Family", role: "architect", kind: other, years: "from 1883", certainty: 0.7, cites: [{source: S1, locator: "1883"}], how_known: "The Britannica biography."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 469"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on one Britannica biography, read in a 2022 archive copy."
    - "No sentence of his on God was quoted."
    - "The roster spelling is Gaudi, without the accent."
  open_questions:
    - "A sentence of his on God. That could score A."
    - "A collected comment of his on nature, if one bears on B."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Antoni Gaudi.' Biography. Born 25 June 1852, Reus. Died 10 June 1926, Barcelona. Sagrada Familia from 1883. Archive copy of 27 February 2022. https://web.archive.org/web/20220227034347/https://www.britannica.com/biography/Antoni-Gaudi"
    url: "https://web.archive.org/web/20220227034347/https://www.britannica.com/biography/Antoni-Gaudi"
    accessed: 2026-12-26
    reliability_note: "A Britannica biography, read in an archive copy. One source for the life facts, so those stay at 0.7. Used for the life and the work. The piety lines are not used as his own words."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, heritage]
  - id: S2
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

# Antoni Gaudi

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Antoni Gaudi was born on 25 June 1852 in Reus and died on 10 June 1926 in Barcelona [S1]. Much of his career was the church of the Holy Family [S1]. The article describes increasing piety and quotes no sentence of his on God. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Reus, Barcelona, and the Sagrada Familia [S1].

## Contribution and impact

The span used runs from the 1883 commission to his death in 1926. The coarse band is 20c_early.

## Childhood and education

A coppersmith family and the Barcelona architecture school [S1]. The household religion was not stated.

## Adult working worldview

The article describes piety and vespers. No sentence of his on God was quoted. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The article calls him a Catalan architect [S1]. Context only.

## Timing

The age at the first lasting work is 31. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work uses geometric structure [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. A collected comment of his on nature.

## Research log

- 2026-12-26: Read the Britannica biography in a 2022 archive copy.
- 2026-12-31: Read Parés on Gaudí's reported words about grace and Providence. Reported speech. A stays below the bar.
