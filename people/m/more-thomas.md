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
    - {date: 2026-12-31, by: "Grok Bot", summary: "B moves from unknown to 2 at 0.7. In A Dialogue Concerning Heresies, Book I chapter 8, the speaker marked 'quoth I' says God in working of miracles does nothing against nature, but some special benefit above nature, and that God may do what he will. The chapter heading calls that speaker the author. A stays 1 at 0.5. mid_basin stays below the bar: A is 0.5, and B 2 has no branch. He would plot faded. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the signed Britannica article and the 1911 Britannica. The last prayer, printed from the Yale text, addresses the Holy Trinity and asks to rejoice in the Blessed Body in the Sacrament. CHRIST at 0.5. A 1 at 0.5. B stays unknown: the prayer is about the soul, not the order of events. Utopia was not scored. Would not plot. Draft, not reviewed."}

identity:
  id: more-thomas
  display_name: "Thomas More"
  roster:
    canonical_name: "Thomas More"
    rank: 399
    F: 2
    models: [Gemini, Grok]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Thomas More", certainty: 1.0, cites: [{source: S1, locator: "Thomas More"}, {source: S2, locator: "THOMAS MORE"}], how_known: "Britannica scholars and the 1911 Britannica. Both also use Sir Thomas More."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases:
    - {name: "Sir Thomas More", kind: "title or honorific"}

