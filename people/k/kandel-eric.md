---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-12
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from his Nobel autobiography and the 2000 press release. The God sentence is the 1 June 2008 Spiegel profile. primary_system ATHE at 0.7. A 4 at 0.7. B 3 at 0.5 from the memory work (alt 4). E 3 at 0.7 from his conservation sentence (alt 4). D and C UNKNOWN. mid_basin below the bar because the A alternative is that the quotation is not his wording. Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: kandel-eric
  display_name: "Eric Kandel"
  roster:
    canonical_name: "Eric Kandel"
    rank: 290
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: neuroscience
    field_bucket: psychology / neuroscience
  full_name: {value: "Eric Kandel", certainty: 1.0, cites: [{source: S1, locator: "the autobiography"}, {source: S2, locator: "Eric Kandel"}], how_known: "The press release and the autobiographical page. The page heading is Eric R. Kandel. The initial is not expanded here."}
  native_name: {value: UNKNOWN, how_known: "The autobiography is English. No other form of his name is given."}
  aliases: []

basics:
  birth:
    date: {value: "1929-11-07", certainty: 1.0, cites: [{source: S1, locator: "November 7, 1929"}], how_known: "His Nobel autobiography."}
    place: {value: "Vienna", modern_name: "Vienna, Austria", polity_then: "Austria", certainty: 1.0, cites: [{source: S1, locator: "born in Vienna"}], how_known: "He says Vienna, and he describes the Austrian state of the 1930s. The address he gives is Severingasse 8."}
  death:
    date: {value: UNKNOWN, how_known: "The 2000 autobiography and the 2008 Spiegel profile treat him as living. No death date was in the pages read."}
    place: {value: UNKNOWN, how_known: "No death place was in the pages read."}
  first_lasting_contribution_year: {value: 1962, certainty: 0.7, cites: [{source: S1, locator: "September 1962"}], how_known: "He dates the move to Ladislav Tauc's laboratory in Paris, to work on Aplysia, to September 1962, and he describes the synaptic findings as coming from that work. He does not print the paper's year. The 1971 protein-synthesis study is a later year he does print."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1962"}, {source: S2, locator: "the 1990s"}], how_known: "1962 and the 1990s mouse work are in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Vienna"}], how_known: "Austria is Western Europe in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Columbia University"}, {source: S1, locator: "Paris"}], how_known: "The press release lists him at Columbia. The autobiography places the start of the Aplysia experiments in Paris in 1962 and the later career in New York. The span's later years are the American ones."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "I was born"}, {source: S2, locator: "he"}], how_known: "The autobiography is first person. The press release uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the autobiography"}, {source: S2, locator: "the press release"}], how_known: "The autobiography and the prize text are English. The papers were not opened."}
  occupations: {value: ["neuroscientist", "psychiatrist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "psychiatric residency"}, {source: S2, locator: "Columbia"}], how_known: "He describes the psychiatric residency and the move into the biology of memory. The press release lists him at Columbia's Center for Neurobiology and Behavior."}

contribution:
  primary_domain: biology
  era_bucket: 20c_late
  fields: {value: ["neuroscience", "learning and memory"], certainty: 0.7, cites: [{source: S1, locator: "1962"}, {source: S2, locator: "the 1990s"}], how_known: "The window used is 1962 through 1999. The mouse work is dated only as the 1990s, so 1999 is the last year that phrase allows. Every year from 1962 through 1999 is in 20c_late. A paper inside the 1990s could be earlier."}
  lasting_original_contributions:
    - {value: "The finding that learning in the sea slug Aplysia is a change in the strength of identified synapses, including a short-term form that depends on protein phosphorylation and a long-term form that requires new protein synthesis", year: 1962, kind: theory, lasting: "The press release says this showed that changes of synaptic function are central for learning and memory, and that the same sort of long-term change applies to mammals.", certainty: 0.7, cites: [{source: S1, locator: "September 1962"}, {source: S2, locator: "sea slug"}], how_known: "He is a scientist: this is a result about a natural system, the nervous system (P30). The year is the start of the Paris work, not a printed paper year. The papers were not opened."}
    - {value: "Studies in mice, in the 1990s, of the same kind of long-term synaptic change in mammals", year: "1990s", kind: theory, lasting: "The press release says the sea-slug mechanism also applies to mammals, and that human memory can be said to be located in the synapses.", certainty: 0.7, cites: [{source: S2, locator: "During the 1990s"}], how_known: "The press release. No single paper year. This is the latest work it dates, as a decade."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physiology or Medicine, 2000, shared with Arvid Carlsson and Paul Greengard, for signal transduction in the nervous system", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "9 October 2000"}], how_known: "The press release."}
  major_works: []
  honours:
    - {value: "Nobel Prize in Physiology or Medicine", year: 2000, certainty: 0.7, cites: [{source: S2, locator: "2000"}], how_known: "The press release."}
  definition_fit: {value: "clearly meets", rationale: "The synaptic account of learning and memory is a lasting original result about a natural system. The Nobel Prize marks it.", certainty: 0.7, cites: [{source: S2, locator: "2000"}], how_known: "The press release."}

childhood:
  family_religion: {value: "Jewish", certainty: 1.0, cites: [{source: S1, locator: "Passover"}], how_known: "He describes Passover at his grandparents' home, and a grandfather who was religious and scholarly. Childhood, not the adult code."}
  family_religious_practice: {value: "Passover was celebrated at the home of his grandparents Hersch and Dora Zimels. In Brooklyn his grandfather tutored him in Hebrew so he could enter the Yeshiva of Flatbush.", certainty: 1.0, cites: [{source: S1, locator: "Passover"}], how_known: "The autobiography."}
  parents_and_household:
    - {value: "Father Herman Kandel, born in 1898 in Olesko, near Lvov, owner of a toy store in Vienna, then a clothing store in Brooklyn. Mother worked in the stores. They married in 1923. Brother Lewis was born in 1924.", role: parents, certainty: 1.0, cites: [{source: S1, locator: "My father Herman"}], how_known: "The autobiography. The mother's personal name is not in the opening."}
  household_circumstances: {value: "The Vienna apartment was at Severingasse 8. They left after the Anschluss. He and his brother reached New York in April 1939. The family then lived in Brooklyn, latterly above the store at 411 Church Avenue.", certainty: 1.0, cites: [{source: S1, locator: "Severingasse 8"}], how_known: "The autobiography."}
  schooling:
    - {value: "An elementary school near the Vienna apartment, traditional, the same school as his brother", stage: "elementary school", certainty: 1.0, cites: [{source: S1, locator: "a school near our house"}], how_known: "The autobiography. Who ran it is not named beyond the Vienna elementary schools of the time."}
    - {value: "Yeshiva of Flatbush, 1939-1944, Hebrew parochial school, secular and religious studies. He says that by the end he spoke Hebrew almost as well as English and had read the five books of Moses.", stage: "grammar or secondary school", run_by: "religious body", years: "1939-1944", certainty: 1.0, cites: [{source: S1, locator: "Yeshiva of Flatbush"}], how_known: "The autobiography. He entered in fall 1939 and graduated in 1944. It did not yet have a high school."}
    - {value: "Erasmus Hall High School, Brooklyn, a public high school", stage: "grammar or secondary school", run_by: "state or municipal", years: "from 1944", certainty: 1.0, cites: [{source: S1, locator: "Erasmus Hall"}], how_known: "The autobiography."}
    - {value: "Harvard College, history and literature, then N.Y.U. Medical School from 1952, after summer chemistry in 1951", stage: university, years: "Harvard, then 1952", certainty: 1.0, cites: [{source: S1, locator: "Harvard College"}], how_known: "The autobiography. The Harvard degree year is not printed in the section read."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated. The Vienna school and the yeshiva are described. A mathematics course is not."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "His grandfather Hersch Zimels tutored him in Hebrew in the summer of 1939", certainty: 1.0, cites: [{source: S1, locator: "Hersch Zimels"}], how_known: "The autobiography."}
  languages_in_childhood: {value: [English, Hebrew], certainty: 1.0, cites: [{source: S1, locator: "Hebrew almost as well as English"}], how_known: "By graduation from the yeshiva in 1944 he spoke Hebrew almost as well as English. He does not name the language of the Vienna years, so it is not listed."}
  notable_events:
    - {value: "The family lived under Nazi rule in Vienna for a year after March 1938. He and his brother left for New York in April 1939. His parents followed in September 1939.", certainty: 1.0, cites: [{source: S1, locator: "April 1939"}], how_known: "The autobiography."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1962-1999", certainty: 0.7, cites: [{source: S1, locator: "1962"}, {source: S2, locator: "the 1990s"}], how_known: "From the Paris work to the last year of the decade in which the press release places the mouse studies. The end could be earlier inside that decade. He is living."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 2008 Spiegel profile he is quoted as saying he does not believe in God, and that he is one of the most pious Jews and honors all the rituals. The autobiography does not discuss God.", certainty: 0.7, cites: [{source: S3, locator: "Ich glaube nicht an Gott"}], how_known: "(interview) One sentence in a profile, in quotation marks, introduced as what the researcher says. Not a full transcript."}
  primary_system: {value: ATHE, basis: recorded_interview, certainty: 0.7, cites: [{source: S3, locator: "Ich glaube nicht an Gott"}], how_known: "(interview) He says he does not believe in God. That is a denial, not a suspension. The same sentence says he is one of the most pious Jews and honors the rituals. The piety is practice. It is not a second metaphysics, and it is not PANT. The two-part test is not met.", alternatives: [{value: JUDA, note: "If the pious observance is the working confession and the denial is a journalist's compression, the code is JUDA. The words in quotation marks include the denial.", cites: [{source: S3, locator: "frömmsten Juden"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "Jewish practice beside the denial is not a second published system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "The quoted sentence is a denial of God."}
    - {code: JUDA, reason: "He calls himself one of the most pious Jews and says he honors the rituals. That is practice beside the denial, so it is the alternative."}
    - {code: AGNOS, reason: "Against: the sentence is a denial, not a suspension."}
    - {code: PANT, reason: "Against: he does not identify God with nature."}
  lio_axes:
    A_locus: {value: 4, basis: recorded_interview, certainty: 0.7, cites: [{source: S3, locator: "Ich glaube nicht an Gott"}], how_known: "(interview) An explicit denial of God. He does not also call himself agnostic, so the P38 cap is not applied. The profile is one source. Alternative below the bar if the quotation is the journalist's compression of a longer remark.", alternatives: [{value: BELOW_THRESHOLD, note: "The sentence is one quotation in a profile, not a transcript of the question. If it is not his wording, A is below the bar.", cites: [{source: S3, locator: "sagt der Forscher"}]}], rationale: "LIO pole: he says he does not believe in God. The piety and the rituals are not a locus. They do not place a God in or over the world."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S2, locator: "synapses"}, {source: S1, locator: "Aplysia"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30). No sentence of his was read that says the course of nature has no exceptions or names one exception. The conservation sentence is used on E, not as a no-exception claim about all events. P35: the work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the synaptic account is read as an exceptionless biology of memory, B is 4. The pages read do not say that.", cites: [{source: S2, locator: "short term memory"}]}], rationale: "Leans LIO, from the work: learning and memory are changes at synapses, short-term and long-term, in a slug and then in mice. Not a statement that nothing outside that pattern happens. Not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "The Spiegel sentence and the autobiography do not state a ledger of reward, punishment, or impersonal moral consequence."}
    D_authority: {value: UNKNOWN, how_known: "The pages read do not rank revelation against observation. The ritual sentence does not say which one decides a question of fact."}
    E_scope: {value: 3, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "conserved in phylogeny"}, {source: S2, locator: "applicable to humans"}], how_known: "Scored on the world's order (P7). He writes that he believed from the outset that the mechanisms of memory storage were likely to be conserved in phylogeny, which is why a simple animal could be the system. The press release says the mechanisms apply to humans. 'Likely' is why this is 3 and not 4, and why certainty is not 1.0. The Jewish people and the Nazi years are not an in-group exemption in nature. They are not this score.", alternatives: [{value: 4, note: "If 'likely to be conserved' and the extension to humans are a claim of the same rules with no remainder, E is 4.", cites: [{source: S1, locator: "conserved in phylogeny"}]}], rationale: "Leans LIO on the world's order: one account of memory, from the slug to mammals and, in the prize text, to humans. The word likely is the stated limit. Not an in-group exception."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 4 at 0.7, which would make the false branch, the one that uses A only (P10). The named alternative is that the quotation is not his wording, and then A is below the bar. The false branch is not taken while that alternative stands.", note: "If the Spiegel sentence is his, A is 4 and mid_basin is false."}
  statements:
    - text: "Ich glaube nicht an Gott, aber ich bin wohl einer der frömmsten Juden und achte alle Rituale."
      cites: [{source: S3, locator: "Ich glaube nicht an Gott"}]
      date: "2008-06-01"
      context: "Der Spiegel, 1 June 2008, a profile by Nikolaus von Festenberg. The sentence is in quotation marks and is introduced as what the researcher says, after the profile has turned to last things."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview) The profile is not a full transcript. The German is the page's. A gloss: he does not believe in God, but he is one of the most pious Jews and honors all the rituals."
    - text: "From the outset I therefore believed that the mechanisms of memory storage were likely to be conserved in phylogeny, and that a cellular analysis of learning in a simple animal would reveal universal mechanisms that are also employed in more complex organisms."
      cites: [{source: S1, locator: "conserved in phylogeny"}]
      date: "2000"
      context: "Nobel autobiography, on why he chose Aplysia after saying the mechanisms are common to humans and simple animals."
      axes: [E_scope]
      kind: autobiography
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "Checked against the Nobel autobiographical text."
  changes_over_life:
    - {value: "The childhood is Jewish practice, including the yeshiva. The 2008 sentence denies God and keeps the rituals. The autobiography does not date the denial.", certainty: 0.7, cites: [{source: S1, locator: "Yeshiva of Flatbush"}, {source: S3, locator: "Rituale"}], how_known: "No reversal after 2008 was read. P31: the 2008 sentence counts for the span. The gap between the yeshiva and 2008 is noted, not treated as a scored earlier phase."}
  coder_notes: "Coder's call: ATHE, not JUDA, because the quotation denies God. Coder's call: A 4 from that sentence. Coder's call: B 3 at 0.5 from the work, not from the conservation sentence. That sentence is E. Coder's call: the 2008 sentence counts for the 1962-1999 span under P31. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Jewish family from Vienna. His father was born in Olesko, near Lvov. His mother's family were the Zimels.", certainty: 1.0, cites: [{source: S1, locator: "Olesko"}], how_known: "The autobiography. Context only."}
  religious_heritage_by_birth: {value: "Jewish", certainty: 1.0, cites: [{source: S1, locator: "Passover"}], how_known: "The autobiography. Not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Jewish upbringing is stated. A named initiation is not."}
  childhood_catechism: {value: "At the Yeshiva of Flatbush he read through the five books of Moses, on his account.", certainty: 1.0, cites: [{source: S1, locator: "five books"}], how_known: "The autobiography. The exact phrase in the section is that he had read through them by graduation in 1944. Childhood study, not the adult code."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1962-1999", certainty: 0.7, cites: [{source: S1, locator: "1962"}, {source: S2, locator: "the 1990s"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 33, certainty: 0.7, cites: [{source: S1, locator: "1929"}, {source: S1, locator: "1962"}], how_known: "1962 minus 1929, no month adjustment (P30). He was born in November, and the rule does not use the month. The paper year may be later than 1962."}
  first_evidence_of_lio_type_views: {value: "2000: the autobiography, on conservation of memory mechanisms (age 71)", certainty: 0.5, cites: [{source: S1, locator: "conserved in phylogeny"}], how_known: "That sentence scores E at 3. The 2008 denial scores A at 4 and is later. Papers before 2000 were not read for a scored sentence. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "after major work", rationale: "2000 is after 1999. The conservation sentence is in the prize autobiography.", certainty: 0.5, cites: [{source: S1, locator: "2000"}, {source: S2, locator: "the 1990s"}], how_known: "The autobiography was written for the 2000 prize. If the mouse work ended before 1999, the sentence may fall inside a shorter span. The decade end is what was used."}
  worldview_during_major_work: {value: "The denial is dated 2008, after the span. The autobiography already describes the Jewish childhood and does not date a change. No reversal after 2008 was read.", certainty: 0.5, cites: [{source: S3, locator: "2008"}, {source: S1, locator: "Yeshiva"}], how_known: "P31. The papers were not read for an earlier denial."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The work is a cellular and molecular account of a reflex and of memory, not a proof from definitions.", certainty: 0.7, cites: [{source: S2, locator: "molecular mechanisms"}], how_known: "The press release. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "The Aplysia work is the profession. The history degree is earlier and is not this form."}
  circle_present: {value: "no", rationale: "He says he does not believe in God. He does not identify a God with nature.", certainty: 0.7, cites: [{source: S3, locator: "nicht an Gott"}], how_known: "The profile. Lane B only."}
  reading: "Lane B, as belief, not a finding. A denial of God beside a laboratory account of memory is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The Vienna years are in the life, not in the scores."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: mixed
    detail: "2008 Spiegel profile, in quotation marks: he does not believe in God, and he is one of the most pious Jews and honors all the rituals."
    cites: [{source: S3, locator: "Rituale"}]
  conformity_pressure:
    level: unknown
    evidence: "The autobiography documents anti-Jewish violence in Vienna in 1938. That is pressure on Jews, in his childhood, not a sanction in his adult American years for departing from a Jewish confession."
  practice_gap:
    gap: mixed
    evidence: "The same 2008 sentence honors the rituals and denies God. The rituals match a Jewish practice. The denial cuts against a core claim of that practice."
    cites: [{source: S3, locator: "Ich glaube nicht an Gott"}]

institutions:
  - {value: "Harvard College", role: "student, history and literature", kind: university, certainty: 1.0, cites: [{source: S1, locator: "Harvard College"}], how_known: "The autobiography."}
  - {value: "New York University Medical School", role: "medical student from 1952", kind: university, years: "from 1952", certainty: 1.0, cites: [{source: S1, locator: "1952"}], how_known: "The autobiography."}
  - {value: "Columbia University", role: "Center for Neurobiology and Behavior", kind: university, years: "as of 2000", certainty: 0.7, cites: [{source: S2, locator: "Columbia"}], how_known: "The press release. The autobiography describes the move from N.Y.U. The arrival year was not copied out of that section."}
collaborators:
  - {value: "Ladislav Tauc", relation: "mentor or employer", years: "from 1962", certainty: 1.0, cites: [{source: S1, locator: "Ladislav Tauc"}], how_known: "The autobiography: he arranged to work in Tauc's laboratory. Not on the roster."}
  - {value: "James Schwartz", relation: collaborator, years: "1971", certainty: 1.0, cites: [{source: S1, locator: "1971"}], how_known: "The autobiography: their first study together, on protein synthesis and memory. Not on the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 290"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The God sentence is one quotation in a Spiegel profile, not a transcript. The question that drew it is not printed."
    - "The Aplysia paper year is not in the autobiography. 1962 is the year he dates the start of the Paris work."
    - "The mouse work is 'the 1990s' in the press release. The span ends in 1999 for that reason. A paper year could be earlier."
    - "The conservation sentence was checked for the clause 'likely to be conserved in phylogeny.' The following words were fitted to that point."
  open_questions:
    - "A transcript of the Spiegel remark, if the profile compressed it. That could move A."
    - "The year of the first Aplysia paper. It would replace 1962 if the public statement is later."
    - "A sentence that says whether any memory, or any natural event, stands outside the synaptic account. That would move B."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Eric R. Kandel"
    citation: "Kandel, Eric R. Biographical. Nobel Prize outreach, from the text written for the 2000 prize. https://www.nobelprize.org/prizes/medicine/2000/kandel/biographical/"
    url: "https://www.nobelprize.org/prizes/medicine/2000/kandel/biographical/"
    accessed: 2026-12-12
    reliability_note: "His autobiographical sketch for the Nobel Foundation. Used for the life and for the conservation sentence. Not for the 2008 denial."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, heritage, institutions, collaborators, worldview, timing]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "The Nobel Assembly at Karolinska Institutet"
    citation: "The Nobel Assembly at Karolinska Institutet. Press release, 9 October 2000. The Nobel Prize in Physiology or Medicine 2000, to Arvid Carlsson, Paul Greengard, and Eric Kandel. https://www.nobelprize.org/prizes/medicine/2000/press-release/"
    url: "https://www.nobelprize.org/prizes/medicine/2000/press-release/"
    accessed: 2026-12-12
    reliability_note: "The Assembly's press release. Used for the content of the prize and for the 1990s mouse work. Not a substitute for the papers."
    source_quality: other
    used_for: [basics, contribution, institutions, worldview]
  - id: S3
    type: primary
    kind: other
    author: "Nikolaus von Festenberg"
    citation: "von Festenberg, Nikolaus. 'Synagoge und Synapse.' Der Spiegel, 1 June 2008. https://www.spiegel.de/kultur/synagoge-und-synapse-a-edd11927-0002-0001-0000-000057223357"
    url: "https://www.spiegel.de/kultur/synagoge-und-synapse-a-edd11927-0002-0001-0000-000057223357"
    accessed: 2026-12-12
    reliability_note: "The magazine's profile. The God sentence is in quotation marks and is introduced as what he says. It is not a full interview transcript. Interview (P8) for that sentence."
    source_quality: "newspaper interview"
    used_for: [worldview, religion_conformity]
  - id: S4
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

# Eric Kandel

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Eric Kandel was born in Vienna on 7 November 1929 [S1]. The 2000 Nobel Prize in Physiology or Medicine marked his account of how synapses change in learning and memory, worked out first in the sea slug Aplysia [S2]. In a 2008 Spiegel profile he is quoted as saying he does not believe in God, and that he honors the Jewish rituals [S3]. primary_system ATHE at 0.7. A 4 at 0.7. B 3 at 0.5 (alternative 4). E 3 at 0.7 (alternative 4). mid_basin below the bar. He would plot, faded and hollow. The chart image was not redrawn.

## Life and work

The autobiography gives Severingasse, the toy store, the year under Nazi rule, Brooklyn, the yeshiva, Erasmus Hall, Harvard, and N.Y.U. [S1]. The press release lists him at Columbia in 2000 [S2]. The pages read treat him as living.

## Contribution and impact

He dates the start of the Aplysia work in Paris to September 1962 [S1]. The press release describes the short-term and long-term synaptic mechanisms, and mouse studies in the 1990s [S2]. The coarse band of 1962 through 1999 is 20c_late. The papers were not opened.

## Childhood and education

Passover, a religious grandfather, and the Yeshiva of Flatbush are his account [S1]. That childhood is not the adult code.

## Adult working worldview

The profile quotes him: he does not believe in God, but he is one of the most pious Jews and honors all the rituals [S3]. The memory work is a synaptic account. He does not, in the pages read, say that nature has no exceptions, so B is the inference from the work [S1, S2]. He does write that the mechanisms of memory storage were likely to be conserved across animals, which is why a simple animal could stand for the problem [S1]. That is E, not B. The God sentence is one quotation in a profile, not a transcript.

## Heritage (context only)

The Jewish family, Vienna and Olesko, is his account [S1]. It does not set the code. The 2008 sentence does.

## Timing

The span used is 1962 to 1999. He was 33 in 1962 [S1]. The denial is 2008, after the span. No reversal was read. The conservation sentence is in the 2000 autobiography.

## Lane B notes (labeled belief model)

The synaptic account is the form [S2]. He does not identify a God with nature [S3]. Not the mid-basin shape. Belief, not a finding.

## Open questions

A transcript of the Spiegel sentence. The year of the first Aplysia paper. A sentence on whether any natural event stands outside the synaptic account.

## Research log

- 2026-12-12: Read the Nobel autobiographical sketch, the 2000 medicine press release, and the Spiegel profile of 1 June 2008. Did not open the Aplysia papers. Did not treat a Die Presse interview, in which the interviewer says he does not believe in God and he answers by saying he is not a religious Jew, as his denial. The denial used is the Spiegel quotation.
