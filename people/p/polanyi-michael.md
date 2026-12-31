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
    - {date: 2026-12-31, by: "Grok Bot", summary: "A moves from below the bar to 2 at 0.5. The closing of Science, Faith and Society (1946) says he will not conjecture how near the source of society's purposes is to God, and that knowledge of reality will reveal to us God in man and society. That places God in man and society, and it does not say God is only the world. B stays 3 at 0.7. mid_basin has no branch because A is 2, and A is only at 0.5. He would plot faded. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopedia.com and the Polanyi Society. In the 1947 talk What to Believe he says he accepts the truth of natural causation, and that magic is denied by modern Europeans. B 3 at 0.7. The same talk describes belief in God without a sentence that says he holds it. A stays below the bar. Would not plot. Draft, not reviewed."}

identity:
  id: polanyi-michael
  display_name: "Michael Polanyi"
  roster:
    canonical_name: "Michael Polanyi"
    rank: 1051
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: philosophy-science
    field_bucket: philosophy
  full_name: {value: "Michael Polanyi", certainty: 1.0, cites: [{source: S1, locator: "Michael Polanyi"}, {source: S2, locator: "Michael Polanyi"}], how_known: "Encyclopedia.com and the Polanyi Society."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters. A Hungarian form was not copied here."}
  aliases: []

basics:
  birth:
    date: {value: "1891-03-11", certainty: 0.7, cites: [{source: S1, locator: "March 11, 1891"}, {source: S2, locator: "1891"}], how_known: "Encyclopedia.com gives 11 March 1891. The Polanyi Society gives 1891. The day rests on one source, so 0.7."}
    place: {value: "Budapest, Hungary", modern_name: "Budapest, Hungary", polity_then: "Austria-Hungary", certainty: 1.0, cites: [{source: S1, locator: "Budapest, Hungary"}, {source: S2, locator: "Budapest"}], how_known: "Encyclopedia.com and the Polanyi Society."}
  death:
    date: {value: "1976-02-22", certainty: 0.7, cites: [{source: S1, locator: "February 22, 1976"}, {source: S2, locator: "1976"}], how_known: "Encyclopedia.com gives the day. The Polanyi Society gives 1976."}
    place: {value: UNKNOWN, how_known: "The two pages read do not give a death place."}
  first_lasting_contribution_year: {value: 1917, certainty: 0.7, cites: [{source: S1, locator: "doctorate in 1917"}], how_known: "Encyclopedia.com dates the adsorption doctorate to 1917. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1917"}], how_known: "1917 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 1.0, cites: [{source: S1, locator: "Hungary"}, {source: S2, locator: "Budapest"}], how_known: "Hungary is Eastern Europe."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Manchester"}, {source: S2, locator: "Manchester"}], how_known: "Berlin, then Manchester from 1933, then Oxford. The later chairs are in the United Kingdom, which is Northern Europe. Berlin is Western Europe. The longer later work is in Britain."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Encyclopedia.com uses he."}
  languages_of_work: {value: [English, German], certainty: 0.5, cites: [{source: S3, locator: "the talk"}, {source: S1, locator: "Karlsruhe"}], how_known: "The 1947 talk is in English. The Karlsruhe and Berlin years are in the German university world. Held at 0.5 because the languages are inferred from the places and the talk."}
  occupations: {value: ["physical chemist", "physician", "philosopher"], certainty: 1.0, cites: [{source: S1, locator: "physical chemist"}, {source: S2, locator: "physical chemist"}], how_known: "Encyclopedia.com and the Polanyi Society."}

