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
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created. Life posts from his Edge.org member page. God and natural order from his Edge essay 'Why There Almost Certainly Is No God' (25 October 2006). Birth year not on the pages read. primary_system ATHE at 0.7. A 4 at 0.7. B 3 at 0.7 (alt 4). D 4 at 0.7 (alt 3). E 4 at 0.7. C BELOW_THRESHOLD. mid_basin false. Would plot, dark and hollow. Draft, not reviewed."}

identity:
  id: dawkins-richard
  display_name: "Richard Dawkins"
  roster:
    canonical_name: "Richard Dawkins"
    rank: 377
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: evolutionary-biology
    field_bucket: "biology / life science"
  full_name: {value: "Richard Dawkins", certainty: 0.7, cites: [{source: S1, locator: "byline"}], how_known: "The Edge essay byline and the member page."}
  native_name: {value: UNKNOWN, how_known: "The pages read give the English name only."}
  aliases: []

basics:
  birth:
    date: {value: UNKNOWN, how_known: "The Edge member page and the 2006 essay do not give a birth year. Not guessed."}
    place: {value: UNKNOWN, how_known: "Not stated on the pages read."}
  death:
    date: {value: UNKNOWN, how_known: "The Edge page describes him as emeritus professor and lists a 2021 book. It does not say he has died."}
    place: {value: UNKNOWN, how_known: "Not stated."}
  first_lasting_contribution_year: {value: UNKNOWN, how_known: "The Edge page names The Selfish Gene as the book of the gene-centered view and does not date the first edition. It dates River Out of Eden 1996 and The God Delusion 2006. The gene book is the lasting item and is undated here (P12)."}
  era_bucket: {value: UNKNOWN, how_known: "No birth year and no dated start of the lasting gene book. The fine bucket is not guessed (P39)."}
  region_of_birth: {value: UNKNOWN, how_known: "Birth place not stated."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Oxford"}], how_known: "Edge: Charles Simonyi Professor at Oxford and Fellow of New College. The United Kingdom is Northern Europe in regions.csv."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "member page"}], how_known: "The page's grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "the essay"}], how_known: "The essay and the book list are English."}
  occupations: {value: ["evolutionary biologist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "member page"}], how_known: "Edge."}

contribution:
  primary_domain: biology
  era_bucket: living_or_recent
  fields: {value: ["evolutionary biology", "gene-centered selection"], certainty: 0.7, cites: [{source: S1, locator: "The Selfish Gene"}], how_known: "Edge: genes are the fundamental units of natural selection. The coarse band is living_or_recent because the dated books on that page run from River Out of Eden 1996 through Books Do Furnish a Life 2021, and most of those years are 2000 or later. The undated Selfish Gene may sit earlier. Noted in coder_notes."}
  lasting_original_contributions:
    - {value: "The gene as the unit of natural selection, organisms as vehicles", kind: theory, lasting: "Edge: The Selfish Gene argues that genes are the replicators and organisms the vehicles. The extended phenotype and the meme are further moves he is credited with there.", certainty: 0.7, cites: [{source: S1, locator: "The Selfish Gene; meme"}], how_known: "The member page. No first-edition year, so this item does not set the first-lasting year."}
  evidence_of_impact:
    - {value: "Elected a Fellow of the Royal Society in May 2001", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Royal Society"}], how_known: "Edge."}
  major_works:
    - {value: "The Selfish Gene", kind: book, certainty: 0.7, cites: [{source: S1, locator: "book list"}], how_known: "Named. Undated on the page."}
    - {value: "The God Delusion", year: 2006, kind: book, certainty: 0.7, cites: [{source: S1, locator: "2006"}], how_known: "Edge dates the hardcover 2006. Not read. The essay used here is the 25 October 2006 Edge text."}
  honours:
    - {value: "Fellow of the Royal Society", year: 2001, certainty: 0.7, cites: [{source: S1, locator: "May 2001"}], how_known: "Edge."}
  definition_fit: {value: "clearly meets", rationale: "The gene-centered account is a lasting original move in evolutionary biology, as the Edge page presents it.", certainty: 0.7, cites: [{source: S1, locator: "The Selfish Gene"}], how_known: "Edge."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not on the pages read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Not stated."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: UNKNOWN, how_known: "The first-lasting year is unknown, so the span is unknown (P39). The 2006 essay is inside his working life as the Edge page describes it, and no change of view is documented."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "A creative deity would be a scientific hypothesis. A miracle is a scientific question. He places himself with rationality against supernaturalism.", certainty: 0.7, cites: [{source: S2, locator: "scientific hypothesis; Churchill school"}], how_known: "The essay."}
  primary_system: {value: ATHE, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "So am I"}], how_known: "Published essay: religious physicists in the Einstein sense 'are atheists of a poetic disposition. So am I.' He also says God is very improbable and not needed to explain the universe and life. Not a suspension. Not PANT: if God means nature or the laws of physics, 'none of the above applies,' and he refuses that as the God under discussion."}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the essay."}
  candidate_codes_considered:
    - {code: ATHE, reason: "For: 'So am I' an atheist of poetic disposition. Positive naturalism. God is not needed and is very improbable."}
    - {code: AGNOS, reason: "Against: he says we cannot disprove God, as we cannot disprove fairies, and then calls God very improbable. That is not a suspension. He names himself an atheist."}
    - {code: PANT, reason: "Against: God-as-nature or God-as-the-laws is a meaning he sets aside. He does not identify a divine reality with nature."}
    - {code: DEISM, reason: "Against: he is arguing against a designer, not for a creator known by reason."}
  lio_axes:
    A_locus: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "So am I; no God to explain"}], how_known: "Published essay on Edge.org. Alternative below the bar if 'very improbable' is read as short of a locus claim. He also says 'So am I' an atheist.", alternatives: [{value: BELOW_THRESHOLD, note: "He says we cannot disprove God and that the probability is very low. If that is not a claim that there is no God in or out of the world, A is not 4.", cites: [{source: S2, locator: "cannot disprove"}]}], rationale: "LIO pole: no supernatural intelligence behind the universe. 'Not only do we need no God to explain the universe and life.' A personal designer who works miracles is the God he is rejecting. Nothing transcendent is left in the account he accepts."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "same rules; miracle"}], how_known: "Scored on his account of nature (P6). He is a scientist: the gene-centered account is a theory about organisms (P30, P35). This sentence is his own, not only the inference. Alternative 4: he does not assert a miracle, and the same rules are followed, which could be read as no exception at all.", alternatives: [{value: 4, note: "He does not say a miracle happens. 'The same rules' across species and after extinctions can be read as exceptionless. He does not say 'no exceptions' in so many words, so the value is 3, not 4.", cites: [{source: S2, locator: "same rules"}]}], rationale: "Leans LIO: evolution and the replacement of faunas follow the same rules, and a miracle, including creation, is a scientific question that either happened or not, not the ordinary course. He does not state that there are no exceptions. Not B 4. Not B 2: miracles are not a live recurring part of how events go in the essay."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He says a God who forgives sins and raises the dead is the God he is not discussing as his own. He does not state his own account of reward or of impersonal consequence."}
    D_authority: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "scientific question"}], how_known: "Published essay. Alternative 3 if morals are a domain he leaves outside science.", alternatives: [{value: 3, note: "The essay is about explanation of the universe and life. If ethics is a separate domain, D is 3.", cites: [{source: S2, locator: "the essay"}]}], rationale: "D 4: whether Jesus had a father, and whether any miracle occurred, are scientific questions. A creative deity is a scientific hypothesis. Revelation is not given a domain that outranks that evidence. He does not grant religion a final say."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "same rules"}], how_known: "Scored on the world's order (P7). Salvation and damnation are not in his own account and are not scored here.", rationale: "The same rules are predictably followed in millions of species, and would be followed by a new fauna after a comet strike. No hidden exception for an in-group."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S2, locator: "So am I"}], how_known: "A is 4 at 0.7. The false branch uses A only (P10).", rationale: "Not a mid-basin theist."}
  statements:
    - text: "Religious physicists usually turn out to be so only in the Einsteinian sense: they are atheists of a poetic disposition. So am I."
      cites: [{source: S2, locator: "Einstein"}]
      date: "2006-10-25"
      context: "Edge.org essay, 25 October 2006, after distinguishing Einstein's poetic God from a personal God."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
      note: "Edge.org's own page of the essay."
    - text: "Not only do we need no God to explain the universe and life. God stands out in the universe as the most glaring of all superfluous sore thumbs."
      cites: [{source: S2, locator: "closing"}]
      date: "2006-10-25"
      context: "Same essay, after natural selection and the anthropic principle."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
    - text: "The same is true of any miracle — and the deliberate and intentional creation of the universe would have to have been the mother and father of all miracles."
      cites: [{source: S2, locator: "Jesus had a father"}]
      date: "2006-10-25"
      context: "Same essay. The previous sentence says whether Jesus had a father is a scientific question."
      axes: [B_cause, D_authority]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
    - text: "The same rules are predictably being followed, in millions of species all over the globe, and for hundreds of millions of years."
      cites: [{source: S2, locator: "evolution is a predictive science"}]
      date: "2006-10-25"
      context: "Same essay, after the comet-strike prediction and before natural selection as the principle."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
  changes_over_life: []
  coder_notes: "Coder's call: living_or_recent is the coarse band of the dated books on the Edge page, 1996 through 2021. The Selfish Gene is undated there and may be earlier. Birth year was not on the pages read. The 'same rules' sentence is his wording."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: UNKNOWN, how_known: "The Selfish Gene is undated on the page read. The span is not guessed (P39)."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "Birth year and first-lasting year are both unknown."}
  first_evidence_of_lio_type_views: {value: "2006: the Edge essay (age unknown)", certainty: 0.5, cites: [{source: S2, locator: "25 October 2006"}], how_known: "The essay is scored at 3 or 4 on B, D, and E. Earlier books were not read. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "unclear", rationale: "The span is unknown, so 2006 cannot be placed against it.", certainty: 0.5, cites: [{source: S2, locator: "2006"}], how_known: "Earlier works not read."}
  worldview_during_major_work: {value: "In the 2006 essay he calls himself an atheist, treats miracles as scientific questions, and says the same evolutionary rules hold across species.", certainty: 0.7, cites: [{source: S2, locator: "the essay"}], how_known: "The essay. Whether it falls inside a span that starts with The Selfish Gene was not dated."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The essay is an argument, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S2, locator: "the essay"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "He sets aside God-as-nature and God-as-the-laws. He does not identify a divine reality with the world.", certainty: 0.7, cites: [{source: S2, locator: "laws of physics"}], how_known: "His distinction."}
  reading: "Lane B, as belief, not a finding. An atheist account of impersonal rules cuts against the circle. The fear hypothesis is not applied."
  notes: "The scored E sentence is his: the same rules, in millions of species, for hundreds of millions of years."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "2006 essay: religious physicists in Einstein's sense are atheists of a poetic disposition, and so is he."
    cites: [{source: S2, locator: "So am I"}]
  conformity_pressure:
    level: unknown
    evidence: "The essay and the Edge page do not document a sanction for religious dissent in his Oxford years."
  practice_gap:
    gap: aligned
    evidence: "The essay is the atheism it states. No contrary confession is in the pages read."
    cites: [{source: S2, locator: "the essay"}]

institutions:
  - {value: "University of Oxford", role: "Charles Simonyi Professor for the Public Understanding of Science, former; Fellow of New College", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Oxford"}], how_known: "Edge. Years not stated."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 377"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Birth year and the first edition of The Selfish Gene were not on the pages read."
    - "The Selfish Gene is undated on the Edge page, so the coarse band uses the dated books 1996 through 2021."
  open_questions:
    - "Date The Selfish Gene from a title page. That sets the span and the age."
    - "A birth record."

sources:
  - id: S1
    type: secondary
    kind: "institutional page"
    author: "Edge.org"
    citation: "Edge.org. 'Richard Dawkins,' member page. https://www.edge.org/memberbio/richard_dawkins"
    url: "https://www.edge.org/memberbio/richard_dawkins"
    accessed: 2026-12-07
    reliability_note: "The site's own page on a contributing author. Used for posts, the Royal Society year, and book years it prints."
    source_quality: other
    used_for: [identity, basics, contribution, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Richard Dawkins"
    citation: "Dawkins, Richard. 'Why There Almost Certainly Is No God.' Edge.org, 25 October 2006. https://www.edge.org/conversation/richard_dawkins-why-there-almost-certainly-is-no-god"
    url: "https://www.edge.org/conversation/richard_dawkins-why-there-almost-certainly-is-no-god"
    accessed: 2026-12-07
    reliability_note: "Edge.org's page of the essay, bylined to him and dated."
    source_quality: "primary / own words"
    used_for: [worldview, lane_b, religion_conformity]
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

# Richard Dawkins

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Richard Dawkins is the evolutionary biologist whose Edge page credits The Selfish Gene with the view that genes are the units of selection [S1]. In a 2006 essay he calls himself an atheist and says a miracle, including creation, is a scientific question [S2]. primary_system ATHE at 0.7. A 4 at 0.7. B 3 at 0.7 (alternative 4). He would plot, dark and hollow. Birth year was not on the pages read. The chart image was not redrawn.

## Life and work

The Edge page lists him as emeritus professor at Oxford and a Fellow of the Royal Society from May 2001 [S1]. It does not give a birth year. It dates some later books, including The God Delusion in 2006, and does not date the first edition of The Selfish Gene [S1].

## Contribution and impact

The lasting move, as that page states it, is the gene as replicator and the organism as vehicle [S1]. The first year is unknown because that book is undated there. The coarse band used for the dated books on the page, 1996 through 2021, is living_or_recent.

## Childhood and education

Not in the pages read.

## Adult working worldview

He writes that Einsteinian religious physicists are atheists of a poetic disposition, and so is he [S2]. We need no God to explain the universe and life [S2]. Whether Jesus had a father, and whether a miracle occurred, are scientific questions [S2]. The same evolutionary rules hold across millions of species [S2]. God-as-nature and God-as-the-laws are meanings he sets aside [S2].

## Heritage (context only)

Not stated.

## Timing

The span and the age stay unknown [S1]. The scored sentences are from 25 October 2006 [S2]. Earlier books were not read.

## Lane B notes (labeled belief model)

No God behind the world, and rules that are not a divine identity. Not the circle. Belief, not a finding.

## Open questions

A title page for The Selfish Gene. A birth record.

## Research log

- 2026-12-07: Read the Edge member page and the Edge text of "Why There Almost Certainly Is No God" (25 October 2006). Did not open The Selfish Gene or The God Delusion.
---
