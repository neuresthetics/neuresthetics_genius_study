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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from his Nobel autobiography, the 1999 press release, and the Caltech oral history. God from the 2009 Fountain interview. primary_system ISLAM at 0.7. A 1 at 0.7 (alt 0). B 3 at 0.5 from the femtochemistry, inference (alt 4). D 2 at 0.7 (alt 3). C BELOW_THRESHOLD. E BELOW_THRESHOLD. mid_basin BELOW_THRESHOLD because B is 0.5. Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: zewail-ahmed
  display_name: "Ahmed Zewail"
  roster:
    canonical_name: "Ahmed Zewail"
    rank: 423
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Ahmed Zewail", certainty: 1.0, cites: [{source: S1, locator: "title"}, {source: S2, locator: "Ahmed H. Zewail"}], how_known: "The Nobel autobiographical page and the press release. The press release adds the middle initial H. The autobiography uses Ahmed."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. An Arabic form of the name is not given."}
  aliases: []

basics:
  birth:
    date: {value: "1946-02-26", certainty: 1.0, cites: [{source: S1, locator: "February 26, 1946"}], how_known: "His Nobel autobiography. The press release says 1946 and does not give the day."}
    place: {value: "Damanhur, Egypt", modern_name: "Damanhur, Egypt", polity_then: "Egypt", certainty: 1.0, cites: [{source: S1, locator: "Damanhur"}, {source: S2, locator: "born in 1946 in Egypt"}], how_known: "He says he was born in Damanhur, near Disuq, and that the childhood was in Disuq. The press release says Egypt."}
  death:
    date: {value: "2016-08-02", certainty: 0.7, cites: [{source: S1, locator: "died on 2 August 2016"}], how_known: "The Nobel page adds the date after the autobiography. One source for the day. The oral-history preface says he did not live to finish sessions planned for the second half of 2016, and does not give the day."}
    place: {value: UNKNOWN, how_known: "The death date is on the Nobel page. The place is not."}
  first_lasting_contribution_year: {value: 1987, certainty: 0.7, cites: [{source: S3, locator: "30th anniversary"}, {source: S2, locator: "end of the 1980s"}], how_known: "Aspaturian's 2017 preface says that year is the 30th anniversary of the femtochemistry breakthrough, which counts back to 1987. The press release says the experiments were at the end of the 1980s and does not print 1987. The papers were not opened."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S3, locator: "1987"}, {source: S2, locator: "1980s"}], how_known: "1987 is in this bucket (P2). A later year in the same decade would be in it too."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 1.0, cites: [{source: S1, locator: "Egypt"}, {source: S2, locator: "Egypt"}], how_known: "Egypt is Middle East and North Africa in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Caltech"}], how_known: "The press release places the femtochemistry at Caltech, after the Pennsylvania doctorate and two years at Berkeley. The Alexandria years are earlier."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "only son"}, {source: S2, locator: "he"}], how_known: "He says he is the only son. The press release uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the autobiography"}, {source: S4, locator: "the interview"}], how_known: "The autobiography, the press release, and the interviews that were read are English. An Arabic text of his was not opened."}
  occupations: {value: ["chemist", "professor"], certainty: 0.7, cites: [{source: S2, locator: "California Institute of Technology"}], how_known: "The press release: professor at Caltech, Linus Pauling Chair of Chemical Physics from 1990."}

