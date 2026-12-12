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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Britannica article. A 0 at 0.7: Christ was God, and he believes in heaven, hell, and the devil as a real person. B 1 at 0.7: miracles, including the resurrection, are not to be ruled out, and visible possession is no longer common. Would plot dark, in the interventionist column. mid_basin false. Draft, not reviewed."}

identity:
  id: scalia-antonin
  display_name: "Antonin Scalia"
  roster:
    canonical_name: "Antonin Scalia"
    rank: 470
    F: 1
    models: [GPT]
    band: "single-source (1)"
    status: core
    field: law
    field_bucket: "politics / law / military"
  full_name: {value: "Antonin Gregory Scalia", certainty: 0.7, cites: [{source: S1, locator: "Also known as"}], how_known: "The Britannica article's also-known-as line. One source for the middle name."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Antonin Gregory Scalia", kind: other}

basics:
  birth:
    date: {value: "1936-03-11", certainty: 0.7, cites: [{source: S1, locator: "born March 11, 1936"}], how_known: "The Britannica article body. One source."}
    place: {value: "Trenton, New Jersey", modern_name: "Trenton, New Jersey, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Trenton"}], how_known: "The Britannica article body. One source."}
  death:
    date: {value: "2016-02-13", certainty: 0.7, cites: [{source: S1, locator: "died February 13, 2016"}], how_known: "The Britannica article body. One source."}
    place: {value: "Shafter, Texas", modern_name: "Shafter, Texas, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Shafter"}], how_known: "The Britannica article. One source for the place."}
  first_lasting_contribution_year: {value: 1986, certainty: 0.7, cites: [{source: S1, locator: "1986"}], how_known: "He took the Supreme Court seat in 1986. The article treats originalism and textualism, worked out in the opinions from that seat, as the lasting contribution. An earlier article or opinion was not used to start the year."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1986"}], how_known: "1986 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "New Jersey"}], how_known: "The United States is North America in the region list."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Supreme Court"}], how_known: "The Court sits in the United States."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "he"}, {source: S2, locator: "he"}], how_known: "The article and the interview."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "opinions"}], how_known: "The opinions and the interview are English."}
  occupations: {value: ["judge", "law professor", "lawyer"], certainty: 0.7, cites: [{source: S1, locator: "associate justice"}], how_known: "The Britannica article."}

