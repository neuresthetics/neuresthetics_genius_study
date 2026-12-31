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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the Memoirs childhood chapter in the web copy. He still says he does not know where he stands, and that he cannot imagine the universe without a guiding principle not bound by physical laws. The AIP exhibit quotes a diary sentence that God is not the ruler of the world. That diary page was not opened, so the sentence is not used. A stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from his Nobel biographical note and the Nobel facts page. The Memoirs say he does not know where he stands on religion, and that he cannot imagine the universe without a guiding principle not bound by physical laws. A stays below the bar. B 3 at 0.5 from the thermonuclear work. Would not plot. Draft, not reviewed."}

identity:
  id: sakharov-andrei
  display_name: "Andrei Sakharov"
  roster:
    canonical_name: "Andrei Sakharov"
    rank: 458
    F: 1
    models: [Gemini]
    band: "single-source (1)"
    status: core
    field: physics-activism
    field_bucket: physics
  full_name: {value: "Andrei Dmitrievich Sakharov", certainty: 0.7, cites: [{source: S2, locator: "Andrei Dmitrievich Sakharov"}], how_known: "The Nobel facts page. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters. The Russian form was not copied here."}
  aliases: []

basics:
  birth:
    date: {value: "1921-05-21", certainty: 1.0, cites: [{source: S1, locator: "21 May 1921"}, {source: S2, locator: "21 May 1921"}], how_known: "His Nobel biographical note and the facts page."}
    place: {value: "Moscow", modern_name: "Moscow, Russia", polity_then: "Soviet Russia", certainty: 0.7, cites: [{source: S2, locator: "Moscow, Russia"}], how_known: "The Nobel facts page. One source."}
  death:
    date: {value: "1989-12-14", certainty: 1.0, cites: [{source: S1, locator: "December 14, 1989"}, {source: S2, locator: "14 December 1989"}], how_known: "The Nobel biographical note and the facts page."}
    place: {value: "Moscow", certainty: 1.0, cites: [{source: S1, locator: "Moscow"}, {source: S2, locator: "Moscow"}], how_known: "Two Nobel pages."}
  first_lasting_contribution_year: {value: 1950, certainty: 0.7, cites: [{source: S1, locator: "1950"}], how_known: "His Nobel note says that in 1950 he and Tamm originated the Soviet work on controlled thermonuclear reaction. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1950"}], how_known: "1950 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S2, locator: "Moscow, Russia"}], how_known: "Russia is Eastern Europe in the region table."}
  region_of_work: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S1, locator: "Lebedev Institute"}], how_known: "Moscow and the secret research centre. Russia is Eastern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "I"}], how_known: "The Nobel note is in his voice."}
  languages_of_work: {value: [Russian], certainty: 0.5, cites: [{source: S1, locator: "Translation from the Russian text"}], how_known: "The Nobel note is a translation from Russian. Held at 0.5."}
  occupations: {value: ["physicist", "human-rights advocate"], certainty: 0.7, cites: [{source: S2, locator: "nuclear physicist"}], how_known: "The Nobel facts page."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["thermonuclear physics", "nuclear weapons"], certainty: 0.7, cites: [{source: S1, locator: "controlled thermonuclear reaction"}], how_known: "The 1950 work. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Soviet work on controlled thermonuclear reaction, with Igor Tamm", year: 1950, kind: theory, lasting: "His Nobel note says great advances have been made in this work.", certainty: 0.7, cites: [{source: S1, locator: "1950"}], how_known: "His Nobel biographical note."}
    - {value: "Implosive magnetic generators, begun at his initiative", year: 1951, kind: invention, lasting: "His Nobel note says that in 1964 the work reached 25 million gauss.", certainty: 0.7, cites: [{source: S1, locator: "1951"}, {source: S1, locator: "1964"}], how_known: "His Nobel biographical note."}
  evidence_of_impact:
    - {value: "Nobel Peace Prize, 1975", kind: "honours in lifetime", certainty: 1.0, cites: [{source: S1, locator: "Nobel"}, {source: S2, locator: "Nobel Peace Prize 1975"}], how_known: "Two Nobel pages. The prize is for human rights, not the physics."}
  major_works:
    - {value: "Progress, Coexistence, and Intellectual Freedom", year: 1968, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1968"}], how_known: "His Nobel note."}
  honours:
    - {value: "Nobel Peace Prize", year: 1975, certainty: 1.0, cites: [{source: S1, locator: "prize"}, {source: S2, locator: "1975"}], how_known: "Two Nobel pages."}
  definition_fit: {value: "clearly meets", rationale: "The thermonuclear work is lasting original physics. The Peace Prize marks the later public work.", certainty: 0.7, cites: [{source: S1, locator: "controlled thermonuclear reaction"}], how_known: "His Nobel note."}

childhood:
  family_religion: {value: "The Memoirs say his mother believed in God, and that his father was not a believer.", certainty: 0.7, cites: [{source: S3, locator: "My mother, like most members of my family, believed in God"}], how_known: "The Memoirs, Lourie translation, read in a web copy. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: "His mother taught him bedtime prayers and took him to confession and communion.", certainty: 0.7, cites: [{source: S3, locator: "confession and communion"}], how_known: "The Memoirs. Childhood."}
  parents_and_household:
    - {value: "His father was a physics teacher and the author of textbooks.", certainty: 0.7, cites: [{source: S1, locator: "teacher of physics"}], how_known: "His Nobel note."}
  household_circumstances: {value: "He grew up in a large communal apartment occupied mostly by his family.", certainty: 0.7, cites: [{source: S1, locator: "communal apartment"}], how_known: "His Nobel note."}
  schooling:
    - {value: "Final school examination with distinction, 1938.", stage: "grammar or secondary school", years: "to 1938", certainty: 0.7, cites: [{source: S1, locator: "1938"}], how_known: "His Nobel note."}
    - {value: "Moscow University, Faculty of Physics, finals with distinction in 1942.", stage: university, years: "1938-1942", certainty: 0.7, cites: [{source: S1, locator: "1942"}], how_known: "His Nobel note."}
  early_mathematics: {value: UNKNOWN, how_known: "The pages read do not state the level before about 18."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "His father was a physics teacher.", certainty: 0.7, cites: [{source: S1, locator: "teacher of physics"}], how_known: "His Nobel note."}
  key_early_reading: []
  childhood_mentors:
    - {value: "His father.", certainty: 0.7, cites: [{source: S1, locator: "My father"}], how_known: "His Nobel note."}
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1950-1964", certainty: 0.7, cites: [{source: S1, locator: "1950"}, {source: S1, locator: "1964"}], how_known: "From the thermonuclear work to the magnetic-field result."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the Memoirs he says he cannot imagine the universe without a source of spiritual warmth that is not bound by physical laws. He does not say how that source stands to the laws.", certainty: 0.7, cites: [{source: S3, locator: "not bound by physical laws"}], how_known: "The Memoirs, read in a web copy of the Lourie translation."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The Memoirs say that at thirteen he no longer believed in God, and that today he does not know where he stands on religion. He also says the sense could be called religious. No code reaches 0.5.", note: "AGNOS was considered. The religious sense is why the code stays below the bar."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: AGNOS, reason: "He says he does not know where he stands. Against: he also says the sense could be called religious."}
    - {code: ATHE, reason: "The age-thirteen sentence. Against: the adult sentence withdraws that certainty."}
    - {code: CHRIST, reason: "Childhood prayers and communion. Not the adult stance."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The Memoirs say he does not know where he stands on religion. He also says he cannot imagine the universe without a source of spiritual warmth that is nonmaterial and not bound by physical laws. That is a stated uncertainty, not a placed God and not a denial. P20: an unsettled locus stays below the bar. Alternative 2 if the guiding principle is a mixed locus.", note: "The adult Memoirs paragraph was the passage checked.", alternatives: [{value: 2, note: "If the guiding principle not bound by physical laws is a locus held beside the refusal of dogma, A is 2. He says he does not know where he stands.", cites: [{source: S3, locator: "I do not know where I stand"}]}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, support: single, cites: [{source: S1, locator: "controlled thermonuclear reaction"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30): the 1950 work is a theory of a thermonuclear reaction, not only a device (P33). No sentence of his was read that says the order of nature has no exceptions. The Memoirs say the spiritual source is not bound by physical laws. That describes the source, not a break in events. P35: the thermonuclear work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the thermonuclear work is read as an exceptionless account, B is 4. The Nobel note does not say that.", cites: [{source: S1, locator: "1950"}]}, {value: 2, note: "If a source not bound by physical laws is a live exception in events, B is 2. He does not say that source changes events.", cites: [{source: S3, locator: "not bound by physical laws"}]}], rationale: "Leans LIO, from the work alone: controlled thermonuclear reaction is a result about a natural process. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "He rejects dogma. He does not rank revelation against observation on facts about nature."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements:
    - text: "Today, deep in my heart, I do not know where I stand on religion. I don't believe in any dogma and I dislike official churches, especially those closely tied to the state, those of a predominantly ceremonial character, or those tainted by fanaticism and intolerance. And yet I am unable to imagine the universe and human life without some guiding principle, without a source of spiritual “warmth” that is nonmaterial and not bound by physical laws. Probably this sense of things could be called “religious.”"
      cites: [{source: S3, locator: "I do not know where I stand"}]
      date: "1990"
      context: "Memoirs, the childhood chapter, after the sentence that at thirteen he no longer believed in God. Lourie translation."
      axes: [A_locus]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read in a web copy of the Knopf translation. The printed page was not compared."
    - text: "Moved by the spirit of the times and by my father's subtle influence, I decided at the age of thirteen that I no longer believed in God."
      cites: [{source: S3, locator: "age of thirteen"}]
      date: "1990"
      context: "The same chapter. A retrospective sentence about age thirteen, not the adult stance."
      axes: [A_locus]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Childhood and adolescence, not scored as the adult locus (P29)."
  changes_over_life:
    - {value: "At thirteen he decided he no longer believed in God. In the Memoirs he says he does not know where he stands, and that the sense could be called religious.", certainty: 0.7, cites: [{source: S3, locator: "age of thirteen"}, {source: S3, locator: "I do not know where I stand"}], how_known: "The Memoirs. The adult paragraph is the one used."}
  coder_notes: "Coder's call: A stays below the bar because the adult sentence says he does not know where he stands. B is 3 at 0.5 from the thermonuclear work. He would not plot."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The Memoirs say his mother's surname points to Russified Greek ancestors.", certainty: 0.7, cites: [{source: S3, locator: "Russified Greeks"}], how_known: "The Memoirs. Context only."}
  religious_heritage_by_birth: {value: "A priestly family on his father's side, and a believing mother.", certainty: 0.7, cites: [{source: S3, locator: "priest in the village of Vyezdnoe"}], how_known: "The Memoirs. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "The Memoirs mention confession and communion. Baptism was not stated in the pages read."}
  childhood_catechism: {value: "Bedtime prayers taught by his mother.", certainty: 0.7, cites: [{source: S3, locator: "Our Father"}], how_known: "The Memoirs. Context only."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1950-1964", certainty: 0.7, cites: [{source: S1, locator: "1950"}, {source: S1, locator: "1964"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 29, certainty: 0.7, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1950"}], how_known: "1950 minus 1921 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is 3 only from the work, at 0.5. No own statement of a lawful order was scored."}
  lio_views_relative_to_major_work: {value: "unclear", certainty: 0.5, cites: [{source: S3, locator: "I do not know where I stand"}], how_known: "The Memoirs were published in 1990, after the span. No LIO-type view was scored at 0.7."}
  worldview_during_major_work: {value: "The Memoirs paragraph is the adult account. It says he does not know where he stands.", certainty: 0.7, cites: [{source: S3, locator: "Today, deep in my heart"}], how_known: "The Memoirs."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "unclear", rationale: "The listed work is thermonuclear physics. A geometric form was not dated.", certainty: 0.5, cites: [{source: S1, locator: "1950"}], how_known: "Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "Faculty of Physics"}], how_known: "Lane B only."}
  circle_present: {value: "no", rationale: "He does not identify God with the universe. He says he does not know where he stands.", certainty: 0.7, cites: [{source: S3, locator: "I do not know where I stand"}], how_known: "The Memoirs. Lane B only."}
  reading: "Lane B, as belief, not a finding. An unsettled religious sense is not the labeled circle."
  notes: "The Memoirs are Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Memoirs say he does not know where he stands on religion, and that he dislikes official churches."
  conformity_pressure:
    level: unknown
    evidence: "The pages read document political pressure. They do not document a sanction for religious dissent as such."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is no comparison."

institutions:
  - {value: "Lebedev Institute", role: researcher, years: "from 1945", kind: "research institute", certainty: 0.7, cites: [{source: S1, locator: "Lebedev Institute"}], how_known: "His Nobel note."}
collaborators:
  - {value: "Igor Tamm", relation: "mentor or employer", note: "thermonuclear work", certainty: 0.7, cites: [{source: S1, locator: "I.E. Tamm"}], how_known: "His Nobel note. Tamm is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 458"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Nobel facts page says doctorate 1945. His biographical note says he defended the thesis in 1947. The thesis year was not used as the first lasting year."
    - "The Memoirs were read in a web copy of the Lourie translation."
  open_questions:
    - "A sentence that places the guiding principle, or that says physical events have no exceptions."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Andrei Sakharov"
    citation: "Sakharov, Andrei. Biographical. NobelPrize.org. Born 21 May 1921. Thesis on nuclear physics, 1947. Controlled thermonuclear reaction with Tamm, 1950. Died in Moscow on 14 December 1989. https://www.nobelprize.org/prizes/peace/1975/sakharov/biographical/"
    url: "https://www.nobelprize.org/prizes/peace/1975/sakharov/biographical/"
    accessed: 2026-12-26
    reliability_note: "His Nobel biographical note, translated from Russian, plus the later death line."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: tertiary
    kind: "institutional page"
    author: "NobelPrize.org"
    citation: "Andrei Sakharov – Facts. NobelPrize.org. Born 21 May 1921, Moscow. Died 14 December 1989, Moscow. Nobel Peace Prize 1975. https://www.nobelprize.org/prizes/peace/1975/sakharov/facts/"
    url: "https://www.nobelprize.org/prizes/peace/1975/sakharov/facts/"
    accessed: 2026-12-26
    reliability_note: "The Nobel facts page. Used for the full name and to corroborate the dates."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Andrei Sakharov, translated by Richard Lourie"
    year: 1990
    citation: "Sakharov, Andrei. Memoirs. Translated by Richard Lourie. New York: Knopf, 1990. Web copy: https://scilib-physics.narod.ru/CAXAPOB/sakharov_en.htm. The childhood chapter: age thirteen, and 'I do not know where I stand on religion.'"
    url: "https://scilib-physics.narod.ru/CAXAPOB/sakharov_en.htm"
    accessed: 2026-12-26
    reliability_note: "An unofficial web copy of the Knopf translation. The printed page was not compared."
    source_quality: "unofficial web copy"
    used_for: [childhood, worldview, heritage, timing]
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

# Andrei Sakharov

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Andrei Sakharov was born on 21 May 1921 and died in Moscow on 14 December 1989 [S1] [S2]. With Igor Tamm he worked on controlled thermonuclear reaction [S1]. In the Memoirs he says he does not know where he stands on religion, and that he cannot imagine the universe without a guiding principle not bound by physical laws [S3]. A stays below the bar. B is 3 at 0.5 from the thermonuclear work. He would not plot. The chart image was not redrawn.

## Life and work

Moscow University, the Lebedev Institute, and the weapons work [S1]. He died in Moscow [S2].

## Contribution and impact

The span used is 1950 to 1964. The coarse band is 20c_late. The Peace Prize is 1975 [S2].

## Childhood and education

Home lessons, then Moscow University [S1]. His mother taught him prayers [S3].

## Adult working worldview

He says he does not know where he stands on religion [S3]. A stays below the bar. B is 3 at 0.5 from the thermonuclear work. He would not plot.

## Heritage (context only)

The Memoirs describe a believing mother and a priestly family on the father's side [S3]. Context only.

## Timing

He was 29 in 1950 [S1]. No axis is scored at 3 or 4 above 0.5.

## Lane B notes (labeled belief model)

The thermonuclear work is physics [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places the guiding principle, or that says physical events have no exceptions.

## Research log

- 2026-12-26: Read the Nobel biographical note, the Nobel facts page, and the childhood chapter of the Memoirs in a web copy. A stays below the bar. B is 3 at 0.5. The chart image was not redrawn.
- 2026-12-31: Re-read the Memoirs paragraph. The AIP diary quotation was not opened in the diary. A stays below the bar. He would not plot.