contribution:
  primary_domain: chemistry
  era_bucket: 20c_late
  fields: {value: ["physical chemistry", "femtochemistry"], certainty: 0.7, cites: [{source: S2, locator: "femtochemistry"}, {source: S3, locator: "1987"}], how_known: "The dated window used for the coarse band is 1987. That year is in 20c_late. The press release does not date the last experiment in the series."}
  lasting_original_contributions:
    - {value: "Femtosecond spectroscopy of chemical reactions, the work that made it possible to watch atoms move while bonds break and form", year: 1987, kind: method, lasting: "The press release calls it the birth of femtochemistry and says the method is now used on gases, liquids, solids, surfaces, polymers, and on steps in vision and photosynthesis.", certainty: 0.7, cites: [{source: S2, locator: "end of the 1980s"}, {source: S3, locator: "30th anniversary"}], how_known: "The press release describes the experiments. The year is the preface's count. He is a scientist: this is a result about chemical reactions in nature (P30). The papers were not opened."}
  evidence_of_impact:
    - {value: "Nobel Prize in Chemistry, 1999, for femtosecond spectroscopy of the transition states of chemical reactions", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "12 October 1999"}], how_known: "The press release."}
  major_works:
    - {value: "Voyage through Time: Walks of Life to the Nobel Prize", year: 2002, kind: book, certainty: 0.7, cites: [{source: S1, locator: "Voyage through Time"}, {source: S4, locator: "p. 15"}], how_known: "The Nobel page names the 2002 book. The Fountain interview quotes page 15. The book itself was not opened. It is not a new chemical result."}
  honours:
    - {value: "Nobel Prize in Chemistry", year: 1999, certainty: 0.7, cites: [{source: S2, locator: "1999"}], how_known: "The press release."}
  definition_fit: {value: "clearly meets", rationale: "Femtochemistry is a lasting original method for watching chemical reactions. The Nobel Prize marks it.", certainty: 0.7, cites: [{source: S2, locator: "1999"}], how_known: "The press release."}

