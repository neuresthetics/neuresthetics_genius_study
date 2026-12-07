---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-07)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-07
  last_updated: 2026-12-07
  change_log:
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created. Posts from the Institute for Advanced Study page. God and the laws from his Templeton address as printed on Edge.org, May 2000. Birth year not on those pages. primary_system PANENT at 0.7. A 2 at 0.5 (alt BELOW_THRESHOLD). B 3 at 0.7 (alt 2). D 2 at 0.7. E 4 at 0.7. C BELOW_THRESHOLD. mid_basin BELOW_THRESHOLD. Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: dyson-freeman
  display_name: "Freeman Dyson"
  roster:
    canonical_name: "Freeman Dyson"
    rank: 299
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Freeman J. Dyson", certainty: 0.7, cites: [{source: S2, locator: "heading"}], how_known: "The Institute page gives Freeman J. Dyson. It does not expand the initial."}
  native_name: {value: UNKNOWN, how_known: "The English name is the one on the pages."}
  aliases:
    - {name: "Freeman J. Dyson", kind: other}

basics:
  birth:
    date: {value: UNKNOWN, how_known: "The Institute page and the Edge text of the speech do not give a birth year."}
    place: {value: UNKNOWN, how_known: "Not stated."}
  death:
    date: {value: UNKNOWN, how_known: "The Institute page lists him as emeritus through February 2020 and links a June 2020 remembrance. It does not state a death date on the page read."}
    place: {value: UNKNOWN, how_known: "Not stated."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "The Institute page says his work on quantum electrodynamics marked an epoch and does not date the papers. He was a member at the Institute in 1948–1949 and a professor at Cornell in 1951–1953. The paper year is not guessed (P39)."}
  era_bucket: {value: UNKNOWN, how_known: "No birth year and no dated first paper. The fine bucket is not filled from the career dates alone (P39)."}
  region_of_birth: {value: UNKNOWN, how_known: "Not stated."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Princeton"}], how_known: "Professor at the Institute for Advanced Study in Princeton from 1953, emeritus to February 2020. Cambridge B.A. 1945 and Birmingham 1949–1951 are earlier and shorter."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "the speech"}], how_known: "The speech and the Institute page."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the speech"}], how_known: "The address is English."}
  occupations: {value: ["physicist", "professor"], certainty: 0.7, cites: [{source: S2, locator: "Faculty"}], how_known: "Institute page."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["quantum electrodynamics", "mathematical physics"], certainty: 0.7, cites: [{source: S2, locator: "quantum electrodynamics"}], how_known: "The coarse band is 20c_late because the dated Institute appointments run from 1948 to February 2020, and most of those years are 1950–1999. The undated electrodynamics papers may sit earlier. Coder's call, noted below."}
  lasting_original_contributions:
    - {value: "Techniques in quantum electrodynamics that later work in particle physics and the quantum many-body problem used as a foundation", kind: theory, lasting: "The Institute page says this work marked an epoch and that the techniques form that foundation.", certainty: 0.7, cites: [{source: S2, locator: "quantum electrodynamics"}], how_known: "The page. No paper year, so this item does not set the first-lasting year."}
  evidence_of_impact:
    - {value: "Wolf Prize in Physics, 1981", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "1981"}], how_known: "Institute page."}
  major_works:
    - {value: "Infinite in All Directions", kind: book, certainty: 0.7, cites: [{source: S1, locator: "Gifford lectures"}], how_known: "He says the 1985 Gifford lectures were published under that title. The book was not opened. The speech summarizes it."}
  honours:
    - {value: "Templeton Prize", year: 2000, certainty: 0.7, cites: [{source: S1, locator: "introduction"}], how_known: "Edge: announced 22 March 2000."}
    - {value: "Wolf Prize in Physics", year: 1981, certainty: 0.7, cites: [{source: S2, locator: "1981"}], how_known: "Institute page."}
  definition_fit: {value: "clearly meets", rationale: "The Institute page treats the quantum-electrodynamics techniques as an epoch in physics.", certainty: 0.7, cites: [{source: S2, locator: "epoch"}], how_known: "Institute page."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not on the pages read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Not stated."}
  schooling:
    - {value: "B.A., University of Cambridge, 1945", stage: university, years: "1945", certainty: 0.7, cites: [{source: S2, locator: "Cambridge"}], how_known: "Institute page. Earlier schools are not named."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "The electrodynamics papers are undated, so the span is unknown (P39). The 2000 speech is an adult statement. No change of view is documented."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "Mysteries of why we are here, of purpose, and of the knowledge of good and evil are beyond science and within the jurisdiction of religion. His theology is consistent with the evidence and not proved by it.", certainty: 0.7, cites: [{source: S1, locator: "jurisdiction of religion"}], how_known: "The speech."}
  primary_system: {value: PANENT, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "mind and God"}], how_known: "Published speech. He includes us as small pieces of God's mental apparatus, and God is mind beyond the scale of our comprehension. That is a divine reality which includes and exceeds. Alternative PANT if 'world-soul' means God is the world and nothing beyond. Not CHRIST as the metaphysics: he sets the Trinity and the historical truth of the gospels aside. Not ATHE."}
  secondary_system: {value: UNKNOWN, how_known: "He calls himself a Christian and then states this theology. The speech does not run two published systems. The Christian sentence is the affiliation, not a second metaphysics."}
  candidate_codes_considered:
    - {code: PANENT, reason: "For: we are pieces of God's mental apparatus, and God is what mind becomes beyond our comprehension. Includes, and exceeds our scale."}
    - {code: PANT, reason: "Against as the primary: 'God may be either a world-soul or a collection of world-souls.' A world-soul can be read as identity. He also says God has passed beyond our comprehension, which is the exceeds clause. PANT needs identity with nothing beyond."}
    - {code: CHRIST, reason: "Against as the code: he is content to be a Christian who does not care much about the Trinity or the historical truth of the gospels. That is the affiliation. The working account is the three levels of mind."}
    - {code: IDEAL, reason: "Against: mind in the atoms is his bridge. The divine reality is God as mind at large scale, not the claim that the substratum is only mental with no God."}
  lio_axes:
    A_locus: {value: 2, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "mind and God"}], how_known: "One speech. He says the view may not be true, and 'may' is on the world-soul and on minds differing in degree. So 0.5. Alternative below the bar if the hedges leave no locus.", alternatives: [{value: BELOW_THRESHOLD, note: "'This view of our place in the cosmos may not be true' and 'I am thinking' can be read as a suggestion, not a claim of where God is.", cites: [{source: S1, locator: "may not be true"}]}], rationale: "Mixed: God is mind beyond our comprehension, and we are small pieces of God's mental apparatus. Not only outside. Not only the world. Not A 4."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "laws of quantum mechanics"}], how_known: "Scored on his account of nature (P6). He is a scientist: the electrodynamics work is a theory of physical processes (P30). This is his statement. Alternative 2: unpredictable choices can be read as a real break in strict course, not only as what the laws already say.", alternatives: [{value: 2, note: "Atoms 'make unpredictable choices' and he stands between the unpredictability of atoms and of God. If that choice is not governed, B is 2. He says the choices are according to the laws.", cites: [{source: S1, locator: "unpredictable choices"}]}], rationale: "Leans LIO: atoms make unpredictable choices according to the laws of quantum mechanics, and the laws of nature, with the initial conditions, are such as to make the universe as interesting as possible. The unpredictability is inside the laws, not a stated exception to them. Not B 4: he does not say there is no unpredictability. Not B 2 as the value, because he ties the choices to the laws."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He lists the knowledge of good and evil as a mystery on the religion side of the border. He does not state a ledger of reward, punishment, or impersonal consequence. 'In the end we survive, but only by the skin of our teeth' is about life under maximum diversity, not a moral ledger."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "jurisdiction of religion"}], how_known: "Published speech. Alternative 1 if the mysteries he gives to religion are the ones that matter and science is the lesser side.", alternatives: [{value: 1, note: "Purpose, why we are here, and good and evil are 'the greatest' mysteries and are given to religion. If that ranks religion first, D is 1.", cites: [{source: S1, locator: "greatest unsolved mysteries"}]}], rationale: "D 2: science and religion each have a jurisdiction. The mysteries of existence as conscious beings are beyond science. He does not say a doctrine overrides a measurement, and he does not say physics settles purpose."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "maximum diversity"}], how_known: "Scored on the world's order (P7). The principle is about the laws and the initial conditions of the universe.", rationale: "The laws make the universe as interesting as possible. Stars, forests, and the living world are the examples. No hidden exception for one people is stated."}
  mid_basin: {value: BELOW_THRESHOLD, certainty: 0.5, cites: [{source: S1, locator: "may not be true"}], how_known: "A is 2 only at 0.5, under the 0.7 bar (P4, P10). A 2 at 0.7 would have no true or false branch. It is not TODO, because the axis is under the bar.", rationale: "Not scored as mid-basin."}
  statements:
    - text: "I do not make any clear distinction between mind and God. God is what mind becomes when it has passed beyond the scale of our comprehension. God may be either a world-soul or a collection of world-souls."
      cites: [{source: S1, locator: "personal theology"}]
      date: "2000-05-16"
      context: "Templeton Prize address, Washington National Cathedral, as printed on Edge. He calls this a summary of the 1985 Gifford lectures."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
      note: "Edge's introduction dates the speech May 16. The page header says 5.15.00."
    - text: "Atoms are small pieces of our mental apparatus, and we are small pieces of God's mental apparatus."
      cites: [{source: S1, locator: "personal theology"}]
      date: "2000-05-16"
      context: "The next sentences of the same summary."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
    - text: "They make unpredictable choices between alternative possibilities according to the laws of quantum mechanics."
      cites: [{source: S1, locator: "atoms"}]
      date: "2000-05-16"
      context: "Same summary. 'They' are atoms in the laboratory."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
    - text: "The principle of maximum diversity says that the laws of nature, and the initial conditions at the beginning of time, are such as to make the universe as interesting as possible."
      cites: [{source: S1, locator: "maximum diversity"}]
      date: "2000-05-16"
      context: "Same speech, after he says he is sure God loves diversity. He introduces the principle with 'Perhaps.'"
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
    - text: "These mysteries, and a hundred others like them, are beyond the reach of science. They lie on the other side of the border, within the jurisdiction of religion."
      cites: [{source: S1, locator: "jurisdiction"}]
      date: "2000-05-16"
      context: "Same speech. The mysteries just named are why we are here, whether the universe has a purpose, and whence comes our knowledge of good and evil."
      axes: [D_authority]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
    - text: "I am content to be one of the multitude of Christians who do not care much about the doctrine of the Trinity or the historical truth of the gospels."
      cites: [{source: S1, locator: "Christians"}]
      date: "2000-05-16"
      context: "Same speech, before the theology summary."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
  changes_over_life: []
  coder_notes: "Coder's call: PANENT rather than PANT or CHRIST. Coder's call: A 2 at 0.5 because he says the view may not be true. Coder's call: B 3, because the choices are according to the laws. Coder's call: 20c_late from the 1948–2020 appointments, while the electrodynamics papers are undated. The Gifford book was not opened."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated. His daughter's Presbyterian ministry is not his birth religion."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "The electrodynamics papers are undated (P39)."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "Birth year and first-paper year are both unknown."}
  first_evidence_of_lio_type_views: {value: "2000: the Templeton address (age unknown)", certainty: 0.5, cites: [{source: S1, locator: "May 2000"}], how_known: "The speech states laws of nature. The 1985 lectures were not opened and might be earlier. Earlier works not read."}
  lio_views_relative_to_major_work: {value: unclear, rationale: "The span is unknown, so 2000 cannot be placed against it.", certainty: 0.5, cites: [{source: S1, locator: "2000"}], how_known: "P39."}
  worldview_during_major_work: {value: "The 2000 speech is the account used. Whether it falls inside the undated electrodynamics span was not fixed. He says it summarizes the 1985 lectures.", certainty: 0.5, cites: [{source: S1, locator: "1985; 2000"}], how_known: "The speech."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The speech is a summary of a theology, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "the speech"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "God includes us as pieces of a mental apparatus and is mind beyond our scale. That is not identity with nothing beyond.", certainty: 0.7, cites: [{source: S1, locator: "mental apparatus"}], how_known: "His wording. The world-soul alternative is named under primary_system."}
  reading: "Lane B, as belief, not a finding. A larger mind, and laws with unpredictability inside them. The fear hypothesis is not applied."
  notes: "Infinite in All Directions was not opened."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_other
    detail: "2000 speech: he is content to be one of the multitude of Christians who do not care much about the Trinity or the historical truth of the gospels. No denomination is named."
    cites: [{source: S1, locator: "Christians"}]
  conformity_pressure:
    level: unknown
    evidence: "The speech says heretics are no longer burned. It does not document a sanction in his Princeton years."
  practice_gap:
    gap: aligned
    evidence: "The speech states the Christian stance it then qualifies, and no contrary denial is in the pages read."
    cites: [{source: S1, locator: "the speech"}]