contribution:
  primary_domain: law
  era_bucket: 20c_late
  fields: {value: ["constitutional law", "statutory interpretation"], certainty: 0.7, cites: [{source: S1, locator: "originalism"}, {source: S1, locator: "2016"}], how_known: "From the 1986 seat through 2016. The method was set in the late twentieth century. The coarse band is 20c_late. The service continues past 2000."}
  lasting_original_contributions:
    - {value: "Originalism and textualism as a judicial method", year: 1986, kind: theory, lasting: "The article says he endorsed fixed-meaning interpretation, originalism for the Constitution and textualism for statutes, and that textualism is a method he helped establish.", certainty: 0.7, cites: [{source: S1, locator: "originalism"}], how_known: "The Britannica article. The opinions were not opened for a God sentence."}
  evidence_of_impact:
    - {value: "Associate justice of the Supreme Court, 1986 to 2016, confirmed unanimously.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "unanimous confirmation"}], how_known: "The Britannica article."}
  major_works:
    - {value: "Supreme Court opinions, including the majority in District of Columbia v. Heller", year: 2008, kind: other, certainty: 0.7, cites: [{source: S1, locator: "Heller"}], how_known: "The article names Heller (2008) among the opinions. The opinion was not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Originalism and textualism, as he practiced them on the Court, are a lasting method in American law.", certainty: 0.7, cites: [{source: S1, locator: "textualism"}], how_known: "The Britannica article."}

childhood:
  family_religion: {value: "A Roman Catholic high school in New York. His father was a Sicilian immigrant.", certainty: 0.7, cites: [{source: S1, locator: "Roman Catholic high school"}], how_known: "The Britannica article. A parish practice at home is not described."}
  family_religious_practice: {value: UNKNOWN, how_known: "The school is named. A home practice is not."}
  parents_and_household:
    - {value: "Father, a Sicilian immigrant, taught Romance languages at Brooklyn College.", role: father, certainty: 0.7, cites: [{source: S1, locator: "father"}], how_known: "The Britannica article. The father's name is not in the pages used."}
    - {value: "Mother, Italian American, taught elementary school.", role: mother, certainty: 0.7, cites: [{source: S1, locator: "mother"}], how_known: "The Britannica article."}
  household_circumstances: {value: UNKNOWN, how_known: "The parents' work is named. Nothing further."}
  schooling:
    - {value: "A Roman Catholic high school in New York City.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "high school"}], how_known: "The Britannica article. The school's name is not given there."}
    - {value: "Georgetown University, A.B. 1957. Harvard Law School, 1960, Harvard Law Review.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Georgetown"}], how_known: "The Britannica article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "New York"}], how_known: "Inferred. Italian at home is not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1986-2016", certainty: 0.7, cites: [{source: S1, locator: "1986"}, {source: S1, locator: "2016"}], how_known: "The Court years. The 2010 speech and the 2013 interview are inside the span."}
  nominal_affiliations:
    - {value: "In 2013 he speaks as someone who holds Catholic dogma, including heaven, hell, and the devil as a real person.", certainty: 0.7, cites: [{source: S2, locator: "Catholic doctrine"}], how_known: "(interview) New York Magazine, 4 October 2013."}
  self_described_science_religion_relation: {value: "He says a faith with no rational basis is a false faith, and that it is irrational to reject the possibility of miracles, including the resurrection, without looking.", certainty: 0.7, cites: [{source: S4, locator: "rational basis"}], how_known: "A news report of his speech on 21 October 2010. He does not state a general law for ordinary physical events."}
  primary_system: {value: CHRIST, basis: recorded_interview, certainty: 0.7, cites: [{source: S2, locator: "Catholic doctrine"}, {source: S3, locator: "Jesus Christ was God"}], how_known: "(interview) He holds Catholic dogma, and the printed speech says the belief under discussion is that Jesus Christ was God. One step short of 1.0 because the speech book was not opened.", alternatives: [{value: CLTHEI, note: "If the code follows the miracles and the devil as a real person, rather than the church he names, the code is interventionist personal theism.", cites: [{source: S4, locator: "miracles in general"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Catholic dogma, and the speech's line that Jesus Christ was God."}
    - {code: CLTHEI, reason: "The alternative, if the miracles and the devil carry the code and the church is only the name."}
    - {code: CLASS_THEISM, reason: "The Creator in the speech is a personal God. He also names the church and the miracles, so the classical code is not the one used."}
    - {code: ATHE, reason: "Against: he treats not believing in God as the devil's success, and he says he believes in the devil."}
  lio_axes:
    A_locus: {value: 0, basis: recorded_interview, certainty: 0.7, cites: [{source: S3, locator: "Jesus Christ was God"}, {source: S2, locator: "not believe in God"}], how_known: "(interview) Certainty 0.7. The speech book was not opened. The law review prints the speech as his. He is happy with God in heaven, and Christ was God, the Creator. That is a person, not the world.", alternatives: [{value: 1, note: "If the incarnation he defends means God is not placed outside the world, A is 1. He does not say outside in those words.", cites: [{source: S3, locator: "the Creator"}]}], rationale: "At the transcendent pole. The printed speech defends the belief that Jesus Christ was God and speaks of the Creator. In the interview he speaks of God as a person people are gotten not to believe in, and of heaven as where one is with God. Not identified with the world."}
    B_cause: {value: 1, basis: recorded_interview, certainty: 0.7, cites: [{source: S4, locator: "miracles in general"}, {source: S3, locator: "Lourdes and Fatima"}, {source: S2, locator: "doesn't happen very much anymore"}], how_known: "(interview) Scored on the account of nature (P6). He is not a scientist (P30). He says it is irrational to reject miracles in general, and the resurrection in particular, without looking. The speech lists miracles at Lourdes and Fatima. In the interview, the devil's visible acts, pigs and possession, do not happen much anymore.", alternatives: [{value: 0, note: "If the resurrection, Lourdes, and Fatima are the account, with no limit, B is 0. The interview limits how often the visible acts happen.", cites: [{source: S3, locator: "rose from the grave"}]}], rationale: "Leans to miracle. He holds that miracles happen and should not be ruled out beforehand. He also says the devil's visible possessions are no longer common. He does not state a general law for ordinary events, so this is not B 3 and not B 2. The limit keeps it off the pole."}
    C_ledger: {value: 0, basis: recorded_interview, certainty: 0.7, cites: [{source: S2, locator: "heaven and hell"}, {source: S3, locator: "burn in hell"}], how_known: "(interview) He says of course he believes in heaven and hell, and that everyone is going to one or the other. The speech says those who love God rise and are happy with him, and those who do not burn in hell.", alternatives: [{value: 1, note: "He says he does not know whether Judas is in hell. If particular judgments are withheld, C leans rather than sits on the pole.", cites: [{source: S2, locator: "Judas"}]}], rationale: "At the ledger pole. Reward and punishment of persons: heaven or hell. He does not claim to know which person goes where."}
    D_authority: {value: 2, basis: recorded_interview, certainty: 0.7, cites: [{source: S4, locator: "rational basis"}, {source: S4, locator: "Thou Shalt Not Lie"}], how_known: "(interview) A faith with no rational basis is false. On the Court, the only article of faith he says plays a part is not lying. The speech also says the church pronounces the will of God.", alternatives: [{value: 1, note: "If the church's pronouncement is the authority and reason only filters a baseless faith, D is 1.", cites: [{source: S3, locator: "will of God"}]}], rationale: "D 2. Reason can set a faith aside as false. Judging is not run by the rest of the faith. The church still has a domain: it pronounces the will of God. Neither cancels the other."}
    E_scope: {value: UNKNOWN, how_known: "Lourdes and Fatima are named miracles. Nothing read says the rules differ for an in-group across ordinary events (P7). Heaven and hell are on C."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S3, locator: "Jesus Christ was God"}, {source: S4, locator: "miracles in general"}], how_known: "(interview) A is 0 and B is 1, both at 0.7. The false branch is A at most 1 with B at most 1 (P4). The alternative on A is 1 and on B is 0, so both readings meet it.", note: "He would plot. The column is the interventionist side."}
  statements:
    - text: "You believe in heaven and hell? Oh, of course I do. ... Everyone is going one place or the other. ... I even believe in the Devil. ... Of course! Yeah, he's a real person. ... What he's doing now is getting people not to believe in him or in God."
      cites: [{source: S2, locator: "heaven and hell"}]
      date: "2013-10-04"
      context: "Interview with Jennifer Senior, New York Magazine, published 4 October 2013. The questions are the interviewer's. His answers are joined here."
      axes: [A_locus, C_ledger, B_cause]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview) The magazine page. A recording was not heard."
    - text: "To believe, first and foremost, that Jesus Christ was God. (Why the notion that the Creator should become a bull is as unsophisticated as the notion that Zeus should become a bull.) Or to believe that he was born of a virgin. (Well, I mean, Really!) That he actually, physically, rose from the grave. ... Or the belief in miracles as at Lourdes and Fatima. Or, finally, the belief that those who love God and obey his commands will rise from the dead, in their bodies, and be happy with him forever in heaven; and that those who do not will burn in hell."
      cites: [{source: S3, locator: "p. 108"}]
      context: "Printed in a law review as his words from Scalia Speaks, page 108. The book was not opened. Line breaks in the review were joined."
      axes: [A_locus, B_cause, C_ledger]
      kind: other
      verified_against: "secondary quotation"
      verified_on: 2026-12-12
      note: "The review presents the paragraph as the confession he gave in talks. The date of the talk is not in the review."
    - text: "What is irrational is to reject a priori, with no investigation, the possibility of miracles in general and of Jesus Christ's resurrection in particular."
      cites: [{source: S4, locator: "miracles in general"}]
      date: "2010-10-21"
      context: "Speech to the St. Thomas More Society of Maryland, Annapolis, 21 October 2010, as quoted by the Catholic News Service report."
      axes: [B_cause, D_authority]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "A news report of the speech, with this sentence in quotation marks. A recording was not heard."
  changes_over_life: []
  coder_notes: "Coder's call: A is 0 because he defends Christ as God, the Creator, and a heaven with God. B is 1 because he holds miracles and also says the devil's visible acts are no longer common. He would plot dark. Scalia Speaks itself was not opened. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The article says he was the first Supreme Court justice of Italian ancestry. His father was a Sicilian immigrant.", certainty: 0.7, cites: [{source: S1, locator: "Italian ancestry"}], how_known: "The Britannica article."}
  religious_heritage_by_birth: {value: "A Roman Catholic high school.", certainty: 0.7, cites: [{source: S1, locator: "Roman Catholic high school"}], how_known: "The article. A baptism is not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "The school is named. A catechism text is not."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1986-2016", certainty: 0.7, cites: [{source: S1, locator: "1986"}, {source: S1, locator: "2016"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 50, certainty: 0.7, cites: [{source: S1, locator: "1936"}, {source: S1, locator: "1986"}], how_known: "1986 minus 1936, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is at 3 or 4. A is 0 and B is 1."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The speeches are inside the span and are not a LIO-type score.", certainty: 0.7, cites: [{source: S2, locator: "2013"}], how_known: "The interview and the speeches."}
  worldview_during_major_work: {value: "The 2010 speech and the 2013 interview are inside the Court years.", certainty: 0.7, cites: [{source: S4, locator: "2010"}, {source: S2, locator: "2013"}], how_known: "Both dates fall in 1986-2016."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is a method of reading legal texts, not a formal system.", certainty: 0.7, cites: [{source: S1, locator: "textualism"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S1, locator: "Georgetown"}], how_known: "The law degree is adulthood. A geometric form is not dated."}
  circle_present: {value: "no", rationale: "He speaks of Christ as God and of the Creator, and of heaven with God. That is not identifying God with the world.", certainty: 0.7, cites: [{source: S3, locator: "the Creator"}], how_known: "The speech as printed. Lane B only."}
  reading: "Lane B, as belief, not a finding. A personal God and a ledger of heaven and hell are not the labeled circle. The fear hypothesis is not applied."
  notes: "The interview and the speeches are Lane A. This block does not change them."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "In 2013 he says heaven, hell, and the devil as a real person are Catholic doctrine, and he says he believes them. The 2010 speech is to a Catholic lawyers' society, and he tells the archdiocesan paper that the only article of faith in his judging is not lying."
    cites: [{source: S2, locator: "Catholic doctrine"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in the United States in his Court years."
  practice_gap:
    gap: aligned
    evidence: "The interview states heaven, hell, and the devil as beliefs he holds, and he calls them Catholic doctrine. No contrary document was read."
    cites: [{source: S2, locator: "Catholic doctrine"}]

institutions:
  - {value: "Georgetown University", role: "A.B., 1957; later on the faculty, 1977", kind: university, years: "1957", certainty: 0.7, cites: [{source: S1, locator: "Georgetown"}], how_known: "The Britannica article."}
  - {value: "Harvard Law School", role: "law degree, 1960", kind: university, years: "1960", certainty: 0.7, cites: [{source: S1, locator: "Harvard"}], how_known: "The Britannica article."}
  - {value: "Supreme Court of the United States", role: "associate justice", kind: "government or state body", years: "1986-2016", certainty: 0.7, cites: [{source: S1, locator: "Supreme Court"}], how_known: "The Britannica article."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 470"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Scalia Speaks was not opened. The confession paragraph is the law review's quotation of page 108."
    - "The 2010 miracle sentence is a news report of the speech, not a recording."
  open_questions:
    - "The speech book, if opened, would show whether the confession paragraph is one talk and what year it was given."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Brian P. Smentkowski"
    citation: "Smentkowski, Brian P. \"Antonin Scalia.\" Encyclopaedia Britannica. https://www.britannica.com/biography/Antonin-Scalia"
    url: "https://www.britannica.com/biography/Antonin-Scalia"
    accessed: 2026-12-12
    reliability_note: "The signed article body. The Quick Facts box was not used as a source of its own. The article does not quote him on God."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: other
    author: "Antonin Scalia"
    citation: "Scalia, Antonin. Interview by Jennifer Senior. \"In Conversation: Antonin Scalia.\" New York Magazine, 4 October 2013. https://nymag.com/news/features/antonin-scalia-2013-10/"
    url: "https://nymag.com/news/features/antonin-scalia-2013-10/"
    accessed: 2026-12-12
    reliability_note: "His answers in the published interview. A recording was not heard. Interview ceiling."
    source_quality: "newspaper interview"
    used_for: [worldview, religion_conformity]
  - id: S3
    type: secondary
    kind: "journal article"
    author: "Michael V. Hernandez"
    citation: "Hernandez, Michael V. \"The Faith and Morals of Justice Antonin Scalia.\" Intercultural Human Rights Law Review 14 (2019). The confession paragraph is quoted from Antonin Scalia, Scalia Speaks: Reflections on Law, Faith, and Life, page 108. https://engagedscholarship.csuohio.edu/cgi/viewcontent.cgi?article=2115&context=fac_articles"
    url: "https://engagedscholarship.csuohio.edu/cgi/viewcontent.cgi?article=2115&context=fac_articles"
    accessed: 2026-12-12
    reliability_note: "A law review quoting his collected speeches. The book was not opened, so the paragraph stays a secondary quotation and the talk's date is not taken from the review."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
  - id: S4
    type: primary
    kind: other
    author: "Antonin Scalia"
    citation: "Scalia, Antonin. Remarks to the St. Thomas More Society of Maryland, Annapolis, 21 October 2010. Quoted by George P. Matysek Jr., Catholic News Service, in \"Scalia on Faith and the Nation,\" National Catholic Register, 29 October 2010. https://www.ncregister.com/news/scalia-on-faith-and-the-nation"
    url: "https://www.ncregister.com/news/scalia-on-faith-and-the-nation"
    accessed: 2026-12-12
    reliability_note: "A news report that puts the miracle sentence and the rational-basis sentence in quotation marks. A recording was not heard."
    source_quality: "newspaper interview"
    used_for: [worldview, religion_conformity]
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

# Antonin Scalia

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Antonin Scalia was born in Trenton on 11 March 1936 and died in Shafter, Texas, on 13 February 2016 [S1]. He was an associate justice of the Supreme Court from 1986 to 2016 [S1]. In a 2013 interview he says he believes in heaven and hell, and that the devil is a real person [S2]. A printed speech says the belief is that Jesus Christ was God, the Creator, and it lists miracles at Lourdes and Fatima [S3]. In 2010 he said it is irrational to reject miracles in general, and the resurrection, without looking [S4]. primary_system is CHRIST. A is 0 at 0.7. B is 1 at 0.7. mid_basin is false. He would plot dark, on the interventionist side of the chart. The chart image was not redrawn.

## Life and work

A Catholic high school, Georgetown, and Harvard Law, then teaching, the Justice Department, and the Court from 1986 [S1].

## Contribution and impact

The span used is 1986 to 2016. The coarse band is 20c_late. The article credits him with helping to establish textualism [S1].

## Childhood and education

The article names a Roman Catholic high school and a Sicilian father [S1]. A home practice is not described.

## Adult working worldview

He says everyone is going to heaven or to hell, and that the devil is a real person who now works by getting people not to believe in God [S2]. The printed speech defends the belief that Christ was God and that he rose, and it names miracles at Lourdes and Fatima [S3]. He says a faith with no rational basis is false, and that ruling out miracles beforehand is irrational [S4]. A is 0. B is 1. C is 0. D is 2. mid_basin is false because A is at most 1 and B is at most 1.

## Heritage (context only)

Italian ancestry and the Catholic school are the heritage lines [S1]. Nothing further was read.

## Timing

He was 50 in 1986 [S1]. The speech and the interview are inside the span. No axis is at 3 or 4.

## Lane B notes (labeled belief model)

The work is a way of reading legal texts [S1]. He does not identify God with the world [S3]. Belief, not a finding.

## Open questions

Opening Scalia Speaks would date the confession paragraph. The opinions were not opened for a sentence on whether ordinary physical events have exceptions.

## Research log

- 2026-12-12: Read the Britannica article body, the New York Magazine interview of 4 October 2013, the 2019 law review's quotation of Scalia Speaks page 108, and the Catholic News Service report of the 21 October 2010 speech. The speech book was not opened.
