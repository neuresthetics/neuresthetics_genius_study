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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica and a Le Temps review of the ego-histoires. A BELOW_THRESHOLD: the 1983 text, as quoted, refuses the word unbeliever and does not place God. B UNKNOWN: the listed work is history. Would not plot. Draft, not reviewed."}

identity:
  id: duby-georges
  display_name: "Georges Duby"
  roster:
    canonical_name: "Georges Duby"
    rank: 736
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Georges Michel Claude Duby", certainty: 0.7, cites: [{source: S1, locator: "Georges Michel Claude Duby"}], how_known: "Britannica. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1919-10-07", certainty: 0.7, cites: [{source: S1, locator: "October 7, 1919"}], how_known: "Britannica. One source."}
    place: {value: "Paris, France", modern_name: "Paris, France", polity_then: "France", certainty: 0.7, cites: [{source: S1, locator: "Paris, France"}], how_known: "Britannica. One source."}
  death:
    date: {value: "1996-12-03", certainty: 0.7, cites: [{source: S1, locator: "December 3, 1996"}], how_known: "Britannica. One source."}
    place: {value: "near Aix-en-Provence", modern_name: "near Aix-en-Provence, France", certainty: 0.7, cites: [{source: S1, locator: "near Aix-en-Provence"}], how_known: "Britannica. One source. The commune is not named."}
  first_lasting_contribution_year: {value: 1953, certainty: 0.7, cites: [{source: S1, locator: "1953"}], how_known: "La Société aux XIe et XIIe siècles dans la région mâconnaise, 1953. Britannica. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1953"}], how_known: "1953 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "France"}], how_known: "France is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Collège de France"}], how_known: "The later chair is in Paris. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he received"}], how_known: "Britannica uses he."}
  languages_of_work: {value: [French], certainty: 0.5, cites: [{source: S1, locator: "La Société aux XIe et XIIe siècles"}], how_known: "The books named are in French. Held at 0.5."}
  occupations: {value: ["historian"], certainty: 0.7, cites: [{source: S1, locator: "historian"}], how_known: "Britannica."}