childhood:
  family_religion: {value: "Muslim", certainty: 0.7, cites: [{source: S4, locator: "grew up as a Muslim"}], how_known: "The 2009 interview. He says he is proud of growing up as a Muslim in Egypt. Childhood, not by itself the adult code. The autobiography describes Disuq and the Sidi Ibrahim mosque and does not use the word Muslim in the opening."}
  family_religious_practice: {value: "He says that as a boy he went to the mosque to pray and then to study, and that the imam told the boys to achieve in knowledge.", certainty: 0.7, cites: [{source: S4, locator: "we would pray"}], how_known: "The interview, including his account of the town mosque. The book page he is asked about was not opened."}
  parents_and_household:
    - {value: "He is the only son, with three sisters. His father worked for the government and also had his own business, and was liked in the town. His mother devoted herself to the children.", role: parents, certainty: 1.0, cites: [{source: S1, locator: "only son"}], how_known: "The autobiography. The parents' names are not given."}
    - {value: "Uncle Rizk, respected for his wisdom, self-educated, and important in his boyhood. The family put a sign reading Dr. Ahmed on the study door while he was still a boy.", role: uncle, certainty: 1.0, cites: [{source: S1, locator: "Uncle Rizk"}], how_known: "The autobiography."}
  household_circumstances: {value: "The childhood he describes is in Disuq, on the Rosetta branch of the Nile, with the family known in Damanhur. The family's hope was a degree abroad and a university post.", certainty: 1.0, cites: [{source: S1, locator: "Disuq"}], how_known: "The autobiography."}
  schooling:
    - {value: "Preparatory school in Disuq", stage: "grammar or secondary school", certainty: 1.0, cites: [{source: S1, locator: "Disuq's preparatory school"}], how_known: "The autobiography. Who ran the school is not said."}
    - {value: "University of Alexandria, faculty of science, bachelor's degree, 1967. He says he started in 1963 and was placed in a special chemistry group.", stage: university, run_by: "state or municipal", years: "1963-1967", certainty: 0.7, cites: [{source: S3, locator: "graduated in '67"}, {source: S1, locator: "Alexandria"}], how_known: "The oral history gives 1963 and 1967. The autobiography describes the faculty of science, the special chemistry group, and a first-class degree, and does not print those years. The press release says he studied at Alexandria."}
    - {value: "University of Pennsylvania, PhD, 1974", stage: university, years: "to 1974", certainty: 0.7, cites: [{source: S2, locator: "1974"}], how_known: "The press release. The autobiography describes the appointment as a demonstrator in Alexandria and the wish to go on. The supervisor's name is in the oral-history abstract, not scored here."}
  early_mathematics: {value: "other", certainty: 1.0, cites: [{source: S1, locator: "mechanics"}], how_known: "He says that in his teens a hard problem in mechanics thrilled him, including the forces on a car on a hill. That is not named as Euclid."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Mechanics problems are described. A proof course before about 18 is not."}
  early_science_exposure:
    - {value: "As a boy he built a small apparatus in his bedroom, from his mother's oil burner and glass tubes, to see wood become a burning gas and a liquid.", certainty: 1.0, cites: [{source: S1, locator: "oil burner"}], how_known: "The autobiography. He notes the danger of burning the house."}
  key_early_reading: []
  childhood_mentors:
    - {value: "Uncle Rizk, who he says taught him an appreciation for critical analysis", certainty: 1.0, cites: [{source: S1, locator: "Uncle Rizk"}], how_known: "The autobiography."}
  languages_in_childhood: {value: UNKNOWN, how_known: "The childhood is in Disuq and Damanhur. He does not name the home language in the pages read. Arabic is not inferred here from the place."}
  notable_events:
    - {value: "On the first Thursday of each month the family listened to Um Kulthum for more than three hours, and he says her voice was often in the background while he studied.", certainty: 1.0, cites: [{source: S1, locator: "Um Kulthum"}], how_known: "The autobiography. Not a worldview score."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1987", certainty: 0.7, cites: [{source: S3, locator: "1987"}, {source: S2, locator: "end of the 1980s"}], how_known: "The breakthrough year used above. The press release describes a series and does not date its end. He died in 2016. Later papers were not dated in the pages read."}
  nominal_affiliations:
    - {value: "He describes himself as a Muslim who grew up with the mosque, and he quotes the Qur'an as his own summary of a social problem.", certainty: 0.7, cites: [{source: S4, locator: "a Muslim"}], how_known: "The 2009 interview. No mosque office is named for the adult years."}
  self_described_science_religion_relation: {value: "In the 2009 interview he says he does not see a conflict between religion and science, that he needs rationality, and that God created him with a passion. He also says his faith is in life, in the universe, in himself, and in God.", certainty: 0.7, cites: [{source: S4, locator: "no conflict"}, {source: S4, locator: "God created me"}], how_known: "(interview) The Fountain interview. The 2015 oral history says religion and secular life do not have to collide, and that science is not in collision with religion."}
  primary_system: {value: ISLAM, basis: recorded_interview, certainty: 0.7, cites: [{source: S4, locator: "in God, of course"}], how_known: "(interview) He says he grew up as a Muslim, that he is a Muslim, that he has faith in God, and that he takes a Qur'an verse as his summary. That is the religion as he confesses it. Not CLASS_THEISM: no argument from the world to a necessary existent. Not DEISM: he does not reject revelation. Not CLTHEI: these pages do not have him state regular miracles.", alternatives: [{value: CLTHEI, note: "If 'God created me' plus faith in God is read as a popular interventionist God, the code is CLTHEI. He does not, in the pages read, state petition or miracles in nature. He rejects television preaching that God will wreak vengeance, as not the Islam of his youth.", cites: [{source: S4, locator: "God created me"}, {source: S3, locator: "wreak vengeance"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The science is his work, not a second metaphysics he published beside the Muslim confession."}
  candidate_codes_considered:
    - {code: ISLAM, reason: "He says he is a Muslim, quotes the Qur'an as his own summary, and states faith in God."}
    - {code: CLASS_THEISM, reason: "Against: no a-posteriori argument to a simple necessary God. The confession is the code."}
    - {code: CLTHEI, reason: "The creator sentence could be read that way. He does not state miracles or answered petition in nature, and he sets aside the vengeance preaching."}
    - {code: DEISM, reason: "Against: he accepts the Qur'an as a text he uses. He does not reject revelation (P27)."}
    - {code: ATHE, reason: "Against: he states faith in God and rejects the claim that a rational scientist must not believe in a religion."}
  lio_axes:
    A_locus: {value: 1, basis: recorded_interview, certainty: 0.7, cites: [{source: S4, locator: "God created me"}], how_known: "(interview) The creator sentence and the faith sentence are the interview. He does not say that God is the world, and he does not in these sentences describe regular intervention. Alternative 0 if the creator is read as a transcendent person set over the world.", alternatives: [{value: 0, note: "A personal creator who made him, if read as outside the world, is the interventionist pole.", cites: [{source: S4, locator: "in God, of course"}]}], rationale: "Leans interventionist: a personal God who created him, and faith in that God. The pole is not filled out, because these sentences do not place God outside as a ruler of events, and they do not describe miracles."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S2, locator: "femtochemistry"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30). No sentence of his was read that says nature is exceptionless or that names one exception. P35: working science is B 3 at 0.5, with 4 as the alternative, never 4. The 'no conflict' sentence is about religion and science as practices. It is not a law of nature.", alternatives: [{value: 4, note: "If the femtosecond account is read as an exceptionless chemistry, B is 4. The papers do not say that, and they were not opened.", cites: [{source: S2, locator: "chemical reactions"}]}], rationale: "Leans LIO, from the work alone: chemical reactions are tracked as atomic motions on a clock, with no stated exemption. Not a statement, so not B 4."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He takes Qur'an 13:11, as the interview prints it, as his summary of why a people's condition does not change until they change. That is one verse used for a social argument. It is not a scored ledger of persons. The vengeance preaching is one he says was not the Islam of his youth.", note: "The verse, in the interview's English, is that God will not change the good condition of the people as long as they do not change their state of goodness themselves."}
    D_authority: {value: 2, basis: recorded_interview, certainty: 0.7, cites: [{source: S4, locator: "I need the rationality"}, {source: S4, locator: "verbatim from the Qur'an"}], how_known: "(interview) Two domains in the one interview: he says he needs rationality, and he also takes a Qur'an verse as the summary of the social question. The oral history agrees there is no collision and does not assign the domains, so it is not cited on this value. Alternative 3 if the verse is only an illustration.", alternatives: [{value: 3, note: "He also says a good Muslim has the garden of knowledge and chooses, and that forbidding reading is not critical thinking. If the verse has no final say, D is 3.", cites: [{source: S4, locator: "garden of knowledge"}]}], rationale: "D 2: reason is what he says he needs for the argument, and the Qur'an is still a text he uses for the social diagnosis. Neither is said to cancel the other. Not D 4."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The press release applies the same method to gases, the eye, and chlorophyll. That is the Academy's account of the method, not his statement that one order covers every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 1 at 0.7, and the alternative 0 is also at most 1. B is 3 only at 0.5. The true branch needs both at 0.7 or above. The false branches are A at least 3, or A at most 1 with B at most 1. Neither holds.", note: "B is the axis under the bar."}
  statements:
    - text: "First of all, God created me with a passion for whatever I do."
      cites: [{source: S4, locator: "God created me"}]
      date: "2009"
      context: "Fountain interview, January-February 2009. Asked what keeps him motivated after the Nobel Prize, and whether his background as a Muslim plays a role."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview)"
    - text: "So I think it's that kind of faith in life, in the universe, in myself, and in God, of course—all of this makes me who I am."
      cites: [{source: S4, locator: "in God, of course"}]
      date: "2009"
      context: "The same answer, after he says he was challenged to show that a Muslim who grew up with mosques could achieve something."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview) The page's apostrophe in it's is printed here as a straight mark."
    - text: "Religion is very important for people for a variety of reasons and I don't see a conflict between the two."
      cites: [{source: S4, locator: "conflict"}]
      date: "2009"
      context: "Asked whether religion and science can coexist. He has just said that some of the best minds are religious people."
      axes: [D_authority]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview)"
    - text: "I have always thought, even today, and I have written about this—that religion and secular life do not have to be in collision. [...] It's the same as those who are anti-science because of the fact that they think it's in collision with religion. It is not."
      cites: [{source: S3, locator: "do not have to be in collision"}]
      date: "2015"
      context: "Caltech oral history, on the Nasser years and whether a secular government and the religious tradition were in conflict."
      axes: [D_authority]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "(interview) The cut is one sentence, 'Actually, I feel that people don't understand that, and this is sad.' The 1987 anniversary in the preface is the interviewer's count, not this answer."
  changes_over_life:
    - {value: "In the oral history he says the vengeance preaching he sees on television was not the Islam of his youth. He does not describe a change in his own confession between the 1987 work and the 2009 interview.", certainty: 0.7, cites: [{source: S3, locator: "wreak vengeance"}, {source: S4, locator: "a Muslim"}], how_known: "The contrast is between the public preaching and the Islam he remembers. It is not scored as a second phase of his own view. P31: the 2009 and 2015 sentences count for the 1987 span."}
  coder_notes: "Coder's call: ISLAM, not CLTHEI, because miracles and petition are not in the pages read. Coder's call: A 1 with 0 as the alternative. Coder's call: B 3 at 0.5 from the work, not from the no-conflict sentence. Coder's call: D 2 from the Fountain interview alone. The oral history is quoted and not cited on the value. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "He says the Zewails are well known in Damanhur, and he describes an Egyptian childhood in Disuq.", certainty: 1.0, cites: [{source: S1, locator: "the Zewails"}], how_known: "The autobiography. Context only."}
  religious_heritage_by_birth: {value: "Muslim", certainty: 0.7, cites: [{source: S4, locator: "grew up as a Muslim"}], how_known: "The interview. Not the adult code by itself. The adult confession is scored separately, from the same interview's later sentences."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Mosque prayer as a boy is described. A named initiation is not."}
  childhood_catechism: {value: UNKNOWN, how_known: "The imam's encouragement to learn is described. A catechism text is not."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1987", certainty: 0.7, cites: [{source: S3, locator: "1987"}], how_known: "See working_years. The series may run later in the decade. The end year was not printed."}
  age_at_first_lasting_contribution: {value: 41, certainty: 0.7, cites: [{source: S1, locator: "1946"}, {source: S3, locator: "1987"}], how_known: "1987 minus 1946, no month adjustment (P30). The year is the preface's count."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement of his was scored at 3 or 4. B is an inference from the work, which is not an LIO-type view. D is 2."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored sentences are a creator God and a two-domain authority. Neither is 3 or 4.", certainty: 0.7, cites: [{source: S4, locator: "God created me"}], how_known: "The interview."}
  worldview_during_major_work: {value: "The Muslim confession and the no-conflict sentences are from 2009 and 2015. He describes the Islam of his youth as already his, and no reversal is documented.", certainty: 0.7, cites: [{source: S4, locator: "a Muslim"}, {source: S3, locator: "even today"}], how_known: "P31. The sentences are after 1987 and agree with the upbringing he describes."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "Femtosecond spectroscopy times the motions of atoms in a reaction against a laser clock.", certainty: 0.7, cites: [{source: S2, locator: "femtosecond"}], how_known: "The press release. Lane B only. It is not a finding that the form caused the view."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S2, locator: "end of the 1980s"}], how_known: "The method is the Caltech work. The boyhood burner is not that form."}
  circle_present: {value: "no", rationale: "He states a God who created him, and faith in God, and he does not identify that God with nature.", certainty: 0.7, cites: [{source: S4, locator: "God created me"}], how_known: "His sentences. Lane B only."}
  reading: "Lane B, as belief, not a finding. A creator God beside a laboratory account of reactions is the shape the mid-basin test asks about, and B is under the test's bar. The fear hypothesis is not applied."
  notes: "The childhood mosque is in the heritage fields, not in the scores."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: muslim
    detail: "2009 interview: he says he grew up as a Muslim, that he is a Muslim, and that he has faith in God. He quotes a Qur'an verse as his summary."
    cites: [{source: S4, locator: "a Muslim"}]
  conformity_pressure:
    level: unknown
    evidence: "The oral history describes Nasser jailing the Muslim Brotherhood, which is a sanction in the setting, and it does not document a penalty for the kind of Muslim practice he describes. His own pages do not record a charge against him."
  practice_gap:
    gap: aligned
    evidence: "The 2009 interview states the Muslim confession, quotes the Qur'an, and says there is no conflict with science. The 2015 oral history keeps that no-collision sentence. No adult text in the pages read drops the confession."
    cites: [{source: S4, locator: "in God, of course"}]

institutions:
  - {value: "University of Alexandria", role: "student, then demonstrator", kind: university, years: "1963-1967, and after the degree", certainty: 0.7, cites: [{source: S3, locator: "1967"}, {source: S1, locator: "demonstrator"}], how_known: "The oral history dates the degree. The autobiography describes the demonstrator post."}
  - {value: "University of Pennsylvania", role: "doctoral student", kind: university, years: "to 1974", certainty: 0.7, cites: [{source: S2, locator: "1974"}], how_known: "The press release."}
  - {value: "University of California, Berkeley", role: "postdoctoral work", kind: university, years: "about two years after 1974", certainty: 0.7, cites: [{source: S2, locator: "two years at Berkeley"}], how_known: "The press release. The start month is not given."}
  - {value: "California Institute of Technology", role: "professor; Linus Pauling Chair of Chemical Physics from 1990", kind: university, years: "from about 1976", certainty: 0.7, cites: [{source: S2, locator: "Caltech"}, {source: S3, locator: "40th anniversary"}], how_known: "The press release places him at Caltech for the work and names the chair from 1990. The oral-history preface says 2016 was the 40th anniversary of his arrival, which counts back to 1976."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 423"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The 1987 year is the interviewer's anniversary count in the 2017 preface, not a sentence of his, and not a paper's date. The press release says the end of the 1980s."
    - "Voyage through Time was not opened. The Fountain interview quotes page 15 and he answers in that setting."
    - "The death day is only on the Nobel page's added line."
    - "The femtochemistry papers were not opened. B is the working science, not a quotation."
  open_questions:
    - "A paper or a page of Voyage through Time that states whether chemical change has an exception. That would move B off the inference."
    - "The Arabic text of the Independent commentary, if it adds a sentence about God and natural law."
    - "The place of death."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Ahmed Zewail"
    citation: "Zewail, Ahmed. Biographical. Nobel Prize outreach, from the text written for the 1999 prize. https://www.nobelprize.org/prizes/chemistry/1999/zewail/biographical/"
    url: "https://www.nobelprize.org/prizes/chemistry/1999/zewail/biographical/"
    accessed: 2026-12-12
    reliability_note: "His autobiographical sketch for the Nobel Foundation. The line 'Ahmed Zewail died on 2 August 2016' is an addition on the same page, after the copyright notice of the sketch. Used for the life. Not for the 2009 sentences on God."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, heritage, institutions]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "The Royal Swedish Academy of Sciences"
    citation: "The Royal Swedish Academy of Sciences. Press release, 12 October 1999. The Nobel Prize in Chemistry 1999, to Ahmed H. Zewail. https://www.nobelprize.org/prizes/chemistry/1999/press-release/"
    url: "https://www.nobelprize.org/prizes/chemistry/1999/press-release/"
    accessed: 2026-12-12
    reliability_note: "The Academy's press release. Used for the content of the prize, the doctorate, Berkeley, Caltech, and the date range of the experiments. Not a substitute for the papers."
    source_quality: other
    used_for: [identity, basics, contribution, institutions, worldview]
  - id: S3
    type: primary
    kind: other
    author: "Ahmed Zewail"
    citation: "Zewail, Ahmed. Oral history interview with Heidi Aspaturian, June-November 2015. Archives, California Institute of Technology. https://digital.archives.caltech.edu/collections/OralHistories/OH_Zewail_A/OH_Zewail_A.pdf"
    url: "https://digital.archives.caltech.edu/collections/OralHistories/OH_Zewail_A/OH_Zewail_A.pdf"
    accessed: 2026-12-12
    reliability_note: "The archive's transcript of the oral history. His answers are his words. The 1987 and 1976 counts are in Aspaturian's 2017 preface, not in an answer. Interview (P8) for the answers."
    source_quality: "primary / own words"
    used_for: [basics, contribution, childhood, worldview, institutions, timing]
  - id: S4
    type: primary
    kind: other
    author: "The Fountain"
    citation: "The Fountain. 'Science in the Islamic world: an interview with Nobel Laureate Ahmed Zewail.' Fountain Magazine, issue 67, January-February 2009. https://fountainmagazine.com/all-issues/2009/issue-67-january-february-2009/science-in-the-islamic-world-an-interview-with-nobel-laureate-ahmed-zewail/"
    url: "https://fountainmagazine.com/all-issues/2009/issue-67-january-february-2009/science-in-the-islamic-world-an-interview-with-nobel-laureate-ahmed-zewail/"
    accessed: 2026-12-12
    reliability_note: "The magazine's own text of the interview. The interviewer's name is not in the byline. A note at the end names Nuh Gedik, then a postdoctoral scholar in Zewail's group, without saying he asked the questions. Interview (P8)."
    source_quality: "newspaper interview"
    used_for: [worldview, religion_conformity, childhood, timing]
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

# Ahmed Zewail

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Ahmed Zewail was born in Damanhur, Egypt, on 26 February 1946, and died on 2 August 2016 [S1]. The 1999 Nobel Prize in Chemistry marked femtosecond spectroscopy, the work of watching atoms move during a chemical reaction [S2]. In a 2009 interview he says God created him with a passion, that he has faith in God, and that he sees no conflict between religion and science [S4]. primary_system ISLAM at 0.7. A 1 at 0.7 (alternative 0). B 3 at 0.5 (alternative 4). D 2 at 0.7 (alternative 3). mid_basin below the bar, because B is 0.5. He would plot, faded and hollow. The chart image was not redrawn.

## Life and work

The childhood he describes is Disuq, the Sidi Ibrahim mosque, and Alexandria [S1, S4]. The press release gives the Pennsylvania doctorate in 1974, two years at Berkeley, and the chair at Caltech [S2]. The oral-history preface counts his arrival at Caltech as 1976 [S3].

## Contribution and impact

The press release places the experiments at the end of the 1980s [S2]. The 2017 preface calls 2017 the thirtieth anniversary of the breakthrough, which is 1987 [S3]. The coarse band is 20c_late. Voyage through Time (2002) is the autobiography the interview quotes. It was not opened, and it is not a chemical result [S1, S4].

## Childhood and education

He is the only son [S1]. He says he grew up as a Muslim and that the mosque was where the boys prayed and then studied [S4]. Mechanics problems and a bedroom burner are the early science [S1]. That childhood is not the adult code by itself.

## Adult working worldview

He says God created him, and that his faith is in life, the universe, himself, and God [S4]. He says a rational scientist need not refuse religion, that he needs rationality, and that he takes a Qur'an verse as his summary of a social failure [S4]. In 2015 he says religion and science do not have to collide, and that vengeance preaching was not the Islam of his youth [S3]. The chemistry is a clocked account of reactions, with no sentence of his that nature has no exceptions [S2]. B is that inference.

## Heritage (context only)

The Damanhur family and the Muslim upbringing are his account [S1, S4]. They do not set the code on their own. The adult sentences do.

## Timing

The span used is 1987. He was 41 in that year [S1, S3]. The God sentences are 2009 and 2015, after the span. No reversal is documented, so they are the ones scored. None of them is a 3 or a 4, and the inference is not an LIO-type view.

## Lane B notes (labeled belief model)

The laser clock is the form [S2]. The God he states created him and is not identified with nature [S4]. The mid-basin test is not met, because B is at 0.5. Belief, not a finding.

## Open questions

A page that says whether a reaction can break the pattern. The Arabic commentary, if it adds a sentence on law. The place of death.

## Research log

- 2026-12-12: Read the Nobel autobiographical sketch, the 1999 chemistry press release, the Caltech oral-history PDF including Aspaturian's preface, and the Fountain interview of 2009. Did not open the femtochemistry papers or Voyage through Time.