institutions:
  - {value: "Institute for Advanced Study", role: "Professor of Physics, then emeritus", kind: "research institute", years: "1953-1994; emeritus to 2020", certainty: 0.7, cites: [{source: S2, locator: "1953; 1994; 2020"}], how_known: "Faculty September 1953 to June 1994. Emeritus July 1994 to February 2020. Member visits in 1948–1949 and 1950."}
  - {value: "Cornell University", role: "professor", kind: university, years: "1951-1953", certainty: 0.7, cites: [{source: S2, locator: "Cornell"}], how_known: "Institute page."}
  - {value: "University of Birmingham", role: "research fellow", kind: university, years: "1949-1951", certainty: 0.7, cites: [{source: S2, locator: "Birmingham"}], how_known: "Institute page."}
  - {value: "University of Cambridge", role: "student", kind: university, years: "B.A. 1945", certainty: 0.7, cites: [{source: S2, locator: "Cambridge"}], how_known: "Institute page."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 299"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Birth year and the year of the electrodynamics papers are not on the pages read."
    - "Edge's header is 5.15.00 and the introduction says the speech was on May 16. A quotations page, not opened, has been seen dating it 9 May 2000."
    - "The 1985 book he summarizes was not opened."
  open_questions:
    - "A birth record, and a title page or paper year for the electrodynamics work."
    - "Infinite in All Directions, if it states the theology more firmly than the speech's 'may not be true.'"

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Freeman Dyson"
    citation: "Dyson, Freeman. 'Progress in Religion.' Templeton Prize acceptance speech, Washington National Cathedral, May 2000. Edge.org, headed 15 May 2000. https://www.edge.org/conversation/freeman_dyson-progress-in-religion"
    url: "https://www.edge.org/conversation/freeman_dyson-progress-in-religion"
    accessed: 2026-12-07
    reliability_note: "Edge.org's text of the speech, introduced by John Brockman. The introduction says May 16. The header says 5.15.00."
    source_quality: "primary / own words"
    used_for: [worldview, lane_b, religion_conformity, timing]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "Institute for Advanced Study"
    citation: "Institute for Advanced Study. 'Freeman J. Dyson.' https://www.ias.edu/scholars/dyson"
    url: "https://www.ias.edu/scholars/dyson"
    accessed: 2026-12-07
    reliability_note: "The Institute's own scholar page. Used for posts, degrees, and prizes. It does not give a birth year."
    source_quality: other
    used_for: [identity, basics, contribution, institutions]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-07
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Freeman Dyson

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Freeman Dyson is the physicist whose quantum-electrodynamics techniques the Institute for Advanced Study calls an epoch [S2]. In the 2000 Templeton address he says he does not separate mind and God, that we are small pieces of God's mental apparatus, and that atoms choose according to the laws of quantum mechanics [S1]. primary_system PANENT at 0.7. A 2 at 0.5. B 3 at 0.7 (alternative 2). He would plot, faded and hollow. Birth year was not on the pages read. The chart image was not redrawn.

## Life and work

The Institute page gives a Cambridge B.A. in 1945, Birmingham in 1949–1951, Cornell in 1951–1953, and the Institute faculty from 1953 to 1994, then emeritus until February 2020 [S2]. It does not give a birth year or a death date.

## Contribution and impact

The lasting work, as that page states it, is the electrodynamics technique [S2]. The year of the papers is not on the page. The coarse band used for the dated appointments, 1948 through 2020, is 20c_late.

## Childhood and education

Not in the pages read, beyond the Cambridge degree [S2].

## Adult working worldview

He is content to be a Christian who does not care much about the Trinity or the historical truth of the gospels [S1]. Purpose and the knowledge of good and evil lie, he says, in the jurisdiction of religion [S1]. God is what mind becomes beyond our comprehension, and may be a world-soul or a collection of world-souls [S1]. Atoms make unpredictable choices according to the quantum laws, and the laws of nature with the initial conditions are, on his principle, such as to make the universe as interesting as possible [S1]. He says this view may not be true [S1].

## Heritage (context only)

Not stated. A daughter who is a Presbyterian minister is mentioned in the speech and is not his birth religion [S1].

## Timing

The span and the age stay unknown [S2]. The scored sentences are from the 2000 address, which he says summarizes the 1985 lectures [S1]. Those lectures were not opened.

## Lane B notes (labeled belief model)

A mind that includes us and exceeds our scale, and laws that already contain the unpredictability. Not the circle. Belief, not a finding.

## Open questions

A birth record and a paper year. The 1985 book, if it drops the "may not be true."

## Research log

- 2026-12-07: Read the Institute scholar page and the Edge text of "Progress in Religion." Did not open Infinite in All Directions or the electrodynamics papers.