contribution:
  primary_domain: chemistry
  era_bucket: 20c_early
  fields: {value: ["physical chemistry", "philosophy of science"], certainty: 0.7, cites: [{source: S1, locator: "adsorption"}, {source: S2, locator: "Personal Knowledge"}], how_known: "The dated window used is 1917 to 1958. More of those years fall before 1950, so the coarse band is 20c_early. The roster field is philosophy of science. The first lasting work is the chemistry."}
  lasting_original_contributions:
    - {value: "The doctoral work on adsorption of gases by solids", year: 1917, kind: theory, lasting: "Encyclopedia.com says the thesis earned the doctorate and the attention of Einstein and Fritz Haber.", certainty: 0.7, cites: [{source: S1, locator: "1917"}], how_known: "Encyclopedia.com."}
    - {value: "Personal Knowledge, from the Gifford Lectures of 1951 and 1952", year: 1958, kind: work, lasting: "The Polanyi Society calls it his magnum opus. Encyclopedia.com says it proposed that discovery is guided by personal commitment.", certainty: 1.0, cites: [{source: S1, locator: "1958"}, {source: S2, locator: "1958"}], how_known: "Two sources. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Senior research fellow at Merton College, Oxford, 1958", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "Encyclopedia.com. One source."}
  major_works:
    - {value: "Science, Faith and Society", year: 1946, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1946"}], how_known: "Encyclopedia.com."}
    - {value: "Personal Knowledge", year: 1958, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1958"}, {source: S2, locator: "1958"}], how_known: "Two sources."}
  honours:
    - {value: "Senior research fellow, Merton College", year: 1958, certainty: 0.7, cites: [{source: S1, locator: "Merton"}], how_known: "Encyclopedia.com."}
  definition_fit: {value: "clearly meets", rationale: "The adsorption work and Personal Knowledge are lasting original work.", certainty: 0.7, cites: [{source: S2, locator: "magnum opus"}], how_known: "The Polanyi Society."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Encyclopedia.com describes a liberal intellectual household. It does not name a family religion on the page read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Fifth child of Michael Pollacsek, a civil engineer, and Cecilia Wohl.", certainty: 0.7, cites: [{source: S1, locator: "Michael Pollacsek"}], how_known: "Encyclopedia.com."}
  household_circumstances: {value: "A Budapest household Encyclopedia.com describes as intellectually rich.", certainty: 0.7, cites: [{source: S1, locator: "Budapest"}], how_known: "Encyclopedia.com."}
  schooling:
    - {value: "University of Budapest from 1908. Doctor of Medicine, 1913. Chemistry at Karlsruhe. Adsorption doctorate, 1917.", stage: university, years: "1908-1917", certainty: 0.7, cites: [{source: S1, locator: "1913"}, {source: S1, locator: "1917"}], how_known: "Encyclopedia.com."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "First scientific paper in 1910, while a student.", certainty: 0.7, cites: [{source: S1, locator: "1910"}], how_known: "Encyclopedia.com. He was about 19."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1917-1958", certainty: 0.7, cites: [{source: S1, locator: "1917"}, {source: S1, locator: "1958"}], how_known: "From the adsorption doctorate to Personal Knowledge."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 1947 talk he says science and the usual interpretation of events by natural causes are one type of knowledge, and that religion can stand beside science without impairing either.", certainty: 0.7, cites: [{source: S3, locator: "natural causes"}], how_known: "What to Believe, the 1947 talk, printed from the typescript."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The 1947 talk describes the belief in God, communion with God, and the faith of Christians. He says 'our belief in God' and 'we must struggle for our faith' to a Student Christian Movement audience. He does not say 'I believe in God.' CHRIST was considered and not coded. Personal Knowledge was searched and not used as a confession: the God sentences there analyse worship.", note: "The talk describes the faith. It does not confess it in the first person."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The 1947 talk and the baptism reported by Torrance. Against: the talk does not say he believes, and Torrance is a colleague's report, not Polanyi's sentence."}
    - {code: CLASS_THEISM, reason: "No argument from the world to God was scored."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: 2, basis: written_profession, certainty: 0.5, support: single, cites: [{source: S5, locator: "God in man and society"}], how_known: "The closing of Science, Faith and Society. He says he will not conjecture how near the source of society's purposes is to God, and that knowledge of reality and the acceptance of obligations will reveal to us God in man and society. That is a God found in man and society, and a God he does not identify with the world. Certainty 0.5 because the text was read in an unofficial web PDF, the printed page was not compared, and because the sentence can be read as immanent. Alternative 3 if God in man and society is the immanent pole. Alternative 1 if the God he will not locate is a person distinct from man and society. Alternative BELOW_THRESHOLD if the sentence is only a hope about modern man.", alternatives: [{value: 3, note: "If 'God in man and society' identifies God with human life, A is 3. He does not say God is man or society.", cites: [{source: S5, locator: "God in man and society"}]}, {value: 1, note: "If the God he refuses to locate is a person outside man and society, A is 1. The sentence places the revealed God in man and society.", cites: [{source: S5, locator: "return to God"}]}, {value: BELOW_THRESHOLD, note: "If the sentence only predicts that modern man will return to God, and does not place God, A stays below the bar. He says the knowledge will reveal God in man and society.", cites: [{source: S5, locator: "I would express my belief"}]}], rationale: "Mixed. He expects God to be revealed in man and society, and he will not say how near that source is to God. Not A 0: he does not place God outside. Not A 4: he does not deny God."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.7, support: single, cites: [{source: S3, locator: "natural causation"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). In the 1947 talk he says he is prepared to accept as true that an enlightened community knows the truth of natural causation, and that modern Europeans deny magic. He does not say events have no exceptions, so not 4. Certainty 0.7 because a named alternative keeps it off 1.0, and because the printed text is the Society's transcription of the typescript. Alternative 4 if denying magic is a ban on every exception. Alternative BELOW_THRESHOLD if he is only describing the modern outlook and not stating his own account.", alternatives: [{value: 4, note: "If the denial of magic means no event has an exception, B is 4. He does not say that.", cites: [{source: S3, locator: "deny its existence"}]}, {value: BELOW_THRESHOLD, note: "If 'I for one' only accepts a description of how modern Europeans were brought up, B stays below the bar. He says he is prepared to accept the truth of natural causation.", cites: [{source: S3, locator: "I for one"}]}], rationale: "Leans LIO, on nature: he accepts natural causation and treats magic as an error of upbringing. Not B 4, because he does not rule exceptions out."}
    C_ledger: {value: UNKNOWN, how_known: "The talk discusses moral motives. It does not state a ledger of divine reward or punishment."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "side by side"}], how_known: "Two domains. He says science and religion stand on equal footing, side by side, and that a comprehensive test restores religion beside natural science. Neither is given the right to overrule the other in the talk. Alternative 3 if religion's say is only one limited point. He gives religion its own confessional domain.", alternatives: [{value: 3, note: "If standing side by side means religion keeps only a limited exception, D is 3. He gives religion a domain of its own.", cites: [{source: S3, locator: "equal footing"}]}], rationale: "Mixed: natural science explains events by natural causes, and religion keeps the confessional domain. Neither cancels the other in this talk."}
    E_scope: {value: UNKNOWN, how_known: "The natural-causation sentence does not say whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 2 at 0.5 and B is 3 at 0.7. A at 2 has no branch, and A is only at 0.5 (P4, P6).", note: "He would plot faded. The test has no branch for A 2. That was not decided."}
  statements:
    - text: "I for one at any rate am prepared to accept this as true, and I would expect that most modern men would accept it also, if they were called upon to explain their position in this matter."
      cites: [{source: S3, locator: "I for one"}]
      date: "1947"
      context: "What to Believe. 'This' is that an enlightened community knows the truth of natural causation, against the magical explanation of a death."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The Society's printing of the 1947 typescript. The Chicago manuscript was not compared."
    - text: "It tries to elucidate the many difficult problems which arise from the belief that we as finite men have communion with God, the perfect and everlasting Being."
      cites: [{source: S3, locator: "communion with God"}]
      date: "1947"
      context: "What to Believe, the paragraph on theology. He is describing religion's theoretical aspect."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "A description of the belief, not a sentence that says he holds it. The 1946 closing is the sentence used for A."
    - text: "How near that source is to God I shall not try to conjecture. But I would express my belief that modern man will eventually return to God through the clarification of his cultural and social purposes. Knowledge of reality and the acceptance of obligations which guide our consciences, once firmly realized, will reveal to us God in man and society."
      cites: [{source: S5, locator: "God in man and society"}]
      date: "1946"
      context: "Science, Faith and Society, the Riddell Memorial Lectures, the closing paragraph."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Read in a web PDF of the 1946 lectures. The printed page was not compared. Certainty stays 0.5."
  changes_over_life: []
  coder_notes: "Coder's call: A 2 at 0.5 from the 1946 closing. God in man and society is neither only outside nor only the world. B stays 3 at 0.7. He would plot faded. mid_basin has no branch and was not decided. Torrance's report that he was a Christian was not used as his confession."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Budapest.", certainty: 1.0, cites: [{source: S1, locator: "Budapest"}, {source: S2, locator: "Budapest"}], how_known: "Two sources. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The pages read do not name a birth religion."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Torrance reports a baptism in 1919. That report was not used as a scored fact."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1917-1958", certainty: 0.7, cites: [{source: S1, locator: "1917"}, {source: S1, locator: "1958"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 26, certainty: 0.7, cites: [{source: S1, locator: "1891"}, {source: S1, locator: "1917"}], how_known: "1917 minus 1891 (P30)."}
  first_evidence_of_lio_type_views: {value: "1947, What to Believe: the truth of natural causation.", year: 1947, certainty: 0.7, cites: [{source: S3, locator: "natural causation"}], how_known: "The talk is inside the span."}
  lio_views_relative_to_major_work: {value: "during major work", certainty: 0.7, cites: [{source: S3, locator: "1947"}], how_known: "1947 is inside 1917-1958."}
  worldview_during_major_work: {value: "The 1947 talk accepts natural causation and describes belief in God without confessing it.", certainty: 0.7, cites: [{source: S3, locator: "natural causation"}], how_known: "The talk."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The early work is physical chemistry. The later work is philosophy in prose.", certainty: 0.5, cites: [{source: S1, locator: "adsorption"}], how_known: "Encyclopedia.com. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "Kaiser Wilhelm"}], how_known: "Lane B only."}
  circle_present: {value: "no", rationale: "The talk does not identify God with nature.", certainty: 0.5, cites: [{source: S3, locator: "God"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. Natural causation, with no scored locus, is not the mid-basin shape."
  notes: "The talk is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The 1947 talk addresses a Christian student audience and describes belief in God. It does not state his own affiliation. The baptism report was not used."
  conformity_pressure:
    level: unknown
    evidence: "Encyclopedia.com says he resigned from the Kaiser Wilhelm Institute in 1933 in protest against the dismissal of Jewish professors. That is a political and racial pressure. It is not documented here as a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions:
  - {value: "Kaiser Wilhelm Institute for Physical Chemistry", role: researcher, years: "from 1923", kind: "research institute", certainty: 0.7, cites: [{source: S1, locator: "1923"}], how_known: "Encyclopedia.com."}
  - {value: "University of Manchester", role: "chair of physical chemistry, then social studies", years: "1933-1958", kind: university, certainty: 1.0, cites: [{source: S1, locator: "Manchester"}, {source: S2, locator: "Manchester"}], how_known: "Encyclopedia.com and the Polanyi Society. The Society says the Manchester post began in 1933."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 1051"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth day rests on Encyclopedia.com. Another page not used here gives 12 March."
    - "The death place was not on the two life pages read."
    - "What to Believe was read in the Polanyi Society's printing of the typescript."
    - "The roster field is philosophy-science. The first lasting contribution is the chemistry, so primary_domain is chemistry."
  open_questions:
    - "A sentence of his that says he believes in God, or that he does not. That would move A."
    - "The Chicago typescript, compared with the Society's printing."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Michael Polanyi. Encyclopedia.com. Born 11 March 1891, Budapest. Adsorption doctorate, 1917. Manchester from 1933. Personal Knowledge, 1958. Died 22 February 1976. https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/michael-polanyi"
    url: "https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/michael-polanyi"
    accessed: 2026-12-26
    reliability_note: "A Gale biography on Encyclopedia.com."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, religion_conformity]
  - id: S2
    type: tertiary
    kind: "institutional page"
    author: "The Polanyi Society"
    citation: "Michael Polanyi. The Polanyi Society. Born and raised in Budapest, 1891-1976. Manchester from 1933. Personal Knowledge, 1958, from the Gifford Lectures of 1951 and 1952. https://polanyisociety.org/michael-polanyi/"
    url: "https://polanyisociety.org/michael-polanyi/"
    accessed: 2026-12-26
    reliability_note: "The Society's brief biography."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, institutions]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Michael Polanyi"
    year: 1947
    citation: "Polanyi, Michael. 'What to Believe.' Talk to the Student Christian Movement, Manchester, spring 1947. Printed in Tradition and Discovery 46:2 (2020). 'the truth of natural causation.' 'communion with God, the perfect and everlasting Being.' https://polanyisociety.org/TAD%20WEB%20ARCHIVE/TAD46-2/Polanyi-TAD46-2-pg21-28-pdf.pdf"
    url: "https://polanyisociety.org/TAD%20WEB%20ARCHIVE/TAD46-2/Polanyi-TAD46-2-pg21-28-pdf.pdf"
    accessed: 2026-12-26
    reliability_note: "The Society's printing of the typescript. The manuscript was not compared."
    source_quality: "primary / own words"
    used_for: [worldview, timing]
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "Michael Polanyi"
    year: 1946
    citation: "Polanyi, Michael. Science, Faith and Society. Riddell Memorial Lectures, 1946. London: Oxford University Press. Closing: 'will reveal to us God in man and society.' Web PDF. https://raw.githubusercontent.com/peatysharing/bibliography/main/Michael%20Polanyi/1946%20-%20Michael%20Polanyi%20-%20Science%2C%20Faith%20And%20Society.pdf"
    url: "https://raw.githubusercontent.com/peatysharing/bibliography/main/Michael%20Polanyi/1946%20-%20Michael%20Polanyi%20-%20Science%2C%20Faith%20And%20Society.pdf"
    accessed: 2026-12-31
    reliability_note: "An unofficial web PDF of the 1946 lectures. The printed page was not compared."
    source_quality: "unofficial web copy"
    used_for: [worldview]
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

# Michael Polanyi

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Michael Polanyi was born on 11 March 1891 in Budapest and died on 22 February 1976 [S1]. The adsorption doctorate is dated 1917, and Personal Knowledge appeared in 1958 [S1] [S2]. In 1947 he said he accepted the truth of natural causation [S3]. In 1946 he wrote that knowledge of reality will reveal God in man and society [S5]. A is 2 at 0.5. B is 3 at 0.7. He would plot faded. The chart image was not redrawn.

## Life and work

Budapest, Berlin, Manchester, and Oxford [S1] [S2].

## Contribution and impact

The span used is 1917 to 1958. The coarse band is 20c_early.

## Childhood and education

Budapest, medicine, and the adsorption doctorate [S1].

## Adult working worldview

The 1947 talk accepts natural causation [S3]. The 1946 lectures place the revealed God in man and society [S5]. A is 2 at 0.5. B is 3 at 0.7. He would plot faded.

## Heritage (context only)

Born in Budapest [S1] [S2]. A birth religion was not stated.

## Timing

He was 26 in 1917 [S1].

## Lane B notes (labeled belief model)

The early work is chemistry [S1]. No circle was scored. Belief, not a finding.

## Open questions

A printed-page check of the 1946 closing. The mid_basin branch for A 2 is Jason's.

## Research log

- 2026-12-31: Read the closing of Science, Faith and Society in a web PDF. A moves to 2 at 0.5. He would plot faded. The chart image was not redrawn.
- 2026-12-26: Read Encyclopedia.com, the Polanyi Society biography, and What to Believe. Personal Knowledge was searched for a confession and not used as one. A stays below the bar. B is 3 at 0.7. The chart image was not redrawn.
