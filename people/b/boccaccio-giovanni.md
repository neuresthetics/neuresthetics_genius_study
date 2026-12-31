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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read book 1 of the Genealogy in a web text. The sentence that all things live and perish by fixed laws is inside a quotation from Claudian. His own line remains that the Fates were created with the nature of things. B stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from Bosco's Britannica article body. A 0 at 0.7 from the Genealogy proem: one God, never seen, creator of things visible and not, believed since boyhood. B below the bar: the order-of-causes sentences are marked as Cicero's and Boethius's. Would not plot. Draft, not reviewed."}

identity:
  id: boccaccio-giovanni
  display_name: "Giovanni Boccaccio"
  roster:
    canonical_name: "Giovanni Boccaccio"
    rank: 307
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: literature
    field_bucket: literature
  full_name: {value: "Giovanni Boccaccio", certainty: 0.7, cites: [{source: S1, locator: "Giovanni Boccaccio"}], how_known: "Bosco's article body. One source."}
  native_name: {value: UNKNOWN, how_known: "The article and the Latin book use Giovanni Boccaccio. A different vernacular spelling was not read."}
  aliases: []

basics:
  birth:
    date: {value: "1313", certainty: 0.7, cites: [{source: S1, locator: "born 1313"}], how_known: "The article body gives the year and not the day. One source."}
    place: {value: "Tuscany", modern_name: "Tuscany, Italy", polity_then: "Tuscany", certainty: 0.7, cites: [{source: S1, locator: "Tuscany"}], how_known: "The article says Tuscany and does not name a town or a constitutional title."}
  death:
    date: {value: "1375-12-21", certainty: 0.7, cites: [{source: S1, locator: "December 21, 1375"}], how_known: "The article body. One source. It also says he died aged 62."}
    place: {value: "Certaldo, Tuscany", modern_name: "Certaldo, Tuscany, Italy", polity_then: "Tuscany", certainty: 0.7, cites: [{source: S1, locator: "Certaldo"}], how_known: "The article."}
  first_lasting_contribution_year: {value: 1336, certainty: 0.7, cites: [{source: S1, locator: "c. 1336"}], how_known: "Il filocolo, which the article dates circa 1336 and calls much more important than the earliest poem. The circa is why a neighboring year is possible. The bucket does not change."}
  era_bucket: {value: "500 to 1399", certainty: 0.7, cites: [{source: S1, locator: "c. 1336"}], how_known: "1336 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Tuscany"}], how_known: "Italy is Southern Europe in regions.csv."}
  region_of_work: {value: "Southern Europe", certainty: 0.7, cites: [{source: S1, locator: "Naples"}, {source: S1, locator: "Florence"}], how_known: "Naples and Florence."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "he"}, {source: S2, locator: "crederem"}], how_known: "The article uses he. The Latin proem is first person. Two sources."}
  languages_of_work: {value: [Italian, Latin], certainty: 0.7, cites: [{source: S1, locator: "Il filocolo"}, {source: S2, locator: "De genealogiis"}], how_known: "The article's early works are Italian. The Genealogy read here is Latin."}
  occupations: {value: ["poet", "scholar"], certainty: 0.7, cites: [{source: S1, locator: "poet and scholar"}], how_known: "The article."}

