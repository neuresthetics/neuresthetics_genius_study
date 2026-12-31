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
    - {date: 2026-12-31, by: "Grok Bot", summary: "B stays 3. Certainty moves from 0.5 to 0.7, and the basis moves from inference from the work to the 2005 El País interview. She says human evolution was not directed by a divine being, and that the neocortex has placed humans above the laws of causality that led here. That is a lawful causal order with one stated human exception (P30). She does not say nature has no exceptions, so not 4. Interview ceiling 0.7. A stays 4 at 0.7. In the same interview she calls herself agnostic. P38 was not applied, because the Times sentence is 'I cannot believe in God' and not 'I do not believe in God'. That reading is left for Jason. mid_basin stays false. Would plot dark and hollow."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from her Nobel autobiography. The Nerve Growth Factor year is from La Repubblica (1951). God from the 2009 Times interview, reposted, and the 2006 Repubblica interview. primary_system ATHE at 0.5 (alt AGNOS). A 4 at 0.7 (alt BELOW_THRESHOLD). B 3 at 0.5 from the work (P35, alt 4). C, D, E BELOW_THRESHOLD. mid_basin false at 0.7. Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: levi-montalcini-rita
  display_name: "Rita Levi-Montalcini"
  roster:
    canonical_name: "Rita Levi-Montalcini"
    rank: 378
    F: 2
    models: [GPT, Grok]
    band: "extended (2)"
    status: core
    field: biology
    field_bucket: "biology / life science"
  full_name: {value: "Rita Levi-Montalcini", certainty: 1.0, cites: [{source: S1, locator: "title"}], how_known: "Her Nobel autobiography."}
  native_name: {value: UNKNOWN, how_known: "The autobiography is in English. No other form of the name was given."}
  aliases: []

basics:
  birth:
    date: {value: "1909-04-22", certainty: 1.0, cites: [{source: S1, locator: "April 22, 1909"}], how_known: "Her autobiography. La Repubblica in 2006 says she turns 97 on the 22nd of April, which matches."}
    place: {value: "Turin", modern_name: "Turin, Italy", polity_then: "Kingdom of Italy", certainty: 1.0, cites: [{source: S1, locator: "born in Turin"}], how_known: "Her autobiography. She and her twin Paola were the youngest of four."}
  death:
    date: {value: "2012-12-30", certainty: 0.7, cites: [{source: S1, locator: "died on December 30, 2012"}], how_known: "The Nobel page adds this after the 1986 sketch. One source. The place is not given."}
    place: {value: UNKNOWN, how_known: "The Nobel page dates the death and does not name the place."}
  first_lasting_contribution_year: {value: 1951, certainty: 0.7, cites: [{source: S2, locator: "1951"}], how_known: "La Repubblica: in 1951 at Washington University in St. Louis she first saw the effect of a mouse tumor on the chick embryo's nervous system, later called the Nerve Growth Factor. The autobiography describes the St. Louis work and does not print this year."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1951"}], how_known: "1951 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 1.0, cites: [{source: S1, locator: "Turin"}], how_known: "Italy is Southern Europe in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "St. Louis"}, {source: S1, locator: "St. Louis"}], how_known: "The dated result is the 1951 observation in St. Louis. She also worked in Turin and, from 1962, split time with Rome. The main dated contribution is the American one."}
  sex_as_recorded: {value: "female", certainty: 1.0, cites: [{source: S1, locator: "feminine role"}], how_known: "Her autobiography."}
  languages_of_work: {value: [Italian, English], certainty: 0.7, cites: [{source: S1, locator: "the sketch"}, {source: S2, locator: "the interview"}], how_known: "The Nobel sketch is English. The 2006 interview in La Repubblica is Italian. The laboratory years were in the United States and in Italy."}
  occupations: {value: ["neurologist", "medical researcher", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Medicine and Surgery"}, {source: S1, locator: "Full Professor"}], how_known: "The autobiography: medical degree, neurology, then the St. Louis professorship."}

contribution:
  primary_domain: biology
  era_bucket: 20c_late
  fields: {value: ["neurobiology", "nerve growth"], certainty: 0.7, cites: [{source: S2, locator: "Nerve Growth Factor"}, {source: S3, locator: "Nerve Growth Factor"}], how_known: "The dated result is 1951. Later remarks that she was still working on the factor are not given a second year, so the coarse band uses 1951."}
  lasting_original_contributions:
    - {value: "Discovery of the Nerve Growth Factor, from the effect of a mouse tumor on the nervous system of the chick embryo", year: 1951, kind: discovery, lasting: "The 1986 Nobel Prize in Physiology or Medicine marked the discovery. She says in the Times interview that it opened a scenario against the dogma of a static, genetically fixed nervous system.", certainty: 0.7, cites: [{source: S2, locator: "1951"}, {source: S3, locator: "Nerve Growth Factor"}], how_known: "La Repubblica dates the first observation to 1951. The Times names the discovery and the prize. The papers were not opened. She is a scientist: this is a result about a natural system (P30)."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physiology or Medicine, 1986, for the Nerve Growth Factor", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S3, locator: "1986"}, {source: S1, locator: "the award"}], how_known: "The Times names the prize and the discovery. The autobiography is the laureate's sketch for that prize."}
  major_works:
    - {value: "In Praise of Imperfection: My Life and Work", year: 1988, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1988"}], how_known: "The Nobel page names the book. It was not opened."}
  honours:
    - {value: "Nobel Prize in Physiology or Medicine", year: 1986, certainty: 0.7, cites: [{source: S1, locator: "The Nobel Prizes 1986"}], how_known: "The page is her sketch for that prize."}
  definition_fit: {value: "clearly meets", rationale: "The Nerve Growth Factor is a lasting original result about how nerves grow. The Nobel Prize marks it.", certainty: 0.7, cites: [{source: S3, locator: "1986"}], how_known: "The Times and the prize page."}

childhood:
  family_religion: {value: "She says she felt Jewish and Italian, and that she never had religious instruction. The family did not impose religion.", certainty: 0.7, cites: [{source: S3, locator: "free thinker"}], how_known: "The Times interview. Not the adult code."}
  family_religious_practice: {value: "None described. She says religion was not imposed, and that she never had religious instruction.", certainty: 0.7, cites: [{source: S3, locator: "never had religious instruction"}], how_known: "The Times. La Repubblica quotes her: no religious education, and her father told them to be free thinkers."}
  parents_and_household:
    - {value: "Father Adamo Levi, an electrical engineer and mathematician. He decided his daughters would not take a professional degree.", name: "Adamo Levi", role: father, certainty: 1.0, cites: [{source: S1, locator: "Adamo Levi"}], how_known: "The autobiography."}
    - {value: "Mother Adele Montalcini, a painter", name: "Adele Montalcini", role: mother, certainty: 1.0, cites: [{source: S1, locator: "Adele Montalcini"}], how_known: "The autobiography."}
    - {value: "Twin sister Paola, a painter; older brother Gino, an architect; older sister Anna", certainty: 1.0, cites: [{source: S1, locator: "Paola"}], how_known: "The autobiography."}
  household_circumstances: {value: "Youngest of four, with her twin, in Turin. She calls it a Victorian household: the father decided. She says it was full of love, and that at twenty she refused the role he had set for a daughter.", certainty: 1.0, cites: [{source: S1, locator: "Victorian"}], how_known: "The autobiography."}
  schooling:
    - {value: "At twenty she made up Latin, Greek, and mathematics in eight months, finished high school, and entered medical school in Turin", stage: "grammar or secondary school", ages: "20", certainty: 1.0, cites: [{source: S1, locator: "At twenty"}], how_known: "The autobiography. This is after 18. Mathematics before that is not described."}
    - {value: "University of Turin medical school, degree in Medicine and Surgery, summa cum laude, 1936, then the specialization in neurology and psychiatry", stage: university, years: "to 1936", certainty: 1.0, cites: [{source: S1, locator: "1936"}], how_known: "The autobiography. Giuseppe Levi trained her."}
  early_mathematics: {value: UNKNOWN, how_known: "The eight months of mathematics are at age twenty. Nothing is said about mathematics before 18."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading:
    - {value: "She says that as an adolescent she meant to become a writer in the manner of Selma Lagerlöf, after her sister Anna's enthusiasm", certainty: 1.0, cites: [{source: S1, locator: "Lagerlöf"}], how_known: "The autobiography."}
  childhood_mentors: []
  languages_in_childhood: {value: [Italian], certainty: 0.7, cites: [{source: S1, locator: "Turin"}], how_known: "The childhood she describes is in Turin. She does not name the home language. Italian is the language of that city in her account."}
  notable_events:
    - {value: "At twenty she asked her father to allow a professional career, against his decision that his daughters would not enroll in the university", year: 1929, certainty: 0.7, cites: [{source: S1, locator: "At twenty"}], how_known: "1909 plus 20. The autobiography does not print 1929."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1951", certainty: 0.7, cites: [{source: S2, locator: "1951"}], how_known: "The only dated lasting result in the pages read. She kept working on the factor into old age. Those later results are not dated, so they are not in the span."}
  nominal_affiliations:
    - {value: "She says she was the first woman admitted to the Pontifical Academy of Sciences and that she had excellent relations with the popes. In the same interview she says she cannot believe in God.", certainty: 0.7, cites: [{source: S3, locator: "Pontifical Academy"}], how_known: "The Times. The academy is an honor she names. It is not scored as the affiliation."}
  self_described_science_religion_relation: {value: "She says she is a lay person and a free thinker, that she never had religious instruction, and that she cannot believe in God. A papal remark on condoms, she says, did not convince her as a scientist.", certainty: 0.7, cites: [{source: S3, locator: "I cannot"}, {source: S2, locator: "totalmente laica"}], how_known: "The Times interview and La Repubblica."}
  primary_system: {value: ATHE, basis: recorded_interview, certainty: 0.5, cites: [{source: S3, locator: "I cannot"}], how_known: "(interview) She says she envies those who believe in God but cannot, and that she cannot believe in a deity who rewards and punishes and wants to hold people in his hands. She also says what lives on is the message, not a soul. Certainty is 0.5 because the words are an interview, not a treatise, and because the second sentence names one kind of deity. Alternative AGNOS if 'I cannot' is read as suspension rather than denial.", alternatives: [{value: AGNOS, note: "She calls herself a free thinker and says she is totally lay. If the inability to believe is suspension rather than a denial that there is a god, the code is AGNOS.", cites: [{source: S3, locator: "free thinker"}, {source: S2, locator: "totalmente laica"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The Jewish feeling she describes is heritage, and she says she is not orthodox and does not go to synagogue."}
  candidate_codes_considered:
    - {code: ATHE, reason: "For: she says she cannot believe in God, and she denies a soul that survives. Against: the sentence is an interview, and it goes on to specify a rewarding, holding deity."}
    - {code: AGNOS, reason: "She does not say 'there is no God' as a proof. She says she cannot believe. That is the alternative, not the value, because the denial is of belief in God, not a shrug."}
    - {code: JUDA, reason: "Against: she says she felt Jewish, and also that she is not orthodox, does not go to synagogue, and had no religious education."}
    - {code: CHRIST, reason: "Against: the Pontifical Academy is an honor. She says the pope's remark did not convince her as a scientist, and she cannot believe in God."}
  lio_axes:
    A_locus: {value: 4, basis: recorded_interview, certainty: 0.7, cites: [{source: S3, locator: "I cannot"}], how_known: "(interview) The Times text, read in a repost, so not above the interview ceiling. She denies belief in God and then denies a rewarding deity who holds people. What remains, she says, is the message of a life, not a soul. Alternative below the bar if the denial is only of that one deity.", alternatives: [{value: BELOW_THRESHOLD, note: "The second sentence is about a deity who rewards, punishes, and holds. If the first sentence is only a lead-in to that picture, she has not stated a locus for every use of the word God.", cites: [{source: S3, locator: "rewards and punishes"}]}], rationale: "LIO pole: she says she cannot believe in God, and she refuses a deity outside the world who rewards, punishes, and holds people. She says what lives on is not a soul. No transcendent person is left in the account she accepts."}
    B_cause: {value: 3, basis: recorded_interview, certainty: 0.7, cites: [{source: S5, locator: "leyes de causalidad"}, {source: S5, locator: "ente divino"}], how_known: "(interview) Scored on her account of nature (P6). She is a scientist (P30). In the 2005 El País interview she says human evolution was not a development directed by a divine being, and that the neocortex has led humans to stand above the laws of causality that brought them here. The causal laws are the order. Standing above them is the stated human exception, so B 3 (P30). She does not say nature has no exceptions, so not 4. The interview ceiling is 0.7. The page is the newspaper's own interview. Alternative 4 if standing above those laws is a claim about human history and not a break in events. Alternative BELOW_THRESHOLD if the sentence only says culture outruns the evolutionary causes and is not an account of how events go. The 2005 interview is after the 1951 span. No change of view is documented, so it counts (P31).", alternatives: [{value: 4, note: "If 'por encima de las leyes de causalidad' only means that human culture is no longer only the evolutionary history, and not that events have an exception, B is 4. She does not say there are no exceptions.", cites: [{source: S5, locator: "leyes de causalidad"}]}, {value: BELOW_THRESHOLD, note: "If the causal-laws sentence is only the close of the evolution answer, and not her account of how events go, B stays below the bar.", cites: [{source: S5, locator: "ente divino"}]}], rationale: "Leans LIO, on nature: causal laws led the evolutionary course, and no divine being directed it. The stated limit is the human neocortex, which she places above those laws. Not B 4. Not B 2: the exception she states is that human standing, not a run of miracles."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "She cannot believe in a deity who rewards and punishes. That rejects one ledger. She does not state what, if anything, stands in its place, beyond saying that the message of a life remains. Not scored."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "She says a papal remark on condoms did not convince her as a scientist. One remark is not a map of which domain outranks the other. She also names good relations with the popes. Not scored."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "She speaks of the human brain, genes, and the environment of a child. That is not a statement that the same rules govern stars, insects, and humans, and it is not an in-group exception in nature. Working science is not scored as E (P19). The racial laws are not an account of nature."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S3, locator: "I cannot"}], how_known: "A is 4 at 0.7. The false branch uses A only (P10). The alternative on A is below the bar, not a transcendent person, so it does not put her on the other side of the test.", rationale: "Not a mid-basin theist. She says she cannot believe in God."}
  statements:
    - text: "I envy those who believe in God, but I cannot. I cannot believe in a deity who rewards and punishes us and wants to hold us in his hands. But something of us lives on after death."
      cites: [{source: S3, locator: "I envy those who believe"}]
      date: "2009-04-27"
      context: "Times interview with Richard Owen, on the eve of her 100th birthday. Asked about religion after she said she admired John Paul II. The next sentences, in the same article, say the survivor is the message, not a soul."
      axes: [A_locus, C_ledger]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
      note: "(interview) Read on a repost that names the Times (women.timesonline.co.uk, 27 April 2009), not on the Times site. The journalist's 'is not religious' is not quoted as her words."
    - text: "Non sono ortodossa, non vado mai in sinagoga. Sono totalmente laica, non ho ricevuto alcuna educazione religiosa. Mio padre ci diceva: siate liberi pensatori."
      cites: [{source: S2, locator: "totalmente laica"}]
      date: "2006-04-16"
      context: "La Repubblica interview. She has been asked about being Jewish. The article's date line is 16 April 2006."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview) Her Italian, as printed. She is not orthodox, she never goes to synagogue, she is totally lay, she received no religious education, and her father told them to be free thinkers."
    - text: "No se ha tratado de un desarrollo dirigido por un ente divino. Nos hemos desarrollado como otros animales; algunos han adquirido ciertas capacidades, nosotros hemos conseguido la neocorteza, y eso nos ha llevado a dominar el planeta y a situarnos por encima de las leyes de causalidad que nos han conducido hasta aquí."
      cites: [{source: S5, locator: "leyes de causalidad"}]
      date: "2005-05-15"
      context: "El País interview with Enric González, in her home in Rome. Asked whether the human neocortex was luck or chance. She has just said that people are not directed."
      axes: [B_cause]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-31
      note: "(interview) Her Spanish, as printed on the El País page. In English: it was not a development directed by a divine being. We developed like other animals. Some acquired certain capacities. We obtained the neocortex, and that has led us to dominate the planet and to stand above the laws of causality that have brought us here."
    - text: "Yo soy agnóstica. Laica y agnóstica. Lo demás no lo tengo en cuenta."
      cites: [{source: S5, locator: "agnóstica"}]
      date: "2005-05-15"
      context: "The same interview, after she says she is not Catholic and is outside any religion. The interviewer's next question asks whether he may call her a Spinozist, and she says yes."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-31
      note: "(interview) Not used to lower A. P38's wording is a published 'I do not believe in God' together with an agnostic self-description. The scored Times sentence is 'I cannot believe in God.' Whether the 2005 label should cap A is left open."
  changes_over_life: []
  coder_notes: "Coder's call: ATHE at 0.5, not AGNOS, because she says she cannot believe in God rather than that she does not know. Coder's call: A 4 at the interview ceiling, with the narrower deity-sentence kept as the alternative. The 2005 agnostic self-description is recorded and not used to apply P38. Coder's call: B 3 at 0.7 from the 2005 causal-laws sentence, with the human exception under P30. The 2005, 2006, and 2009 interviews are long after 1951. No reversal is documented, so P31 lets them count. The childhood absence of religious instruction is not the adult score. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "She says she felt Jewish and very Italian. The Times says the family descended from Sephardic Jews from Spain. That descent sentence is the journalist's.", certainty: 0.7, cites: [{source: S3, locator: "I felt Jewish"}], how_known: "The interview. Context only."}
  religious_heritage_by_birth: {value: "She says she felt Jewish, and that she had no religious instruction.", certainty: 0.7, cites: [{source: S3, locator: "I felt Jewish"}], how_known: "The Times. Not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: "None. She says she never had religious instruction.", certainty: 0.7, cites: [{source: S3, locator: "never had religious instruction"}], how_known: "The Times. La Repubblica quotes the same denial of a religious education."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1951", certainty: 0.7, cites: [{source: S2, locator: "1951"}], how_known: "See working_years. She died in 2012."}
  age_at_first_lasting_contribution: {value: 42, certainty: 0.7, cites: [{source: S1, locator: "1909"}, {source: S2, locator: "1951"}], how_known: "1951 minus 1909 (P30)."}
  first_evidence_of_lio_type_views: {value: "2009: the Times interview (age 100)", certainty: 0.5, cites: [{source: S3, locator: "2009"}], how_known: "The denial of God is the dated statement that scores A at 4. The 2006 interview is lay rather than a locus sentence. Earlier works were not read. The year might be earlier. A score inferred from the discovery is not an LIO-type view (P27)."}
  lio_views_relative_to_major_work: {value: "after major work", rationale: "2009 is after 1951.", certainty: 0.7, cites: [{source: S3, locator: "2009"}, {source: S2, locator: "1951"}], how_known: "The dates as used."}
  worldview_during_major_work: {value: "The scored sentences are from 2006 and 2009. Nothing read from 1951 states them. The childhood she describes already had no religious instruction. No reversal is documented.", certainty: 0.5, cites: [{source: S3, locator: "2009"}], how_known: "The interviews. The 1951 paper was not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The discovery is an observation of a growth effect under experiment, not a definition-to-consequence system written out in the pages read.", certainty: 0.5, cites: [{source: S2, locator: "1951"}], how_known: "La Repubblica's account of the microscope observation. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Giuseppe Levi"}], how_known: "The autobiography: Levi trained her to approach problems rigorously. Childhood geometry is not stated."}
  circle_present: {value: "no", rationale: "She says she cannot believe in God. She does not identify God with the world.", certainty: 0.7, cites: [{source: S3, locator: "I cannot"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. A denial of a holding, rewarding God, with the natural science left unscored above 0.5, is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The racial laws are in the life, not in the scores."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "2006: totally lay, not orthodox, does not go to synagogue, no religious education, free thinkers. 2009: a free thinker, and she cannot believe in God."
    cites: [{source: S2, locator: "totalmente laica"}]
  conformity_pressure:
    level: high
    evidence: "Her autobiography: the 1936 manifesto was followed by laws barring non-Aryan citizens from academic careers. In 1943 the family fled the German occupation and lived underground in Florence."
    cites: [{source: S1, locator: "Manifesto per la Difesa della Razza"}]
  practice_gap:
    gap: aligned
    evidence: "The 2006 and 2009 interviews state the lay stance. The Pontifical Academy, which she names in 2009, is an honor in the same interview as the denial of belief."
    cites: [{source: S3, locator: "Pontifical Academy"}]

institutions:
  - {value: "University of Turin", role: "medical student, then returned after the war", kind: university, years: "to 1936; from 1945", certainty: 1.0, cites: [{source: S1, locator: "Turin"}], how_known: "The autobiography."}
  - {value: "Washington University, St. Louis", role: "researcher, then associate professor (1956) and full professor (1958-1977)", kind: university, years: "1947-1977", certainty: 1.0, cites: [{source: S1, locator: "St. Louis"}], how_known: "The autobiography. She arrived in the fall of 1947."}
  - {value: "Institute of Cell Biology of the Italian National Council of Research, Rome", role: "director", kind: "research institute", years: "1969-1978", certainty: 1.0, cites: [{source: S1, locator: "1969 to 1978"}], how_known: "The autobiography. A research unit in Rome from 1962 is also stated."}
collaborators:
  - {value: "Giuseppe Levi", relation: "teacher", years: "Turin; again in the home laboratory", certainty: 1.0, cites: [{source: S1, locator: "Giuseppe Levi"}], how_known: "The autobiography. Not a roster id in this file."}
  - {value: "Viktor Hamburger", relation: collaborator, years: "from 1947", certainty: 1.0, cites: [{source: S1, locator: "Viktor Hamburger"}], how_known: "The autobiography: his 1934 article was the start of the home experiments, and he invited her to St. Louis. Not a roster id in this file."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 378"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The death date is the Nobel page's later note, one source, and the place is not given."
    - "The 1951 date is La Repubblica. The autobiography does not print it. The papers were not opened."
    - "The Times interview was read on a repost, not on the Times site."
    - "The word atheist was not in the two interviews read. The code uses her 'I cannot believe in God'."
  open_questions:
    - "The Times page itself, if the repost has changed a word."
    - "In Praise of Imperfection, if it states the same denial earlier than 2006."
    - "A sentence of hers on whether living nature has exceptions would move B off the inference."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Rita Levi-Montalcini"
    citation: "Levi-Montalcini, Rita. Biographical. In Les Prix Nobel / The Nobel Prizes 1986, edited by Wilhelm Odelberg. Stockholm: Nobel Foundation, 1987. The page adds that she died on 30 December 2012. https://www.nobelprize.org/prizes/medicine/1986/levi-montalcini/biographical/"
    url: "https://www.nobelprize.org/prizes/medicine/1986/levi-montalcini/biographical/"
    accessed: 2026-12-12
    reliability_note: "Her autobiographical sketch for the prize. The death sentence is the site's later note, not a sentence in the 1986 sketch. In Praise of Imperfection is named and was not opened."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, institutions, collaborators, timing, religion_conformity]
  - id: S2
    type: primary
    kind: other
    author: "Leonetta Bentivoglio"
    citation: "Bentivoglio, Leonetta. 'Rita Levi Montalcini, vita da Nobel.' La Repubblica, 16 April 2006. https://www.repubblica.it/2006/04/sezioni/scienza_e_tecnologia/intervista-levi-montalcini/intervista-levi-montalcini/intervista-levi-montalcini.html"
    url: "https://www.repubblica.it/2006/04/sezioni/scienza_e_tecnologia/intervista-levi-montalcini/intervista-levi-montalcini/intervista-levi-montalcini.html"
    accessed: 2026-12-12
    reliability_note: "The newspaper's own page. Used for her Italian sentences on being lay, and for the 1951 date of the first observation. Interview (P8)."
    source_quality: "newspaper interview"
    used_for: [contribution, worldview, religion_conformity, timing]
  - id: S3
    type: primary
    kind: other
    author: "Richard Owen"
    citation: "Owen, Richard. 'The Secret of Longevity: No Food, No Husband and No Regrets.' The Times, 27 April 2009. Read as reposted at https://globalag.igc.org/health/world/2009/longevity.htm which names women.timesonline.co.uk."
    url: "https://globalag.igc.org/health/world/2009/longevity.htm"
    accessed: 2026-12-12
    reliability_note: "A repost of the Times article, not the Times site. The quotations used are marked as hers in that text. Capped as a web copy of an interview."
    source_quality: "unofficial web copy"
    used_for: [basics, contribution, childhood, worldview, heritage, religion_conformity, timing]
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
  - id: S5
    type: primary
    kind: other
    author: "Enric González"
    year: 2005
    citation: "González, Enric. Interview with Rita Levi-Montalcini. 'Vivimos dominados por impulsos de bajo nivel, como hace 50.000 años.' El País, 15 May 2005. https://elpais.com/diario/2005/05/15/domingo/1116129153_850215.html"
    url: "https://elpais.com/diario/2005/05/15/domingo/1116129153_850215.html"
    accessed: 2026-12-31
    reliability_note: "The newspaper's own interview page. Her answers are printed in the first person. Used for B, and for the agnostic self-description that is not used to rescore A."
    source_quality: "newspaper interview"
    used_for: [worldview]
---

# Rita Levi-Montalcini

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Rita Levi-Montalcini was born in Turin on 22 April 1909 and died on 30 December 2012 [S1]. In 1951, in St. Louis, she saw the effect later called the Nerve Growth Factor [S2]. In 2005 she said evolution was not directed by a divine being, and that humans stand above the laws of causality that led here [S5]. In 2006 she said she was totally lay [S2]. In 2009 she said she cannot believe in God [S3]. primary_system ATHE at 0.5. A 4 at 0.7. B 3 at 0.7 (interview). mid_basin false. She would plot, dark and hollow. The chart image was not redrawn.

## Life and work

The autobiography gives the parents, the refusal of a purely domestic role at twenty, Turin in 1936, Giuseppe Levi, the racial laws, the bedroom laboratory, Florence, and the years in St. Louis from 1947 to 1977 [S1]. The Nobel page dates the death [S1].

## Contribution and impact

La Repubblica dates the first observation of the growth effect to 1951 [S2]. The Times names the Nobel Prize of 1986 for that discovery [S3]. The coarse band is 20c_late. The papers were not opened.

## Childhood and education

She grew up in Turin with no religious instruction, and she says the family did not impose religion [S3]. At twenty she made up the school subjects her father's plan had left out, and she entered medicine [S1]. That childhood is not the adult code.

## Adult working worldview

In La Repubblica she says she is not orthodox, does not go to synagogue, is totally lay, and was told to be a free thinker [S2]. In the Times she says she envies those who believe in God but cannot, and that she cannot believe in a deity who rewards, punishes, and holds people. What lives on, she says, is the message, not a soul [S3]. In El País she says the evolutionary development was not directed by a divine being, and that the neocortex has placed humans above the laws of causality that led here [S5]. B is 3 at 0.7. She also calls herself agnostic in that interview [S5]. A is not lowered on that label in this pass.

## Heritage (context only)

She says she felt Jewish and Italian, and that she had no religious instruction [S3]. That does not set the code.

## Timing

The span used is 1951. She was 42 [S1, S2]. The interviews are 2006 and 2009. No reversal was found, so those sentences are the ones scored.

## Lane B notes (labeled belief model)

She does not identify a God with the world [S3]. The discovery is an experiment, not a geometric system in the pages read [S2]. B now rests on her causal-laws sentence, not on the discovery alone [S5]. Belief, not a finding.

## Open questions

The Times site, if the repost differs. The autobiography book, if the denial is earlier. Whether the 2005 self-description as agnostic, beside the Times sentence 'I cannot believe in God', should cap A under P38. That was not decided here.

## Research log

- 2026-12-12: Read the Nobel autobiographical sketch, the 16 April 2006 Repubblica interview, and the repost of Richard Owen's Times article of 27 April 2009. Did not open In Praise of Imperfection, the 1951 papers, or the Times site itself. Did not use the Odifreddi interview. The word atheist was not in the pages read.
- 2026-12-31: Read the 15 May 2005 El País interview. B moves from inference at 0.5 to 3 at 0.7 on her causal-laws sentence. She calls herself agnostic in that interview. A was not rescored. She would plot dark and hollow.
---