basics:
  birth:
    date: {value: "1478-02-07", certainty: 1.0, cites: [{source: S1, locator: "February 7, 1478"}, {source: S2, locator: "7th of February 1478"}], how_known: "Two sources."}
    place: {value: "London, England", modern_name: "London, United Kingdom", polity_then: "England", certainty: 1.0, cites: [{source: S1, locator: "London, England"}, {source: S2, locator: "Milk Street"}], how_known: "Britannica gives London. The 1911 article gives Milk Street in London."}
  death:
    date: {value: "1535-07-06", certainty: 0.7, cites: [{source: S1, locator: "July 6, 1535"}, {source: S2, locator: "1535"}], how_known: "Britannica gives the day. The 1911 heading gives 1535. The day rests on one source, so 0.7."}
    place: {value: "London, England", certainty: 0.7, cites: [{source: S1, locator: "London"}], how_known: "Britannica. The 1911 article describes the trial and does not repeat the place in the lines used."}
  first_lasting_contribution_year: {value: 1516, certainty: 1.0, cites: [{source: S1, locator: "December 1516"}, {source: S2, locator: "1516"}], how_known: "Both pages date Utopia to 1516."}
  era_bucket: {value: "1400 to 1599", certainty: 1.0, cites: [{source: S1, locator: "1516"}, {source: S2, locator: "1516"}], how_known: "1516 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 1.0, cites: [{source: S1, locator: "England"}, {source: S2, locator: "London"}], how_known: "The United Kingdom is Northern Europe."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "London"}, {source: S2, locator: "London"}], how_known: "London, with embassies in the Low Countries. England is Northern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Britannica uses he."}
  languages_of_work: {value: [Latin, English], certainty: 0.7, cites: [{source: S1, locator: "Latin and in English"}, {source: S2, locator: "Latin"}], how_known: "Britannica says the Richard III history was written in Latin and in English. Utopia was published in Latin."}
  occupations: {value: ["lawyer", "statesman", "writer"], certainty: 1.0, cites: [{source: S1, locator: "statesman"}, {source: S2, locator: "lord chancellor"}], how_known: "Britannica and the 1911 article."}

contribution:
  primary_domain: philosophy
  era_bucket: early_modern
  fields: {value: ["political philosophy", "history"], certainty: 0.7, cites: [{source: S1, locator: "Utopia"}, {source: S1, locator: "Richard III"}], how_known: "The dated window used is 1516 to 1534. The coarse band is early_modern."}
  lasting_original_contributions:
    - {value: "Utopia", year: 1516, kind: work, lasting: "Britannica says the book coined the term and became the ancestor of the utopian romance. The 1911 article dates the Latin publication to 1516.", certainty: 1.0, cites: [{source: S1, locator: "1516"}, {source: S2, locator: "1516"}], how_known: "Two sources. The Utopian speeches were not scored (P42)."}
    - {value: "The History of King Richard III", year: 1518, kind: work, lasting: "Britannica says it was written between about 1513 and 1518, and that it is the first masterpiece of English historiography.", certainty: 0.7, cites: [{source: S1, locator: "1518"}], how_known: "Britannica. The end of the range is used as the listed year."}
    - {value: "A Dialogue of Comfort Against Tribulation", year: 1534, kind: work, lasting: "Britannica says he wrote it in the Tower and calls it a masterpiece of Christian wisdom and of literature.", certainty: 0.7, cites: [{source: S1, locator: "Dialogue of Comfort"}], how_known: "Britannica. The dialogue was not scored (P42). This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Lord chancellor of England, 1529-32", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "October 26, 1529"}], how_known: "Britannica."}
  major_works:
    - {value: "Utopia", year: 1516, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1516"}, {source: S2, locator: "1516"}], how_known: "Two sources."}
  honours:
    - {value: "Lord chancellor", year: 1529, certainty: 0.7, cites: [{source: S1, locator: "1529"}], how_known: "Britannica."}
  definition_fit: {value: "clearly meets", rationale: "Utopia is lasting original work. Britannica treats it as the ancestor of a literary genre.", certainty: 0.7, cites: [{source: S1, locator: "utopian romance"}], how_known: "Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages read do not name a childhood confession beyond the later Catholic life."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not described."}
  parents_and_household:
    - {value: "Eldest son of John More, a lawyer later knighted and made a judge.", certainty: 0.7, cites: [{source: S1, locator: "John More"}], how_known: "Britannica."}
  household_circumstances: {value: UNKNOWN, how_known: "The school and Morton's household are named. The household means are not described."}
  schooling:
    - {value: "St. Anthony's school in Threadneedle Street, then the household of John Morton, then Oxford for about two years.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "St. Anthony"}, {source: S2, locator: "St Anthony"}], how_known: "Britannica and the 1911 article."}
    - {value: "Lincoln's Inn from February 1496. Utter barrister in 1501.", stage: university, years: "1496-1501", certainty: 0.7, cites: [{source: S1, locator: "1496"}], how_known: "Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Britannica says Oxford gave him formal logic. That is university, not childhood."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "John Morton, in whose household he served.", certainty: 0.7, cites: [{source: S1, locator: "John Morton"}], how_known: "Britannica."}
  languages_in_childhood: {value: UNKNOWN, how_known: "Latin is named at Oxford. The childhood languages are not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1516-1534", certainty: 0.7, cites: [{source: S1, locator: "1516"}, {source: S1, locator: "Dialogue of Comfort"}], how_known: "From Utopia to the Dialogue written in the Tower. Britannica dates the imprisonment to 1534."}
  nominal_affiliations:
    - {value: "Britannica says he died in the faith of the Catholic Church, and that he was canonized in 1935.", certainty: 0.7, cites: [{source: S1, locator: "Catholic Church"}], how_known: "Britannica, reporting his scaffold words. The canonization is later recognition, not the code."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The prayer read does not state a science-and-religion relation."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.5, cites: [{source: S3, locator: "Holy Trinity"}, {source: S1, locator: "beautiful prayer"}], how_known: "The last prayer addresses the Holy Trinity, the Savior Christ, and the Catholic Church. Britannica says that in the days before the execution he wrote a beautiful prayer. Certainty 0.5 because the prayer is one document he did not publish, and because the Yale text was not compared. Alternative BELOW_THRESHOLD if the prayer is a set devotion rather than his confession. The sentences are in the first person.", alternatives: [{value: BELOW_THRESHOLD, note: "If the prayer is a compiled devotion and not his confession, the code stays below the bar. Britannica says he wrote a prayer in those days.", cites: [{source: S1, locator: "beautiful prayer"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The prayer names the Trinity, Christ, the Sacrament, and the Catholic Church."}
    - {code: CLTHEI, reason: "Against: the prayer asks for mercy and grace. It does not state a working account of miracles."}
    - {code: CLASS_THEISM, reason: "Against: the prayer is Christian devotion, not an argument from the world."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.5, support: corroborated, cites: [{source: S3, locator: "one Almighty God"}, {source: S1, locator: "beautiful prayer"}], how_known: "The prayer addresses one Almighty God, the Holy Trinity, and asks to be with Christ. He does not say God is outside the world, and he does not identify God with the world. Certainty 0.5 because this is one document he did not publish, and the Yale text was not compared. Alternative 0 if an Almighty God addressed as Lord is the full transcendent pole. Alternative BELOW_THRESHOLD if the prayer is not his confession.", alternatives: [{value: 0, note: "If the Almighty God of the prayer is a person outside the world, A is 0. The prayer does not say outside.", cites: [{source: S3, locator: "Almighty God"}]}, {value: BELOW_THRESHOLD, note: "If the prayer is a set form, A stays below the bar.", cites: [{source: S1, locator: "beautiful prayer"}]}], rationale: "Leans to a transcendent person. He prays to one Almighty God and to Christ. Not A 0: he does not say outside. Not A 3 or 4: he does not identify God with the world."}
    B_cause: {value: 2, basis: written_profession, certainty: 0.7, support: single, cites: [{source: S5, locator: "Book I, chapter 8"}], how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The Dialogue was published in his lifetime. The chapter heading says the author declares that God in working miracles does nothing against nature. The reply marked 'quoth I' says God in working of miracles doth nothing against nature, but some special benefit above nature, and that God may do what he will, being almighty. That is a course of nature with miracles as a live exception, not a limited one-time exception. Certainty 0.7 because the text is a modernized CTMS e-text keyed to Yale volume 6, and the Yale printing was not compared, and because a named alternative keeps it off 1.0. Alternative BELOW_THRESHOLD if 'quoth I' is only a character and the chapter heading is the editor's (P42). Alternative 1 if pilgrimage miracles are read as the ordinary course.", alternatives: [{value: BELOW_THRESHOLD, note: "If the reply is a character's speech and the heading does not adopt it, B stays below the bar. The heading says the author declares the contrary.", cites: [{source: S5, locator: "the author declareth the contrary"}]}, {value: 1, note: "If the later chapters on pilgrimage miracles make intervention the ordinary course, B is 1. Chapter 8 still treats miracles as a special benefit above the course of nature.", cites: [{source: S5, locator: "special benefit above nature"}]}], rationale: "Mixed. Nature has a course, and God works miracles as a special benefit above that course. Not B 3: the exception is not stated as rare or past only. Not B 4: miracles are affirmed."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "The prayer names the pains of purgatory and of hell, and the joys of heaven, and then says he wants the longing for God even apart from those. That bears on a ledger. One unpublished document does not clear the bar.", note: "The ledger sentence is in the prayer. It was not scored."}
    D_authority: {value: UNKNOWN, how_known: "The prayer does not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "The prayer does not say whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 1 at 0.5 and B is 2 at 0.7. The true branch needs A at most 1 and B at least 3, both at 0.7. B is 2, so the test has no branch, and A is only at 0.5 (P4, P6).", note: "He would plot faded. The test has no branch for B 2. That was not decided."}
  statements:
    - text: "O Holy Trinity: the Father, the Son, and the Holy Ghost – three equal and coeternal Persons, and one Almighty God – have mercy on me"
      cites: [{source: S3, locator: "Holy Trinity"}]
      date: "1535-07"
      context: "The last prayer, as printed by the Center for Thomas More Studies from the Yale Complete Works. The heading says he made it after he was condemned and before he was put to death."
      axes: [A_locus]
      kind: "document in own hand"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "A modernized printing of the Yale text. The manuscript was not seen. Certainty on the scores stays 0.5."
    - text: "Give me Thy grace to long for Thine holy sacraments, and specially to rejoice in the presence of Thy very Blessed Body, sweet Savior Christ, in the Holy Sacrament of the Altar"
      cites: [{source: S3, locator: "Blessed Body"}]
      date: "1535-07"
      context: "The same prayer."
      axes: [A_locus]
      kind: "document in own hand"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Used with the Trinity sentence for the CHRIST code."
    - text: "God in working of miracles doth nothing against nature, but some special benefit above nature."
      cites: [{source: S5, locator: "Book I, chapter 8"}]
      date: "1529"
      context: "A Dialogue Concerning Heresies. The messenger has said God will never work against the course of nature. The reply is marked 'quoth I'. The chapter heading says the author declares the contrary."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-31
      note: "CTMS modernized e-text, page and line keyed to Yale Complete Works volume 6. The Yale printing was not compared. The 1529 first edition year is the usual dating; this e-text's title page is the 1530 overseeing."
  changes_over_life: []
  coder_notes: "Coder's call: B 2 at 0.7 from the Dialogue. The chapter heading attributes the reply to the author, so P42 does not leave it as a bare character speech. Utopia was still not scored. A stays 1 at 0.5. He would plot faded. mid_basin has no branch and was not decided."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in London.", certainty: 1.0, cites: [{source: S1, locator: "London"}, {source: S2, locator: "London"}], how_known: "Two sources. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated as a childhood confession."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1516-1534", certainty: 0.7, cites: [{source: S1, locator: "1516"}, {source: S1, locator: "1534"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 38, certainty: 1.0, cites: [{source: S1, locator: "1478"}, {source: S1, locator: "1516"}], how_known: "1516 minus 1478 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 1. B is unknown. No axis at 3 or 4."}
  lio_views_relative_to_major_work: {value: "after major work", certainty: 0.5, cites: [{source: S3, locator: "1535"}], how_known: "The prayer is 1535. The span used ends in 1534. No change of view is documented, so the prayer counts (P31), at the certainty already set."}
  worldview_during_major_work: {value: "The prayer is from the days after the span. No change of view is documented. B stays unknown.", certainty: 0.5, cites: [{source: S3, locator: "1535"}], how_known: "The prayer."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "Utopia is a dialogue and a fiction of a city. It is not a formal system.", certainty: 0.7, cites: [{source: S1, locator: "Utopia"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "Lincoln's Inn"}], how_known: "Lane B only."}
  circle_present: {value: "no", rationale: "The prayer does not identify God with the world.", certainty: 0.5, cites: [{source: S3, locator: "Almighty God"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. A prayer to God, with no scored account of nature, is not the mid-basin shape."
  notes: "The prayer is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "The last prayer asks to be a member of the Catholic Church. Britannica reports that he said he died in the faith of the Catholic Church."
    cites: [{source: S3, locator: "Catholic Church"}, {source: S1, locator: "Catholic Church"}]
  conformity_pressure:
    level: high
    evidence: "Britannica says he was imprisoned, tried, and beheaded after refusing the oath that repudiated papal supremacy."
    cites: [{source: S1, locator: "beheaded"}, {source: S2, locator: "Tower"}]
  practice_gap:
    gap: aligned
    evidence: "The prayer asks for the Sacrament and for membership in the Catholic Church. The refusal of the oath is the same confession, in Britannica's account."
    cites: [{source: S3, locator: "Holy Sacrament"}, {source: S1, locator: "papal supremacy"}]

institutions:
  - {value: "Lincoln's Inn", role: "utter barrister", years: "from 1501", kind: other, certainty: 0.7, cites: [{source: S1, locator: "Lincoln's Inn"}], how_known: "Britannica."}
collaborators:
  - {value: "Desiderius Erasmus", relation: correspondent, note: "stayed in More's London house; Utopia was written in the humanist circle", certainty: 0.7, cites: [{source: S1, locator: "Erasmus"}], how_known: "Britannica. Erasmus is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 399"}], how_known: "The study roster."}
  controversies:
    - {value: "The 1911 Britannica says it is admitted that he inflicted punishment for religious opinion, and that Erasmus said no man was put to death for those opinions while More was chancellor.", certainty: 0.5, cites: [{source: S2, locator: "punishment for religious opinion"}], how_known: "The 1911 article. Held at 0.5 because the charge is stated as admitted in part and disputed in part."}
  data_quality_flags:
    - "The death day is on Britannica scholars. The 1911 heading gives 1535."
    - "The last prayer was read in a modernized printing that cites the Yale Complete Works. The Yale pages were not compared."
    - "Utopia was not scored (P42). The Dialogue of Comfort was not scored."
  open_questions:
    - "A Yale-page check of Dialogue Book I chapter 8."
    - "Whether B 2 with A 1 should stay undecided under P4. That is Jason's."
    - "The Yale text of the prayer, compared with this printing."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Germain Marc'hadour"
    citation: "Marc'hadour, Germain. 'Thomas More.' Britannica Kids, Scholars. Born 7 February 1478, London. Died 6 July 1535, London. Utopia, 1516. Dialogue of Comfort, written in the Tower. Beheaded 1535. https://kids.britannica.com/scholars/article/Thomas-More/53689"
    url: "https://kids.britannica.com/scholars/article/Thomas-More/53689"
    accessed: 2026-12-26
    reliability_note: "The signed Britannica scholars article."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators, religion_conformity]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Mark Pattison"
    citation: "Pattison, Mark. 'More, Sir Thomas.' Encyclopaedia Britannica, 11th edition, 1911. Wikisource. Born 7 February 1478, Milk Street, London. Utopia printed 1516. Tower after the refusal of the oath. https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/More,_Sir_Thomas"
    url: "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/More,_Sir_Thomas"
    accessed: 2026-12-26
    reliability_note: "The 1911 Britannica, read on Wikisource."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, religion_conformity, review]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Thomas More"
    year: 1535
    citation: "More, Thomas. Last prayer, July 1535. Center for Thomas More Studies, from The Complete Works of St. Thomas More, vol. 13 (Yale, 1976). 'one Almighty God.' 'Blessed Body, sweet Savior Christ.' https://thomasmorestudies.org/wp-content/uploads/2020/08/TMs_Last_Prayer.pdf"
    url: "https://thomasmorestudies.org/wp-content/uploads/2020/08/TMs_Last_Prayer.pdf"
    accessed: 2026-12-26
    reliability_note: "A modernized printing that cites the Yale edition. The Yale pages were not compared. He did not publish the prayer."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity, timing]
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "Thomas More"
    year: 1529
    citation: "More, Thomas. A Dialogue Concerning Heresies. CTMS modernized e-text, Mary Gottschalk, 2015, keyed to The Complete Works of St. Thomas More, Yale University Press, volume 6. Book I, chapter 8: 'God in working of miracles doth nothing against nature, but some special benefit above nature.' https://thomasmorestudies.org/wp-content/uploads/2023/03/DialogueConcerningHeresies2015-etext.pdf"
    url: "https://thomasmorestudies.org/wp-content/uploads/2023/03/DialogueConcerningHeresies2015-etext.pdf"
    accessed: 2026-12-31
    reliability_note: "A modernized scholarly e-text keyed to the Yale edition. The Yale printing was not compared. Used for the miracle sentence and the chapter heading."
    source_quality: "scholarly edition or monograph"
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

# Thomas More

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Thomas More was born on 7 February 1478 in London and died there on 6 July 1535 [S1] [S2]. Utopia was published in 1516 [S1] [S2]. The last prayer addresses one Almighty God and Christ in the Sacrament [S3]. In the Dialogue Concerning Heresies the author says miracles are a special benefit above nature [S5]. CHRIST and A are scored at 0.5. B is 2 at 0.7. He would plot faded. The chart image was not redrawn.

## Life and work

London, Utopia, the chancellorship, and the Tower [S1] [S2].

## Contribution and impact

The span used is 1516 to 1534. The coarse band is early_modern.

## Childhood and education

St. Anthony's, Morton's household, Oxford, and Lincoln's Inn [S1] [S2].

## Adult working worldview

The prayer confesses the Trinity and Christ [S3]. The Dialogue says God works miracles as a special benefit above nature [S5]. B is 2 at 0.7. He would plot faded.

## Heritage (context only)

Born in London [S1] [S2].

## Timing

He was 38 in 1516 [S1].

## Lane B notes (labeled belief model)

Utopia is a dialogue [S1]. No circle was scored. Belief, not a finding.

## Open questions

A Yale-page check of the Dialogue sentence. The mid_basin branch for A 1 and B 2 is Jason's.

## Research log

- 2026-12-31: Read the CTMS e-text of A Dialogue Concerning Heresies, Book I chapter 8. B moves to 2 at 0.7. He would plot faded. The chart image was not redrawn.
- 2026-12-26: Read Britannica scholars, the 1911 Britannica, and the last prayer. Utopia was not scored. CHRIST and A are 0.5. B stays unknown. The chart image was not redrawn.
