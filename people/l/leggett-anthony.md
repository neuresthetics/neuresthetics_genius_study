---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 3
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the 2011 Current Science interview. Asked whether science is becoming the religion of the next generation, he says people put absolute faith in science, and that this is comparable to religion, with a difference. That is not a locus. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from his Nobel autobiography and the 2003 press release. primary_system BELOW_THRESHOLD. A BELOW_THRESHOLD: he says he ceased to be a practicing Catholic and does not state a locus. B 3 at 0.5 from the superfluid theory (alt 4). Would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Checked a 2013 blog interview in which he says he is not himself religious, and that religious statements do not compete with science. The blog misspells the name, and the sentence is not a locus. A stays below the bar. Scores unchanged. Would not plot."}

identity:
  id: leggett-anthony
  display_name: "Anthony Leggett"
  roster:
    canonical_name: "Anthony Leggett"
    rank: 468
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Anthony J. Leggett", certainty: 0.7, cites: [{source: S2, locator: "Anthony J. Leggett"}], how_known: "The press release. The autobiographical page is titled the same way. He does not spell the middle initial in the opening paragraph."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form is given."}
  aliases: []

basics:
  birth:
    date: {value: "1938-03-26", certainty: 1.0, cites: [{source: S1, locator: "26th of March, 1938"}, {source: S2, locator: "born 1938"}], how_known: "His autobiography gives the day. The press release gives 1938."}
    place: {value: "Camberwell, South London", modern_name: "Camberwell, London, United Kingdom", polity_then: "United Kingdom", certainty: 1.0, cites: [{source: S1, locator: "Camberwell, South London"}, {source: S2, locator: "London, England"}], how_known: "He says Camberwell, South London. The press release says London, England."}
  death:
    date: {value: UNKNOWN, how_known: "The 2003 autobiography and the press release treat him as living. No death date was in the pages read."}
    place: {value: UNKNOWN, how_known: "No death place was in the pages read."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "The press release says the decisive theory of superfluid helium-3 was formulated in the 1970s. His autobiography says he had moved off that subject by around 1980, and it does not date the paper. A decade is not a start year (P12)."}
  era_bucket: {value: "1950 on", certainty: 1.0, cites: [{source: S1, locator: "1938"}, {source: S1, locator: "1955"}], how_known: "P39. He was born in 1938 and went up to Oxford in 1955. Every adult year is in this bucket. The pages read do not record a death."}
  region_of_birth: {value: "Northern Europe", certainty: 1.0, cites: [{source: S1, locator: "London"}, {source: S2, locator: "England"}], how_known: "The United Kingdom is Northern Europe in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "University of Sussex"}], how_known: "He took the Sussex lectureship in the autumn of 1967 and stayed about fifteen years, which covers the 1970s named for the theory. The Illinois chair is 1982, after he says he had shifted away from the subject around 1980."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "I was born"}, {source: S2, locator: "he"}], how_known: "The autobiography is first person and the press release uses he. He describes himself among three boys."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the autobiography"}], how_known: "The autobiography and the press release are English. He says he later learned to speak Japanese. The physics papers were not opened."}
  occupations: {value: ["theoretical physicist", "professor"], certainty: 0.7, cites: [{source: S2, locator: "MacArthur Professor"}, {source: S1, locator: "lectureship"}], how_known: "The press release lists him as MacArthur Professor at Illinois. The autobiography describes the Sussex lectureship and the later chair."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["theoretical physics", "superfluidity"], certainty: 0.7, cites: [{source: S2, locator: "the 1970s"}, {source: S1, locator: "around 1980"}], how_known: "The coarse band uses the 1970s theory and his statement that he had shifted away by around 1980. Those years are in 20c_late. No paper year was read, so the fine first-lasting year stays unknown."}
  lasting_original_contributions:
    - {value: "The theory of how the atoms of superfluid helium-3 pair and order", year: "1970s", kind: theory, lasting: "The press release calls it the decisive theory of that superfluid state, and the prize is for pioneering contributions to the theory of superconductors and superfluids.", certainty: 0.7, cites: [{source: S2, locator: "formulated in the 1970s"}], how_known: "The press release. He is a scientist: this is a theory of a physical system (P30). The papers were not opened. His autobiography says the thesis on liquid helium made little impact, so the thesis is not this item."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physics, 2003, shared with Alexei Abrikosov and Vitaly Ginzburg", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "7 October 2003"}], how_known: "The press release."}
  major_works: []
  honours:
    - {value: "Nobel Prize in Physics", year: 2003, certainty: 0.7, cites: [{source: S2, locator: "2003"}], how_known: "The press release."}
  definition_fit: {value: "clearly meets", rationale: "The superfluid helium-3 theory is a lasting original account of a physical system. The Nobel Prize marks it.", certainty: 0.7, cites: [{source: S2, locator: "2003"}], how_known: "The press release."}

childhood:
  family_religion: {value: "Roman Catholic", certainty: 1.0, cites: [{source: S1, locator: "both Catholics"}], how_known: "His autobiography. Both parents were Catholics, and the children were brought up in that faith. Childhood, not the adult code."}
  family_religious_practice: {value: "He was brought up Catholic, in what he calls a small and somewhat embattled minority in the England of those days.", certainty: 1.0, cites: [{source: S1, locator: "brought up in that faith"}], how_known: "The autobiography. Frequency of mass is not stated."}
  parents_and_household:
    - {value: "His father taught physics, chemistry, and mathematics in secondary schools, and was the first in his family to attend university. His mother taught secondary-school mathematics until he was born. He names sisters Clare and Judith and brothers Terence and Paul.", role: parents, certainty: 1.0, cites: [{source: S1, locator: "My father and mother"}], how_known: "The autobiography. The parents' personal names are not in the opening."}
    - {value: "His mother's parents were of Irish stock. His father's forebears, as far as he can trace them, were village cobblers in Hampshire, and his paternal grandfather was a greengrocer.", certainty: 1.0, cites: [{source: S1, locator: "Irish stock"}], how_known: "The autobiography. Context for heritage, not a score."}
  household_circumstances: {value: "Born in Camberwell. The family was evacuated to Englefield Green in Surrey during the war, then returned to Upper Norwood, and in 1949 moved to Staines when his father began teaching at Beaumont College.", certainty: 1.0, cites: [{source: S1, locator: "Englefield Green"}], how_known: "The autobiography."}
  schooling:
    - {value: "A local Catholic elementary school, then the College of the Sacred Heart in Wimbledon, a state-financed grammar school, after the eleven-plus", stage: "grammar or secondary school", run_by: "state or municipal", certainty: 1.0, cites: [{source: S1, locator: "Catholic elementary"}], how_known: "The autobiography. The elementary school was Catholic. The grammar school is the one he calls state-financed. The religious character of the elementary school is in the same sentence."}
    - {value: "Beaumont College, a Jesuit boarding school near Windsor, which he attended free because his father taught there", stage: "grammar or secondary school", run_by: "religious body", certainty: 1.0, cites: [{source: S1, locator: "Beaumont College"}], how_known: "The autobiography. He distinguishes the British 'public' school from the American sense."}
    - {value: "Balliol College, Oxford, from October 1955, first Literae Humaniores, then a second degree in physics. The doctorate is 1964.", stage: university, years: "1955-1964", certainty: 0.7, cites: [{source: S1, locator: "October of 1955"}, {source: S2, locator: "1964"}], how_known: "The autobiography dates the start. The press release dates the Oxford doctorate to 1964. He says that in the spring of 1964 he was approaching the deadline for the thesis."}
  early_mathematics: {value: "other", certainty: 1.0, cites: [{source: S1, locator: "projective geometry"}], how_known: "He says that at school he had only the mathematics for O-level, and that after the Balliol scholarship, in 1955, a retired priest, Fr. Charles O'Hara, showed him modern mathematics, including projective geometry. He was 16. That is not named as Euclid."}
  early_geometric_style_reasoning: {value: "At about 16, weekly sessions with Fr. Charles O'Hara on modern mathematics, whose textbook was on projective geometry.", certainty: 1.0, cites: [{source: S1, locator: "Fr. Charles O'Hara"}], how_known: "The autobiography. The sessions are before he went up in October 1955."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Fr. Charles O'Hara, a retired Jesuit priest and former university teacher of mathematics, who tutored him in modern mathematics in 1955", certainty: 1.0, cites: [{source: S1, locator: "Fr. Charles O'Hara"}], how_known: "The autobiography."}
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "English"}], how_known: "Inferred from English schools and from his contrast with non-native English speakers in philosophy. He does not print a home-language sentence."}
  notable_events:
    - {value: "As a small child in Englefield Green he remembers lying in bed listening to flying bombs and praying they would not cut out overhead. That is a childhood memory, not an adult statement about nature.", certainty: 1.0, cites: [{source: S1, locator: "doodle-bugs"}], how_known: "The autobiography. Not scored on B (P29)."}

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "The same as the major-work period. The theory is dated only as the 1970s, and he says he had shifted away by around 1980. No start year was read."}
  nominal_affiliations:
    - {value: "Brought up Roman Catholic. He says he ceased to be a practicing Catholic in his early twenties.", certainty: 1.0, cites: [{source: S1, locator: "practicing Catholic"}], how_known: "The autobiography. The adult sentence is the ceasing. No later return is described."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "He describes leaving Catholic practice, and he describes choosing physics because it had an objective criterion that Oxford philosophy, as he met it, seemed to lack. He does not state how God stands to natural law."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The autobiography says he ceased to be a practicing Catholic in his early twenties. That is practice. It does not say that no God exists, and it does not suspend judgment in so many words. CHRIST is the upbringing he says he left as practice. ATHE and AGNOS are not stated.", note: "The sentence is quoted under statements. It is too weak for a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The childhood faith and the Catholic schools. He says he ceased to practice in his early twenties, before the physics that is the lasting work. Not the working code."}
    - {code: ATHE, reason: "Not stated. Leaving practice is not a denial."}
    - {code: AGNOS, reason: "Not stated. He does not say he suspends judgment."}
    - {code: CLASS_THEISM, reason: "No argument from the world to God is in the pages read."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "He says he ceased to be a practicing Catholic. He does not say where God is, or that there is no God. The childhood faith is off the adult score (P29). A 2013 blog interview says he is not himself religious (S4). That is practice and stance, not a locus, and the page misspells the name. The 2011 Current Science answer compares faith in science with religion and does not place or deny God (S5).", note: "The early-twenties sentence is the evidence, and it is about practice. The later sentences were checked and did not settle A.", cites: [{source: S1, locator: "practicing Catholic"}, {source: S4, locator: "not in fact myself religious"}, {source: S5, locator: "absolute faith in science"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S2, locator: "superfluid"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the theory is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the pairing theory is read as an exceptionless account of that liquid, B is 4. The press release does not say that, and the papers were not opened.", cites: [{source: S2, locator: "the 1970s"}]}], rationale: "Leans LIO, from the work alone: the superfluid order is a theory of how the atoms interact. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward, punishment, or impersonal moral consequence was read."}
    D_authority: {value: UNKNOWN, how_known: "He says he left professional philosophy because, as practiced at Oxford then, it seemed to lack an objective criterion, and physics had one. That is a choice of craft. It does not rank revelation against observation."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The helium theory is one physical system. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test cannot come out true or false (P4).", note: "A is the axis under the bar."}
  statements:
    - text: "Although I ceased to be a practicing Catholic in my early twenties, I still wonder from time to time how far the experience, in childhood and adolescence, of maintaining and defending, sometimes in public and in the face of some ridicule, beliefs and attitudes not shared by the vast majority of my compatriots may have influenced my subsequent attitude to physics and indeed to life in general."
      cites: [{source: S1, locator: "practicing Catholic"}]
      date: "2003"
      context: "Nobel autobiographical sketch, after he says both parents were Catholics and the children were brought up in that faith."
      axes: [A_locus]
      kind: autobiography
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "Read on the Nobel page. The sentence does not deny God. It is why A stays below the bar."
  changes_over_life:
    - {value: "Brought up Catholic. He says he ceased to be a practicing Catholic in his early twenties, which is before the 1970s theory.", certainty: 1.0, cites: [{source: S1, locator: "early twenties"}], how_known: "The autobiography. The working-years code follows the later phase, and that phase has no positive code."}
  coder_notes: "Coder's call: A and the code stay below the bar. Ceasing to practice is not a locus and not ATHE. Coder's call: B 3 at 0.5 from the theory, not from a sentence. The 1970s date is not tightened to a year. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "He traces his father's people to Hampshire cobblers, and his mother's parents to Irish stock, her father a clerk in the Chatham dockyard.", certainty: 1.0, cites: [{source: S1, locator: "Hampshire"}], how_known: "The autobiography. He says not a great deal is known beyond a few generations. Context only."}
  religious_heritage_by_birth: {value: "Roman Catholic", certainty: 1.0, cites: [{source: S1, locator: "brought up in that faith"}], how_known: "The autobiography. Not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Catholic upbringing is stated. A baptism is not."}
  childhood_catechism: {value: UNKNOWN, how_known: "Catholic schooling is stated. A catechism text is not."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "See working_years. The theory is the 1970s, and the shift away is around 1980. The start year was not read."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "No start year (P39)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work, which is not an LIO-type view. No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The Catholic sentence is not a 3 or a 4, and the theory is an inference.", certainty: 0.7, cites: [{source: S1, locator: "practicing Catholic"}, {source: S2, locator: "the 1970s"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "By the 1970s he had, on his account, already ceased Catholic practice. No later creed is stated.", certainty: 0.7, cites: [{source: S1, locator: "early twenties"}], how_known: "Early twenties is before the 1970s. Birth is 1938, so early twenties is about 1958-1962."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The prize theory is a mathematical account of pairing and order in superfluid helium-3.", certainty: 0.7, cites: [{source: S2, locator: "theory"}], how_known: "The press release. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Fr. Charles O'Hara"}, {source: S2, locator: "1964"}], how_known: "Projective geometry at 16, then the Oxford physics degree and the theory. The prize theory is the professional work."}
  circle_present: {value: "no", rationale: "No sentence identifies God with nature.", certainty: 0.7, cites: [{source: S1, locator: "practicing Catholic"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A theory of a superfluid, with no stated locus, is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The childhood prayer during the bombing is in the childhood note, not in the scores."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "2003 autobiography: he says he ceased to be a practicing Catholic in his early twenties. He does not say atheist, and he does not name another church."
    cites: [{source: S1, locator: "practicing Catholic"}]
  conformity_pressure:
    level: unknown
    evidence: "He calls English Catholics of his childhood a small and somewhat embattled minority, and he mentions ridicule. He does not document a legal sanction."
  practice_gap:
    gap: aligned
    evidence: "The autobiography states both the Catholic upbringing and the end of practice. No later text in the pages read returns him to Catholic practice."
    cites: [{source: S1, locator: "early twenties"}]

institutions:
  - {value: "University of Oxford", role: "student, then doctorate in physics", kind: university, years: "1955-1964", certainty: 0.7, cites: [{source: S1, locator: "1955"}, {source: S2, locator: "1964"}], how_known: "The autobiography and the press release. Balliol, then Merton for the physics scholarship, is in the autobiography."}
  - {value: "University of Illinois at Urbana-Champaign", role: "postdoctoral work with the group of David Pines, then MacArthur Professor from 1982", kind: university, years: "from 1964, and from 1982", certainty: 0.7, cites: [{source: S1, locator: "David Pines"}, {source: S2, locator: "Illinois"}], how_known: "The autobiography dates the postdoctoral application to the spring of 1964 and the chair offer to the spring of 1982. The press release lists him there in 2003."}
  - {value: "University of Sussex", role: "lecturer", kind: university, years: "1967-about 1982", certainty: 1.0, cites: [{source: S1, locator: "autumn of 1967"}], how_known: "The autobiography: the lectureship from autumn 1967, about fifteen years, then the Illinois offer in the spring of 1982."}
collaborators:
  - {value: "David Pines", relation: "mentor or employer", years: "from 1964", certainty: 1.0, cites: [{source: S1, locator: "David Pines"}], how_known: "The autobiography: he applied to Pines's group for postdoctoral work. Not on the roster, so no roster id."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 468"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The superfluid theory is dated only as the 1970s. No paper was opened, so the first-lasting year is unknown."
    - "The thesis on liquid helium is his, and he says it made little impact. It is not the prize theory."
  open_questions:
    - "The paper that states the pairing theory, if it is dated and if it says whether the order has an exception. A date would set the span. A no-exception sentence would move B."
    - "Any later sentence that says what he holds about God after he ceased to practice. That would move A and the code. The 2013 blog sentence that he is not himself religious was checked and did not settle A."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Anthony J. Leggett"
    citation: "Leggett, Anthony J. Biographical. Nobel Prize outreach, from the text written for the 2003 prize. https://www.nobelprize.org/prizes/physics/2003/leggett/biographical/"
    url: "https://www.nobelprize.org/prizes/physics/2003/leggett/biographical/"
    accessed: 2026-12-12
    reliability_note: "His autobiographical sketch for the Nobel Foundation. Used for the life and for the sentence on Catholic practice. Not for a locus he does not state."
    source_quality: "primary / own words"
    used_for: [identity, basics, childhood, worldview, heritage, institutions, collaborators, timing, religion_conformity]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "The Royal Swedish Academy of Sciences"
    citation: "The Royal Swedish Academy of Sciences. Press release, 7 October 2003. The Nobel Prize in Physics 2003, to Alexei A. Abrikosov, Vitaly L. Ginzburg, and Anthony J. Leggett. https://www.nobelprize.org/prizes/physics/2003/press-release/"
    url: "https://www.nobelprize.org/prizes/physics/2003/press-release/"
    accessed: 2026-12-12
    reliability_note: "The Academy's press release. Used for the content of the prize, the 1970s date of the theory, the 1964 doctorate, and the Illinois post. Not a substitute for the papers."
    source_quality: other
    used_for: [identity, basics, contribution, institutions, worldview]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S4
    type: primary
    kind: other
    author: "Anthony J. Leggett, interviewed by Meher Wan"
    year: 2013
    citation: "Wan, Meher. 'Interview of Prof. A. J. Legget, Nobel Laureate in Physics.' Time Traveller, 1 June 2013. 'I am not in fact myself religious.' The page spells the surname Legget. https://a-timetraveller.blogspot.com/2013/06/"
    url: "https://a-timetraveller.blogspot.com/2013/06/"
    accessed: 2026-12-26
    reliability_note: "A blog transcript of answers attributed to him. The name is misspelled. Used only to record that the sentence was checked. Not used as a score."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S5
    type: primary
    kind: other
    author: "Anthony J. Leggett, interviewed for Current Science"
    year: 2011
    citation: "Current Science. 'Anthony Leggett – the laws of physics from the atom to our human consciousness.' Vol. 100, No. 5, 10 March 2011, p. 613. Asked whether science is becoming the religion of the next generation: 'People do put absolute faith in science or certain areas of science, which is comparable to what in the past they put in varieties of religion.' https://knowen-production.s3.amazonaws.com/uploads/attachment/file/4715/from%2Batom%2Bto%2Bhuman.pdf"
    url: "https://knowen-production.s3.amazonaws.com/uploads/attachment/file/4715/from%2Batom%2Bto%2Bhuman.pdf"
    accessed: 2026-12-31
    reliability_note: "A published interview. The religion answer was read. It does not settle a locus."
    source_quality: "newspaper interview"
    used_for: [worldview]
---

# Anthony Leggett

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Anthony J. Leggett was born in Camberwell, South London, on 26 March 1938 [S1, S2]. The 2003 Nobel Prize in Physics marked his theory of superfluid helium-3, which the prize announcement places in the 1970s [S2]. He was brought up Catholic and writes that he ceased to be a practicing Catholic in his early twenties [S1]. primary_system is below the bar. A is below the bar. B 3 at 0.5 (alternative 4). He would not plot. The chart image was not redrawn.

## Life and work

The autobiography gives the Catholic schools, Beaumont, Oxford from 1955, the 1964 doctorate, Sussex from 1967, and the Illinois chair from 1982 [S1, S2]. The pages read treat him as living.

## Contribution and impact

The prize theory is the ordering of superfluid helium-3, dated only as the 1970s [S2]. He says he had shifted away from that subject by around 1980 [S1]. The thesis on liquid helium is not the prize work. He says it made little impact [S1]. The coarse band for the 1970s is 20c_late. The fine first-lasting year is unknown.

## Childhood and education

Both parents were Catholics, and he was brought up in that faith [S1]. At about 16, Fr. Charles O'Hara showed him projective geometry [S1]. A child's prayer during the bombing is in the autobiography and is not an adult score [S1].

## Adult working worldview

The sentence that bears on religion is that he ceased to practice in his early twenties, and that he still wonders how far defending a minority faith as a child shaped his attitude to physics [S1]. That is not a statement of where God is. The helium theory is a physical theory with no sentence, in the pages read, that nature has no exceptions [S2]. B is that inference.

## Heritage (context only)

The Catholic upbringing and the family origins are his account [S1]. They do not set the adult code.

## Timing

No start year was read for the theory, so the span and the age are unknown. Early twenties, given a birth in 1938, is before the 1970s. No later creed was stated.

## Lane B notes (labeled belief model)

The pairing theory is the form [S2]. No sentence identifies God with nature [S1]. Not the mid-basin shape. Belief, not a finding.

## Open questions

The paper, for a year and for any sentence on exceptions. A later sentence on God.

## Research log

- 2026-12-12: Read the Nobel autobiographical sketch and the 2003 physics press release. Did not open the helium papers.
- 2026-12-31: Read the 2011 Current Science interview. The science-and-religion answer does not settle A.
- 2026-12-26: Read the 2013 blog interview. He says he is not himself religious. A stays below the bar. The chart image was not redrawn.