contribution:
  primary_domain: history
  era_bucket: 20c_late
  fields: {value: ["medieval history", "history of mentalities", "Annales"], certainty: 0.7, cites: [{source: S1, locator: "1953"}, {source: S1, locator: "1981"}], how_known: "From the Mâconnais dissertation to The Knight, the Lady and the Priest. The window sits in 20c_late."}
  lasting_original_contributions:
    - {value: "La Société aux XIe et XIIe siècles dans la région mâconnaise", year: 1953, kind: work, lasting: "Britannica calls it his most important work.", certainty: 0.7, cites: [{source: S1, locator: "most important work"}], how_known: "Britannica. The book was not opened."}
    - {value: "Rural Economy and Country Life in the Medieval West", year: 1962, kind: work, lasting: "Britannica says the book confirmed his standing among medieval historians.", certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "Britannica. The book was not opened."}
    - {value: "The Three Orders: Feudal Society Imagined", year: 1978, kind: work, lasting: "Britannica says the book contributed to his election to the French Academy.", certainty: 0.7, cites: [{source: S1, locator: "1978"}], how_known: "Britannica. The book was not opened."}
    - {value: "The Knight, the Lady and the Priest", year: 1981, kind: work, lasting: "Britannica names the book among his important works.", certainty: 0.7, cites: [{source: S1, locator: "1981"}], how_known: "Britannica. The book was not opened."}
  evidence_of_impact:
    - {value: "Elected to the French Academy in 1987.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "1987"}], how_known: "Britannica."}
  major_works:
    - {value: "La Société aux XIe et XIIe siècles dans la région mâconnaise", year: 1953, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1953"}], how_known: "Britannica."}
    - {value: "The Three Orders: Feudal Society Imagined", year: 1978, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1978"}], how_known: "Britannica."}
    - {value: "The Knight, the Lady and the Priest", year: 1981, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1981"}], how_known: "Britannica."}
  honours:
    - {value: "Member of the French Academy, 1987.", certainty: 0.7, cites: [{source: S1, locator: "French Academy"}], how_known: "Britannica."}
  definition_fit: {value: "clearly meets", rationale: "The Mâconnais study and The Three Orders are lasting original work in medieval history.", certainty: 0.7, cites: [{source: S1, locator: "influential historians"}], how_known: "Britannica."}

childhood:
  family_religion: {value: "Le Temps, quoting the 1983 ego-histoire, says the mother was vaguely believing, of a religion rather Merovingian and frivolous.", certainty: 0.5, cites: [{source: S2, locator: "vaguement croyante"}], how_known: "A newspaper review quoting the memoir. The book was not opened. Held at 0.5."}
  family_religious_practice: {value: UNKNOWN, how_known: "The pages used do not describe household practice beyond the mother's religion."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Le Temps says the childhood was shut in a tight Paris. That is a place, not a full household description."}
  schooling:
    - {value: "Lycée in Mâcon.", stage: grammar or secondary school, certainty: 0.7, cites: [{source: S1, locator: "lycée in Mâcon"}], how_known: "Britannica."}
    - {value: "Faculté des Lettres at Lyon.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Lyon"}], how_known: "Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [French], certainty: 0.5, cites: [{source: S1, locator: "Paris"}], how_known: "Inferred from the birthplace. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1953-1981", certainty: 0.7, cites: [{source: S1, locator: "1953"}, {source: S1, locator: "1981"}], how_known: "From the Mâconnais dissertation to The Knight, the Lady and the Priest."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how history stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Le Temps quotes the 1983 ego-histoire: he still refuses to call himself an unbeliever. That is a refusal of a label. It does not confess a God, and it does not deny one. The book was not opened. The code stays below the bar.", note: "ATHE was considered. The refusal of the word unbeliever is why it was not scored."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "The inherited indifference to religion, and the criticism of priests. He refuses the word unbeliever. Not scored."}
    - {code: AGNOS, reason: "The refusal to call himself an unbeliever. He does not say he suspends judgment. Not scored."}
    - {code: CHRIST, reason: "Not stated as his own confession. The medieval Church is his subject."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The quoted sentence refuses the word unbeliever. It does not say where God is, or that there is no God. The evidence stays below the bar.", note: "The 1983 sentence, as quoted by Le Temps, was the passage checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of history. No sentence of his on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. He would not plot."}
  statements:
    - text: "se refuse aujourd'hui encore à se dire incroyant"
      cites: [{source: S2, locator: "incroyant"}]
      date: "1983"
      context: "Quoted by Le Temps from the 1983 ego-histoire, in a paragraph on the mother's indifference to religion and his criticism of priests."
      axes: [A_locus]
      kind: autobiography
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "The book was not opened. The sentence refuses a label. It is why A stays below the bar."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. Refusing the word unbeliever is not a locus. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Le Temps says the father was a Bressan of Paris and the mother a Parisian transplanted from Alsace. That is family origin, and it is not used as a worldview code."}
  religious_heritage_by_birth: {value: "The quoted memoir calls the mother vaguely believing.", certainty: 0.5, cites: [{source: S2, locator: "vaguement croyante"}], how_known: "Le Temps. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1953-1981", certainty: 0.7, cites: [{source: S1, locator: "1953"}, {source: S1, locator: "1981"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 34, certainty: 0.7, cites: [{source: S1, locator: "1919"}, {source: S1, locator: "1953"}], how_known: "1953 minus 1919."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar and B is unknown.", certainty: 0.7, cites: [{source: S2, locator: "incroyant"}], how_known: "The pages read."}
  worldview_during_major_work: {value: BELOW_THRESHOLD, how_known: "The quoted sentence refuses the word unbeliever and does not place God."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is history.", certainty: 0.7, cites: [{source: S1, locator: "historian"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "Lyon"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "incroyant"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian whose locus stays below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The memoir sentence is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult church affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Faculté des Lettres, Lyon", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Lyon"}], how_known: "Britannica."}
  - {value: "University of Aix-Marseille", role: "teacher", kind: university, years: "about twenty years", certainty: 0.7, cites: [{source: S1, locator: "Marseilles-Aix-en-Provence"}], how_known: "Britannica."}
  - {value: "Collège de France", role: "professor of the history of medieval societies", kind: university, years: "1970-1993", certainty: 0.7, cites: [{source: S1, locator: "1970"}], how_known: "Britannica."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 736"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The death place is given only as near Aix-en-Provence."
    - "The unbeliever sentence was read in a newspaper quotation, not in the book."
  open_questions:
    - "The 1983 ego-histoire, opened in the book. A fuller sentence could score A."
    - "A sentence of his on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Daniel Francis Callahan"
    citation: "Encyclopaedia Britannica. 'Georges Duby.' Born October 7, 1919, Paris. Died December 3, 1996, near Aix-en-Provence. La Société aux XIe et XIIe siècles dans la région mâconnaise, 1953. The Three Orders, 1978. The Knight, the Lady and the Priest, 1981. French Academy, 1987. https://www.britannica.com/biography/Georges-Duby"
    url: "https://www.britannica.com/biography/Georges-Duby"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia article. The AI Top Questions box was not used (P26). Used for the life dates, the books, and the posts."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: secondary
    kind: other
    author: "Nic Ulmi"
    citation: "Le Temps. 'Georges Duby: le récit de soi, histoire ou roman?' 29 May 2015. Quotes the 1983 ego-histoire: the mother vaguely croyante; he still refuses to call himself incroyant. https://www.letemps.ch/culture/livres/georges-duby-recit-soi-histoire-roman"
    url: "https://www.letemps.ch/culture/livres/georges-duby-recit-soi-histoire-roman"
    accessed: 2026-12-26
    reliability_note: "A signed review. The memoir was not opened. Used for the quoted sentence and the mother's religion."
    source_quality: "other"
    used_for: [childhood, worldview, heritage]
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

# Georges Duby

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Georges Michel Claude Duby was born on 7 October 1919 in Paris and died on 3 December 1996 near Aix-en-Provence [S1]. The Mâconnais dissertation appeared in 1953 [S1]. A quoted sentence refuses the word unbeliever [S2]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Lyon, Aix, and the Collège de France [S1].

## Contribution and impact

The span used is 1953-1981. The coarse band is 20c_late.

## Childhood and education

A lycée in Mâcon and the Faculté des Lettres at Lyon [S1]. The quoted memoir calls the mother vaguely believing [S2].

## Adult working worldview

The quoted sentence refuses the word unbeliever [S2]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The mother's religion is the heritage line [S2]. Context only.

## Timing

The age at the first lasting work is 34. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history [S1]. No circle was scored. Belief, not a finding.

## Open questions

The ego-histoire opened in the book. A sentence on whether events have exceptions.

## Research log

- 2026-12-26: Read the Britannica article and the Le Temps review.