contribution:
  primary_domain: literature
  era_bucket: medieval
  fields: {value: ["poetry", "prose fiction", "mythography"], certainty: 0.7, cites: [{source: S1, locator: "c. 1336"}, {source: S1, locator: "Decameron"}], how_known: "From Il filocolo, circa 1336, through the works the article dates to 1344-45, and the Decameron, which the article names without a year in the sentences used. The coarse band is medieval. He is not a scientist under P30."}
  lasting_original_contributions:
    - {value: "Il filocolo", year: 1336, kind: work, lasting: "The article calls it a prose work in five books, circa 1336, much more important than his earliest poem. The Decameron is the work the article says he is remembered for. Its year is not in the article body that was used, so it is not given a year here.", certainty: 0.7, cites: [{source: S1, locator: "c. 1336"}], how_known: "The article. Il filocolo was not opened."}
  evidence_of_impact:
    - {value: "The article says that with Petrarch he laid the foundations for the humanism of the Renaissance, and that Chaucer drew on Il filostrato and the Teseida", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "Petrarch"}], how_known: "Bosco's article."}
  major_works:
    - {value: "Il filocolo", year: 1336, kind: book, certainty: 0.7, cites: [{source: S1, locator: "c. 1336"}], how_known: "The article. Not opened. The Genealogy was read for the creed and is not dated on the pages used, so it is not given a year here."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Decameron is the work the article says he is remembered for, and Il filocolo is a dated original prose work.", certainty: 0.7, cites: [{source: S1, locator: "Decameron"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not stated."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Son of a Tuscan merchant, Boccaccio di Chellino, called Boccaccino. The mother was probably French.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "Boccaccino"}], how_known: "The article. The mother's origin is the article's 'probably'."}
  household_circumstances: {value: "Early childhood in Florence, which the article calls rather unhappy. The father had no sympathy for his literary inclinations.", certainty: 0.7, cites: [{source: S1, locator: "Florence"}], how_known: "The article."}
  schooling:
    - {value: "Sent to Naples, not later than 1328, to learn business, probably in an office of the Bardi. He also studied canon law.", stage: apprenticeship, certainty: 0.7, cites: [{source: S1, locator: "1328"}], how_known: "The article. He was about 15 in 1328."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [Italian], certainty: 0.5, cites: [{source: S1, locator: "Florence"}], how_known: "Inferred from a Florentine childhood. Not named. The mother was probably French, which is not a stated home language."}
  notable_events:
    - {value: "Not later than 1328 he was sent to Naples to learn business.", certainty: 0.7, cites: [{source: S1, locator: "1328"}], how_known: "The article."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1336-1345", certainty: 0.7, cites: [{source: S1, locator: "c. 1336"}, {source: S1, locator: "1344–45"}], how_known: "From Il filocolo to Il ninfale fiesolano, the last year the article body dates. The Decameron is the culmination and is not dated in that body. The Genealogy creed says he has believed since boyhood, so it is counted for the span (P20). No change of view was read."}
  nominal_affiliations:
    - {value: "In the Genealogy he says he believes, and has believed since boyhood, that there is one true God, never seen, without beginning or end, creator of things visible and not.", certainty: 0.7, cites: [{source: S2, locator: "deum unicum"}], how_known: "The proem. No church office is named in the article body that was used."}
  self_described_science_religion_relation: {value: "He states the one creator. The sentences on fate as an order of causes are quotations he marks as Cicero's and Boethius's.", certainty: 0.7, cites: [{source: S2, locator: "Hec Cicero"}], how_known: "The Genealogy, book 1."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "deum unicum"}], how_known: "One true God, never seen, without beginning or end, creator of the visible and the not visible, believed since boyhood, in a book whose subject is the fictions of the pagan gods. Not DEISM: he does not reject revelation (P27). Certainty 0.7 because CLASS_THEISM is the live alternative.", alternatives: [{value: CLASS_THEISM, note: "The proem also reports witnesses and then says he believes them. If that is an argument to a creator and not the Christian confession, the code is CLASS_THEISM.", cites: [{source: S2, locator: "ab ipsis puerilibus annis"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "The pagan gods are the subject of the book, which he treats as fictions. They are not a second system he holds."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "One true God, never seen, creator, believed since boyhood, in a book of pagan fictions."}
    - {code: CLASS_THEISM, reason: "The alternative. The proem is also an argument to one creator."}
    - {code: DEISM, reason: "Against: he quotes the Gospel sentence and does not reject revelation."}
    - {code: PANT, reason: "Against: the God has no beginning or end, no one has seen him, and he creates what is visible and what is not. He is not the world."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "deum unicum"}], how_known: "One Latin text, so not 1.0. He says no one has ever seen this God, and that he is the creator of things that appear and things that do not.", rationale: "At the interventionist pole: one God, never seen, without beginning or end, father and creator of the visible and the not visible. Not the world."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The order of causes, providence, and fate are introduced as Cicero's words and Boethius's words, and he marks them 'Hec Cicero' and 'Hec ille'. His own 'conforme' line is that the Fates were created with the nature of things, which is their origin, not a law of events.", note: "Quoted authorities, not his sentence on how events run."}
    C_ledger: {value: UNKNOWN, how_known: "Not stated as his own ledger in the proem that was scored."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "deum unicum"}, {source: S2, locator: "fabularum tegmine"}], how_known: "The creed is what he has believed since boyhood. The book is a study of what distinguished men once meant under the cover of fables.", alternatives: [{value: 1, note: "If the boyhood creed outranks the study of the fables on every question, D is 1. He keeps both.", cites: [{source: S2, locator: "puerilibus annis"}]}], rationale: "D 2: the one God is the belief, and the recovery of what the ancients meant under the fables is the other work. Neither is said to cancel the other."}
    E_scope: {value: UNKNOWN, how_known: "Nothing of his own was read on whether the same rules cover every kind of being (P7). The fate sentences are the quotations."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "B is below the bar. The true branch is not available (P4).", note: "A is 0 at 0.7. B is the axis under the bar."}
  statements:
    - text: "deum unicum esse quem nemo vidit unquam et hunc verum esse principio fineque carentem, potentem omnia, rerum patrem atque creatorem tam patentium quam non patentium nobis. Quod cum optime crederem et ab ipsis puerilibus annis crediderim"
      cites: [{source: S2, locator: "deum unicum"}]
      date: "1375"
      context: "Genealogy of the pagan gods, the opening search for the first god the ancients invented. He reports what witnesses assert, then says he believed it, and has believed it since boyhood."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-12
      note: "Latin, normalized only by joining the line. The book year was not read. 1375 is the death year and may be late. He says the belief goes back to boyhood."
  changes_over_life: []
  coder_notes: "Coder's call: A is 0. B stays below the bar because the law-of-causes sentences are tagged as Cicero and Boethius. He would not plot. The Decameron year in the Top Questions box was not used. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "A Tuscan father and a mother the article calls probably French. No further label was read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "He says the belief goes back to boyhood. A baptism is not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1336-1345", certainty: 0.7, cites: [{source: S1, locator: "c. 1336"}, {source: S1, locator: "1344–45"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 23, certainty: 0.7, cites: [{source: S1, locator: "1313"}, {source: S1, locator: "c. 1336"}], how_known: "1336 minus 1313. The birth day is not in the article. The filocolo year is circa."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 0, not 3 or 4. No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The creed is A 0. No axis is at 3 or 4.", certainty: 0.7, cites: [{source: S2, locator: "deum unicum"}], how_known: "The proem."}
  worldview_during_major_work: {value: "He says the belief in one unseen creator goes back to boyhood, so it is inside the span. No reversal was read.", certainty: 0.7, cites: [{source: S2, locator: "puerilibus annis"}], how_known: "The proem."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is prose and verse, not a formal system.", certainty: 0.7, cites: [{source: S1, locator: "Il filocolo"}], how_known: "The article. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "No childhood formal system is dated."}
  circle_present: {value: "no", rationale: "The God no one has seen is the creator of the visible and the not visible, not the world.", certainty: 0.7, cites: [{source: S2, locator: "nemo vidit"}], how_known: "The proem. Lane B only."}
  reading: "Lane B, as belief, not a finding. An unseen creator, without his own sentence on the law of events, is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Decameron tales were not scored. They are stories."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_other
    detail: "The Genealogy says he believes in one true God, never seen, creator of things visible and not. The pages read do not use the word Catholic of himself."
    cites: [{source: S2, locator: "deum unicum"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in Florence or Naples in his years."
  practice_gap:
    gap: aligned
    evidence: "The proem is his own statement of the belief, held since boyhood. No text in the pages read rejects it."
    cites: [{source: S2, locator: "crederem"}]

institutions: []
collaborators:
  - {value: "The learned men of the Naples court, through whom he came to know the work of Petrarch", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Petrarch"}], how_known: "The article. Petrarch is not entered as a collaborator. The contact is the article's account of that court."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 307"}], how_known: "The study roster."}
  controversies:
    - {value: "The article says attempts to identify Fiammetta with a daughter of King Robert are untrustworthy, and that there is no documentary proof that this Maria existed.", certainty: 0.7, cites: [{source: S1, locator: "Fiammetta"}], how_known: "The article. Not a worldview score."}
  data_quality_flags:
    - "The Decameron year in the Top Questions box was not used."
    - "The Genealogy's printing year was not read. The creed says the belief is from boyhood."
    - "Cicero and Boethius on fate are quotations. They were not scored as his account of events."
  open_questions:
    - "A sentence of his own, not a quotation, that says whether events run by an order that never breaks."
    - "The year of the Genealogy."
    - "The Decameron year, from the article body rather than the Top Questions box."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Umberto Bosco"
    citation: "Bosco, Umberto. 'Giovanni Boccaccio.' Encyclopaedia Britannica. https://www.britannica.com/biography/Giovanni-Boccaccio"
    url: "https://www.britannica.com/biography/Giovanni-Boccaccio"
    accessed: 2026-12-12
    reliability_note: "A signed article. The body was used. The Top Questions box was not used."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Giovanni Boccaccio"
    citation: "Boccaccio, Giovanni. De genealogiis deorum gentilium, book 1. Latin text, Wikisource. https://la.wikisource.org/wiki/De_genealogiis_deorum_gentilium/Liber_primus"
    url: "https://la.wikisource.org/wiki/De_genealogiis_deorum_gentilium/Liber_primus"
    accessed: 2026-12-12
    reliability_note: "His Latin. The Wikisource text was read. A print's page images were not viewed, so no certainty is 1.0 from this book."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview, religion_conformity]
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
---

# Giovanni Boccaccio

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Giovanni Boccaccio was born in Tuscany in 1313 and died at Certaldo on 21 December 1375 [S1]. Il filocolo is circa 1336 [S1]. In the Genealogy he says he believes, and has believed since boyhood, in one God whom no one has ever seen, creator of things visible and not [S2]. primary_system is CHRIST. A is 0 at 0.7. B is below the bar. He would not plot. The chart image was not redrawn.

## Life and work

He was the son of a Tuscan merchant, spent his early years in Florence, and was sent to Naples to learn business [S1]. The article says that with Petrarch he laid foundations for Renaissance humanism [S1].

## Contribution and impact

The dated works in the article body run from about 1336 to 1344-45. The Decameron is named and not dated in that body. The coarse band is medieval.

## Childhood and education

The unhappy Florentine childhood and the Naples apprenticeship are the article's account [S1]. They do not set the code.

## Adult working worldview

He reports witnesses who assert one God, never seen, without beginning or end, father and creator of things that appear and things that do not, and he says he believed this, from boyhood [S2]. That is A 0. The sentences on fate as an order of causes are marked as Cicero's and as Boethius's [S2]. They are not scored as his account of events. B stays below the bar.

## Heritage (context only)

The Tuscan father is the article's account [S1]. It does not set the code.

## Timing

The span used is 1336 to 1345. He was 23 in 1336 if that year holds [S1]. The creed is said to go back to boyhood. No axis is at 3 or 4.

## Lane B notes (labeled belief model)

The prose and verse are not a formal system [S1]. The unseen creator is not the world [S2]. Not a completed mid-basin case. Belief, not a finding.

## Open questions

A sentence of his own on whether events never break an order. The year of the Genealogy. The Decameron year from the article body.

## Research log

- 2026-12-31: Re-read book 1 in a web text. The fixed-laws sentence is Claudian's. B stays below the bar.
- 2026-12-12: Read Bosco's Britannica article body, skipping the Top Questions, and book 1 of the Genealogy on Wikisource. Did not score the Cicero and Boethius quotations as his.
