---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Philosophy Now interview of 2019 read. He says the world has many threads of order, and he sets that against the assumption of a single unique set of laws. He does not say events have no exceptions, and he does not deny that events follow order. A and B stay at 0.5. He would plot faded."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Library of Congress authority and his Exeter page. A 4 at 0.5: he refuses deities. B 3 at 0.5: that refusal is not paired with a no-exception law (P41). Would plot faded. Draft, not reviewed."}

identity:
  id: dupre-john
  display_name: "John Dupré"
  roster:
    canonical_name: "John Dupré"
    rank: 886
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: "science studies-philosophy"
    field_bucket: philosophy
  full_name: {value: "John A. Dupré", certainty: 0.7, cites: [{source: S1, locator: "John A. Dupré"}], how_known: "The Library of Congress authority, citing a biographical file. One source for the middle initial."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "John A. Dupré", kind: other}

basics:
  birth:
    date: {value: "1952-07-03", certainty: 0.7, cites: [{source: S1, locator: "1952-07-03"}], how_known: "The Library of Congress authority. One source."}
    place: {value: "Pembury, England", modern_name: "Pembury, England", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Pembury"}], how_known: "The same authority, citing a biographical file."}
  death:
    date: {value: UNKNOWN, how_known: "The Exeter page speaks of him in the present. No death date was read."}
    place: {value: UNKNOWN, how_known: "No death date was read."}
  first_lasting_contribution_year: {value: 1993, certainty: 0.7, cites: [{source: S2, locator: "1993"}], how_known: "The Disorder of Things is 1993 on the Lancaster biography. Earlier articles were not used to start the year."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1993"}], how_known: "1993 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "England"}], how_known: "England is in the United Kingdom, which is Northern Europe in the region list."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S3, locator: "Exeter"}], how_known: "The long post is Exeter. Stanford, through 1996, is also in the record and is North America. The region used is the later base."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "biographical file"}], how_known: "The authority's biographical note. One source."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S4, locator: "the interview"}], how_known: "The interview and the books named are English."}
  occupations: {value: ["philosopher", "professor"], certainty: 0.7, cites: [{source: S3, locator: "Professor of Philosophy of Science"}], how_known: "His Exeter page."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["philosophy of biology", "philosophy of science"], certainty: 0.7, cites: [{source: S3, locator: "philosophy of biology"}, {source: S2, locator: "1993"}], how_known: "From The Disorder of Things in 1993. The coarse band is 20c_late. The Exeter directorship runs past 2000."}
  lasting_original_contributions:
    - {value: "The Disorder of Things", year: 1993, kind: work, lasting: "A book against the idea that science is one unified order of things, named on the Lancaster biography as his.", certainty: 0.7, cites: [{source: S2, locator: "1993"}], how_known: "The Lancaster biography. The book was not opened for a God sentence."}
  evidence_of_impact:
    - {value: "Director of Egenis at Exeter, 2002 to 2022.", kind: other, certainty: 0.7, cites: [{source: S3, locator: "2002-2022"}], how_known: "His Exeter page."}
  major_works:
    - {value: "The Disorder of Things", year: 1993, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1993"}], how_known: "The Lancaster biography. Not opened for the axes."}
    - {value: "Darwin's Legacy", year: 2003, kind: book, certainty: 0.7, cites: [{source: S2, locator: "2003"}], how_known: "The Lancaster biography. Not opened. A weblog's quotations from it were not used."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Disorder of Things is a lasting book in the philosophy of science.", certainty: 0.7, cites: [{source: S2, locator: "1993"}], how_known: "The Lancaster biography."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not stated."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Not stated."}
  schooling:
    - {value: "A school philosophy class, then physics and philosophy at Oxford, then PPE, a year away at music college, and a return for the final year.", stage: university, certainty: 0.7, cites: [{source: S4, locator: "Oxford"}], how_known: "(interview) He does not name the school."}
    - {value: "Ph.D., Cambridge, 1981.", stage: university, certainty: 0.7, cites: [{source: S3, locator: "1981"}], how_known: "His Exeter page."}
  early_mathematics: {value: UNKNOWN, how_known: "He says physics at Oxford was another name for maths, and that he was more adept with words. No further mathematics is described."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "He began a physics and philosophy course at Oxford and left the physics.", certainty: 0.7, cites: [{source: S4, locator: "physics"}], how_known: "(interview)"}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S4, locator: "school"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1993-2022", certainty: 0.5, cites: [{source: S2, locator: "1993"}, {source: S3, locator: "2022"}], how_known: "From The Disorder of Things to the end of the Egenis directorship. He says he remains consulting director, so the end year may be early. Certainty 0.5 for that reason."}
  nominal_affiliations:
    - {value: "He calls himself a philosophical naturalist and explains that as a refusal of deities.", certainty: 0.7, cites: [{source: S4, locator: "naturalist"}], how_known: "(interview) The 3:16 interview. The page does not give the day."}
  self_described_science_religion_relation: {value: "Deities, as he defines them, make no empirical difference, and he sees no reason to believe they exist. He does not state a law that rules out every exception in physical events.", certainty: 0.7, cites: [{source: S4, locator: "no reason to believe"}], how_known: "(interview)"}
  primary_system: {value: ATHE, basis: recorded_interview, certainty: 0.5, cites: [{source: S4, locator: "deities"}], how_known: "(interview) He refuses deities. Certainty is 0.5, not 0.7, because the interview page has no date and the earlier books were not opened for an earlier sentence. Darwin's Legacy was not opened.", alternatives: [{value: AGNOS, note: "If 'no reason to believe' is only the absence of a reason, and not a refusal, the code is agnostic. He states the refusal.", cites: [{source: S4, locator: "no reason to believe"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "A refusal to countenance deities, and no reason to believe in what makes no empirical difference."}
    - {code: AGNOS, reason: "The alternative, if the sentence is only that a reason is missing."}
    - {code: CLASS_THEISM, reason: "Against: he refuses deities."}
  lio_axes:
    A_locus: {value: 4, basis: recorded_interview, certainty: 0.5, cites: [{source: S4, locator: "deities"}], how_known: "(interview) One interview, and its page gives no date, so not 0.7. He refuses immaterial souls, deities, and ghosts. If they make no empirical difference, he sees no reason to believe they exist. That is no God outside the world, and none he puts in it.", alternatives: [{value: BELOW_THRESHOLD, note: "If the sentence is only a rule of method for philosophy, and not his own refusal, A stays below the bar. He states it as what he means by his naturalism.", cites: [{source: S4, locator: "anti-supernaturalism"}]}], rationale: "At the pole of no God outside. The refusal covers deities. He does not identify God with the world. He declines them."}
    B_cause: {value: 3, basis: recorded_interview, certainty: 0.5, cites: [{source: S4, locator: "deities"}], how_known: "(interview) Scored on the account of nature (P6). He is not a scientist (P30): he says he is unlikely to add observations to biology. He rejects deities and other supernatural agents. He does not say that physical events are exceptionless. P41: B 3 at 0.5, alternative 4.", alternatives: [{value: 4, note: "P41. A rejection of intervention without a stated no-exception claim cannot score 4.", cites: [{source: S4, locator: "empirical difference"}]}], rationale: "He refuses supernatural agents in the world. He does not state that every physical event is closed to exception. His pluralism about evolutionary causes is about which natural causes to count, not about miracles."}
    C_ledger: {value: UNKNOWN, how_known: "Nothing read on reward or punishment of persons."}
    D_authority: {value: 4, basis: recorded_interview, certainty: 0.5, cites: [{source: S4, locator: "best science"}], how_known: "(interview) Certainty 0.5 for the same reason as A. He says many metaphysical questions need empirical facts, and that the best way to those facts is often the best science. A deity that makes no empirical difference is one he will not believe. Revelation is not given a domain.", alternatives: [{value: 3, note: "If the refusal of deities is one limited point and some other religious say remains, D is 3. He does not leave that say.", cites: [{source: S4, locator: "deities"}]}], rationale: "At the observation pole. Empirical science is how he says the world is found out. Deities are refused because they make no empirical difference."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being, or on a hidden exception for a group (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 4, which would make mid_basin false, but A is at 0.5, under the 0.7 bar (P4). The alternative on A is below the bar, so the false branch is not taken.", note: "B is 3 at 0.5. He would plot faded."}
  statements:
    - text: "The first way I often explain naturalism is as \"anti-supernaturalism\"—a refusal to countenance the existence of immaterial souls, deities, ghosts and suchlike. ... If they can't make any empirical difference I see no reason to believe they exist."
      cites: [{source: S4, locator: "anti-supernaturalism"}]
      context: "Interview with Richard Marshall at 3:16. The page does not give the day. Two sentences from the same answer are joined."
      axes: [A_locus, B_cause, D_authority]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview) The magazine page. A recording was not heard."
  changes_over_life: []
  coder_notes: "Coder's call: A is 4 and D is 4, both held at 0.5 because the interview page has no date and the books were not opened. B is 3 at 0.5 under P41. He would plot faded. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1993-2022", certainty: 0.5, cites: [{source: S2, locator: "1993"}, {source: S3, locator: "2022"}], how_known: "See working_years. He remains a consulting director, so 2022 may be early."}
  age_at_first_lasting_contribution: {value: 41, certainty: 0.7, cites: [{source: S1, locator: "1952"}, {source: S2, locator: "1993"}], how_known: "1993 minus 1952, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A and D are 4, but both at 0.5, under the 0.7 bar used for a LIO-type view. The interview page has no date."}
  lio_views_relative_to_major_work: {value: "unclear", rationale: "The interview is undated on the page. It reads as the view of his working years. The books were not opened.", certainty: 0.5, cites: [{source: S4, locator: "the interview"}], how_known: "The page gives no day."}
  worldview_during_major_work: {value: "The interview is the sentence used. The books of 1993 and 2003 were not opened for an earlier one.", certainty: 0.5, cites: [{source: S4, locator: "the interview"}], how_known: "Earlier works not read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is a philosophy of biology, not a formal system.", certainty: 0.7, cites: [{source: S2, locator: "1993"}], how_known: "The Lancaster biography. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S4, locator: "Oxford"}], how_known: "The degree is adulthood. A geometric form is not dated."}
  circle_present: {value: "no", rationale: "He refuses deities. He does not identify God with the world.", certainty: 0.5, cites: [{source: S4, locator: "deities"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. A refusal of deities is not the labeled circle. The fear hypothesis is not applied."
  notes: "The interview is Lane A. This block does not change it."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "He calls himself a philosophical naturalist and explains that as a refusal of deities, ghosts, and immaterial souls."
    cites: [{source: S4, locator: "naturalist"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in Britain or the United States in his working years."
  practice_gap:
    gap: aligned
    evidence: "The interview states the refusal. No contrary document was read."
    cites: [{source: S4, locator: "deities"}]

institutions:
  - {value: "University of Oxford", role: "undergraduate; later junior research fellow at St John's", kind: university, certainty: 0.7, cites: [{source: S4, locator: "Oxford"}, {source: S3, locator: "St John's"}], how_known: "The interview and his Exeter page."}
  - {value: "University of Cambridge", role: "Ph.D., 1981", kind: university, years: "1981", certainty: 0.7, cites: [{source: S3, locator: "1981"}], how_known: "His Exeter page."}
  - {value: "Stanford University", role: "taught until 1996", kind: university, years: "to 1996", certainty: 0.7, cites: [{source: S3, locator: "Stanford"}], how_known: "His Exeter page. The start year is not on that page."}
  - {value: "University of Exeter", role: "Professor of Philosophy of Science; director of Egenis, 2002-2022", kind: university, years: "2002-2022", certainty: 0.7, cites: [{source: S3, locator: "Egenis"}], how_known: "His Exeter page."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 886"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The 3:16 interview page does not give a date."
    - "Darwin's Legacy was not opened. A weblog's quotations from it were not used."
    - "The Disorder of Things was not opened."
  open_questions:
    - "The date of the 3:16 interview. A dated page could raise A and D from 0.5."
    - "Darwin's Legacy, if opened, might carry a sharper sentence than the interview."

sources:
  - id: S1
    type: secondary
    kind: database
    author: "Library of Congress"
    citation: "Library of Congress. Dupré, John. LC Name Authority File n86093133. The birth line cites a biographical resource center: John A. Dupré, born 3 July 1952, Pembury, England. https://id.loc.gov/authorities/names/n86093133.html"
    url: "https://id.loc.gov/authorities/names/n86093133.html"
    accessed: 2026-12-12
    reliability_note: "A library authority. The birth place and day are in the cited biographical note on that record. One source, so 0.7."
    source_quality: "reference entry"
    used_for: [identity, basics]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "Lancaster University"
    citation: "Lancaster University. John Dupré. Genomics, Society and Policy, biographies. Lists The Disorder of Things (Harvard, 1993) and Darwin's Legacy (Oxford, 2003). https://www.lancaster.ac.uk/fss/journals/gsp/biographies/dupre.htm"
    url: "https://www.lancaster.ac.uk/fss/journals/gsp/biographies/dupre.htm"
    accessed: 2026-12-12
    reliability_note: "A university journal's biography page. The books were not opened."
    source_quality: "reference entry"
    used_for: [contribution, timing]
  - id: S3
    type: primary
    kind: "institutional page"
    author: "John Dupré"
    citation: "Dupré, John. Professor John Dupré. University of Exeter, Department of Sociology. https://sociology.exeter.ac.uk/staff/dupre"
    url: "https://sociology.exeter.ac.uk/staff/dupre"
    accessed: 2026-12-12
    reliability_note: "His own staff page. It does not discuss God."
    source_quality: "primary / own words"
    used_for: [basics, contribution, childhood, institutions]
  - id: S4
    type: primary
    kind: other
    author: "John Dupré"
    citation: "Dupré, John. Interview by Richard Marshall. \"Life As Process and other Issues in the Philosophy of Biology.\" 3:16. https://www.3-16am.co.uk/articles/life-as-process-and-other-issues-in-the-philosophy-of-biology"
    url: "https://www.3-16am.co.uk/articles/life-as-process-and-other-issues-in-the-philosophy-of-biology"
    accessed: 2026-12-12
    reliability_note: "His answers on the magazine page. The page does not give the day. A recording was not heard. Interview ceiling, and the missing date holds A and D at 0.5."
    source_quality: "newspaper interview"
    used_for: [childhood, worldview, religion_conformity]
  - id: S5
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# John Dupré

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

John Dupré was born on 3 July 1952 in Pembury [S1]. *The Disorder of Things* is 1993 [S2]. He directs, and then remains attached to, Egenis at Exeter [S3]. In an interview he calls his naturalism a refusal of deities, and says that what makes no empirical difference is something he has no reason to believe in [S4]. primary_system is ATHE, at 0.5. A is 4 at 0.5. B is 3 at 0.5. He would plot faded. The chart image was not redrawn.

## Life and work

Oxford, a Cambridge Ph.D. in 1981, Stanford until 1996, then Exeter [S3] [S4].

## Contribution and impact

The span used is 1993 to 2022. The coarse band is 20c_late. He says the directorship ran from 2002 to 2022 and that he remains consulting director [S3].

## Childhood and education

A school philosophy class, then Oxford, a year at music college, and a return [S4]. The Ph.D. is Cambridge, 1981 [S3].

## Adult working worldview

He refuses immaterial souls, deities, and ghosts [S4]. If they make no empirical difference, he sees no reason to believe they exist [S4]. A is 4, held at 0.5 because the page has no date and the books were not opened. B is 3 at 0.5. The refusal is not a stated ban on every exception (P41). D is 4 at 0.5. mid_basin stays below the bar because A is at 0.5.

## Heritage (context only)

No heritage line was read.

## Timing

He was 41 in 1993 [S1] [S2]. No axis is at 3 or 4 with certainty 0.7.

## Lane B notes (labeled belief model)

The work is a philosophy of biology [S2]. He does not identify God with the world [S4]. Belief, not a finding.

## Open questions

The date of the 3:16 interview. Opening *Darwin's Legacy* might carry a sharper sentence. A weblog's quotations from that book were not used.

## Research log

- 2026-12-12: Read the Library of Congress authority, the Lancaster biography, his Exeter page, and the 3:16 interview. *The Disorder of Things* and *Darwin's Legacy* were not opened.
- 2026-12-31: Read the Philosophy Now interview, issue 133. He describes threads of order and rejects a single unique set of laws. B stays 3 at 0.5. A stays 0.5. He would plot faded.
