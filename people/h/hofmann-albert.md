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
    - {date: 2026-12-31, by: "Grok Bot", summary: "The essay Natural Science and the Mystical World View was read in the MAPS English. He says natural science inquires into the laws that govern the material universe, and that this picture is only the material half of reality. He does not say events have no exceptions. B stays 3 at 0.5. A stays 2 at 0.7. He would plot faded."}
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from Pallardy's Britannica article body. A 2 at 0.7 from the 1980 English of LSD: My Problem Child: one with God as the comprehensive reality, and the Gospel promise he adopts still names a Father. B 3 at 0.5 from the chemistry (P35), not from that paragraph. Would plot faded. Draft, not reviewed."}

identity:
  id: hofmann-albert
  display_name: "Albert Hofmann"
  roster:
    canonical_name: "Albert Hofmann"
    rank: 437
    F: 1
    models: [Grok]
    band: "single-source (1)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Albert Hofmann", certainty: 0.7, cites: [{source: S1, locator: "Albert Hofmann"}], how_known: "Pallardy's article body. One source for the name line."}
  native_name: {value: UNKNOWN, how_known: "The German book title is LSD, mein Sorgenkind. A different given-name spelling was not read."}
  aliases: []

basics:
  birth:
    date: {value: "1906-01-11", certainty: 0.7, cites: [{source: S1, locator: "January 11, 1906"}], how_known: "The article lead. One source. The Quick Facts box was not used."}
    place: {value: "Baden, Switzerland", modern_name: "Baden, Switzerland", polity_then: "Switzerland", certainty: 0.7, cites: [{source: S1, locator: "Baden, Switzerland"}], how_known: "The article lead."}
  death:
    date: {value: "2008-04-29", certainty: 0.7, cites: [{source: S1, locator: "April 29, 2008"}], how_known: "The article lead. One source."}
    place: {value: "Burg, Switzerland", modern_name: "Burg, Switzerland", polity_then: "Switzerland", certainty: 0.7, cites: [{source: S1, locator: "Burg, Switzerland"}], how_known: "The article lead."}
  first_lasting_contribution_year: {value: 1938, certainty: 0.7, cites: [{source: S1, locator: "1938"}], how_known: "He first synthesized LSD in 1938. The deliberate self-experiment is 19 April 1943."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1938"}], how_known: "1938 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Switzerland"}], how_known: "Switzerland is Western Europe in regions.csv."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Basel"}], how_known: "Sandoz in Basel, and the doctorate at Zürich."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "he"}, {source: S2, locator: "my Christian beliefs"}], how_known: "The article uses he. The book is first person. Two sources."}
  languages_of_work: {value: [German], certainty: 0.7, cites: [{source: S1, locator: "mein Sorgenkind"}, {source: S2, locator: "Translation of LSD, mein Sorgenkind"}], how_known: "The article gives the 1979 German title. The English book says it is a translation of that. The German printing was not opened."}
  occupations: {value: ["chemist"], certainty: 0.7, cites: [{source: S1, locator: "Swiss chemist"}], how_known: "The article."}

contribution:
  primary_domain: chemistry
  era_bucket: 20c_late
  fields: {value: ["medicinal chemistry", "ergot alkaloids"], certainty: 0.7, cites: [{source: S1, locator: "1938"}, {source: S1, locator: "1979"}], how_known: "From the 1938 synthesis to the 1979 book. More of that span falls after 1950, so the coarse band is 20c_late. The listed results are the compounds."}
  lasting_original_contributions:
    - {value: "Lysergic acid diethylamide (LSD)", year: 1938, kind: discovery, lasting: "The article says he first synthesized it in 1938 from ergot, set it aside, and in April 1943 found its hallucinogenic effect, first by accident and then by a deliberate dose on 19 April.", certainty: 0.7, cites: [{source: S1, locator: "1938"}], how_known: "The article body. A result about a natural product and its action, so it counts as science for B (P30). It is not a device."}
    - {value: "Psilocybin and psilocin", year: 1958, kind: discovery, lasting: "The article says he synthesized the hallucinogenic compounds of Psilocybe mexicana in 1958.", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "The article."}
    - {value: "LSD, mein Sorgenkind", year: 1979, kind: work, lasting: "The article names the 1979 book as the place he argued for controlled psychiatric and spiritual use and against casual recreational use. The English is LSD: My Problem Child (1980).", certainty: 0.7, cites: [{source: S1, locator: "1979"}], how_known: "The article names the book. The English text was read. The German was not opened."}
  evidence_of_impact:
    - {value: "The article treats the 1938 synthesis and the 1943 self-experiment as the discovery of LSD.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "discovered"}], how_known: "The article lead."}
  major_works:
    - {value: "LSD: My Problem Child", year: 1980, kind: book, certainty: 0.7, cites: [{source: S2, locator: "title page"}], how_known: "The English edition read. It says it translates LSD, mein Sorgenkind (1979)."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The synthesis of LSD and the later isolation of psilocybin are lasting original results in chemistry, and the article marks both.", certainty: 0.7, cites: [{source: S1, locator: "1938"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The 1979 book states adult Christian beliefs. A childhood church is not named."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "The article says the family lacked means, and that as a teenager he had to seek work when his father became ill.", certainty: 0.7, cites: [{source: S1, locator: "lack of means"}], how_known: "The article. No church is named."}
  schooling:
    - {value: "Doctorate in medicinal chemistry, University of Zürich, 1929.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "1929"}], how_known: "The article. The thesis was on chitin. That sentence is in the article body."}
  early_mathematics: {value: UNKNOWN, how_known: "Nothing before 18 is dated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "Baden"}], how_known: "Inferred from Baden and the German book. Not named as a childhood language."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1938-1979", certainty: 0.7, cites: [{source: S1, locator: "1938"}, {source: S1, locator: "1979"}], how_known: "From the synthesis to the German book. The English wording read is 1980. He died in 2008."}
  nominal_affiliations:
    - {value: "He calls the Gospel promise the heart of his Christian beliefs, and he says ecclesiastical Christianity's split between creator and creation has largely wiped out an older sense of a single reality.", certainty: 0.7, cites: [{source: S2, locator: "my Christian beliefs"}], how_known: "The English book. A church membership is not named."}
  self_described_science_religion_relation: {value: "He says that same promise is his call to natural-scientific research: knowledge of the universe through the spirit of truth, and so an understanding of being one with God.", certainty: 0.7, cites: [{source: S2, locator: "natural-scientific research"}], how_known: "The English book. The paragraph does not say whether physical events have exceptions."}
  primary_system: {value: PANENT, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "one with"}], how_known: "He says the heart of the belief is being one with the deepest, most comprehensive reality, God, and he sets aside a creator standing over a separate creation. That is a divine reality one is in, not only the world and not a God left outside it (PANENT). Certainty 0.7 because he also calls the beliefs Christian, and the German was not opened.", alternatives: [{value: CHRIST, note: "He says 'my Christian beliefs' and he adopts John 14, which names the Father. If the code follows that name rather than the unity he glosses it as, the code is CHRIST.", cites: [{source: S2, locator: "Christian beliefs"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "Eleusis and the Christian mystics are the history he sets beside the sentence. They are not a second system he says he holds."}
  candidate_codes_considered:
    - {code: PANENT, reason: "One with God as the comprehensive reality, and a stated rejection of a creator/creation split."}
    - {code: CHRIST, reason: "The alternative. He uses the words Christian beliefs and quotes the Father, the Spirit, and mutual indwelling."}
    - {code: PANT, reason: "Against: the passage he adopts says the world cannot receive the Spirit. God is not only the world."}
    - {code: DEISM, reason: "Against: he does not leave a distant creator known only by reason. He says one is one with God (P27)."}
    - {code: ATHE, reason: "Against: the sentence is a belief in God. A case report later in the book, in which someone says he had done away with God, is not Hofmann's sentence."}
  lio_axes:
    A_locus: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "one with"}], how_known: "The German was not opened, and the alternative is named, so not 1.0. He keeps the Father in the promise he adopts and glosses the promise as unity with God the comprehensive reality.", alternatives: [{value: 4, note: "If the rejection of a creator/creation split is the whole locus, and the Father is only the Gospel's wording, A is 4. He still adopts the verse that names the Father.", cites: [{source: S2, locator: "duality of creator and creation"}]}], rationale: "Mixed. The promise he calls his own has a Father and a Spirit the world cannot receive, and also 'ye in me, and I in you,' which he reads as being one with God. Not a God only outside the world, and not only the world."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "1938"}], how_known: "Scored on the account of nature (P6). He states no law of events in the paragraph that was read. He is a chemist (P30): the lasting results are compounds and their effects. A scientist with no own statement on exceptions is B 3 at 0.5, with 4 as the alternative, never 4 (P35).", alternatives: [{value: 4, note: "If the laboratory work is read as an exceptionless order, B is 4. He does not say that.", cites: [{source: S1, locator: "synthesized"}]}], rationale: "Leans LIO, inferred from the chemistry, not from the religious paragraph. No exception is stated, and no claim that there is none."}
    C_ledger: {value: UNKNOWN, how_known: "The Eleusinian hope of a better death is reported from Cicero and Pindar, not stated as his ledger. The Gospel promise he adopts is about knowing a mutual indwelling, not a judgment."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "natural-scientific research"}], how_known: "One sentence joins the Gospel promise and the scientific call. Neither is said to cancel the other.", alternatives: [{value: 1, note: "If the Gospel promise is the authority and the laboratory is only the job, D is 1. He calls the promise the heart of both the beliefs and the scientific call.", cites: [{source: S2, locator: "heart"}]}], rationale: "D 2: the spirit of truth in the promise, and natural-scientific research, are one call in the sentence. Observation is not ranked above the promise, and the promise is not ranked above the research."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being and event (P7). The life-energy passage is about living things."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 2, so the true branch (A at most 1 and B at least 3, both at 0.7) does not apply (P4). B is also at 0.5. The named alternative on A is 4, which is not A at most 1, so the true branch is not taken from the alternative either.", note: "A 2 has no true branch. The 0.5 on B would keep it below the bar even if A moved."}
  statements:
    - text: "This promise constitutes the heart of my Christian beliefs and my call to natural-scientific research: we will attain to knowledge of the universe through the spirit of truth, and thereby to understanding of our being one with the deepest, most comprehensive reality, God."
      cites: [{source: S2, locator: "my Christian beliefs"}]
      date: "1980"
      context: "The chapter LSD Experience and Reality, immediately after he quotes John 14:16-20. The next sentence says ecclesiastical Christianity, determined by the duality of creator and creation, has largely obliterated the older legacy."
      axes: [A_locus, D_authority]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "The English edition's text layer. Page images were not viewed. The German 1979 printing was not opened, so the wording is Jonathan Ott's English. A Goethe couplet at the head of the chapter is Goethe's, not his, and was not scored. Reports of other people's sessions in the same book were not scored."
  changes_over_life: []
  coder_notes: "Coder's call: A is 2 because he keeps the Father in the promise and reads it as unity. B is the chemist's inference at 0.5, not a sentence about exceptions. He would plot faded. A line in a session report, that God and the Devil were human inventions, is marked as someone else's report (Gelpke's material sits in that part of the book) and was not scored. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Swiss is the article's word. No further label was read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1938-1979", certainty: 0.7, cites: [{source: S1, locator: "1938"}, {source: S1, locator: "1979"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.7, cites: [{source: S1, locator: "1906"}, {source: S1, locator: "1938"}], how_known: "1938 minus 1906, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "The English sentence is 1980. A is 2, and B is 3 only at 0.5. No axis is at 3 or 4 with certainty 0.7."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "The book is the last listed work. The English wording is the next year.", certainty: 0.7, cites: [{source: S2, locator: "1980"}], how_known: "The book."}
  worldview_during_major_work: {value: "The sentence is in the 1979 book, at the end of the span. No earlier sentence on God was used.", certainty: 0.7, cites: [{source: S2, locator: "1980"}], how_known: "The laboratory papers were not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting results are specified molecules, LSD and the mushroom compounds.", certainty: 0.7, cites: [{source: S1, locator: "synthesized"}], how_known: "The article. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1929"}], how_known: "The doctorate is 1929, when he was 23, and the synthesis is 1938."}
  circle_present: {value: "yes", rationale: "He says one is one with God the comprehensive reality, and he sets aside a creator standing over a separate creation.", certainty: 0.7, cites: [{source: S2, locator: "one with"}], how_known: "The book. Lane B only. It does not change the Lane A score."}
  reading: "Lane B, as belief, not a finding. Unity with a comprehensive reality is the labeled circle. The fear hypothesis is not applied."
  notes: "The Gospel verses are the text he adopts. The score does not treat them as a second Lane B source."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_other
    detail: "He calls them his Christian beliefs. He does not say Catholic, Protestant, or Orthodox, and he criticizes ecclesiastical Christianity's creator-and-creation split."
    cites: [{source: S2, locator: "Christian beliefs"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in Switzerland in his adult years."
  practice_gap:
    gap: unknown
    evidence: "The book states the beliefs. It does not say whether he attended a church."

institutions:
  - {value: "University of Zürich", role: "doctorate in medicinal chemistry, 1929", kind: university, years: "to 1929", certainty: 0.7, cites: [{source: S1, locator: "1929"}], how_known: "The article."}
  - {value: "Sandoz Laboratories, Basel", role: "chemist; director of natural products from 1956; retired 1971", kind: commercial, years: "1929-1971", certainty: 0.7, cites: [{source: S1, locator: "Sandoz"}], how_known: "The article. Hired after the doctorate. Director in 1956. Retired in 1971."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 437"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The German 1979 printing was not opened. The scored wording is the 1980 English, read from a text layer, page images not viewed."
    - "B is 0.5 because the chemistry does not state that there are no exceptions."
    - "Session reports in the book are other people's words and were not scored."
  open_questions:
    - "The German paragraph, if Ott's English departs from it."
    - "A sentence of his, outside this paragraph, on whether physical events have exceptions. That would move B off the inference."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Richard Pallardy"
    citation: "Pallardy, Richard. 'Albert Hofmann.' Encyclopaedia Britannica. https://www.britannica.com/biography/Albert-Hofmann"
    url: "https://www.britannica.com/biography/Albert-Hofmann"
    accessed: 2026-12-12
    reliability_note: "A signed article. The body was used. The Top Questions box and the Quick Facts box were not used."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Albert Hofmann"
    citation: "Hofmann, Albert. LSD: My Problem Child. Translated by Jonathan Ott. Los Angeles: J. P. Tarcher, 1980. Translation of LSD, mein Sorgenkind (1979). Text layer: https://archive.org/details/lsdmyproblemchil0000hofm_g1j0_1"
    url: "https://archive.org/details/lsdmyproblemchil0000hofm_g1j0_1"
    accessed: 2026-12-12
    reliability_note: "His book, in Ott's English. The text layer of an Internet Archive copy. Page images were not viewed. The German was not opened. Long line breaks in the layer were joined. Other people's session reports in the book were not scored."
    source_quality: "archive scan (OCR only)"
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

# Albert Hofmann

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Albert Hofmann was born in Baden, Switzerland, on 11 January 1906 and died in Burg, Switzerland, on 29 April 2008 [S1]. He first synthesized LSD in 1938 [S1]. In LSD: My Problem Child he says the heart of his Christian beliefs is being one with God, the deepest and most comprehensive reality, and he sets aside a split between creator and creation [S2]. primary_system is PANENT, with CHRIST as the alternative. A is 2 at 0.7. B is 3 at 0.5, from the chemistry. He would plot faded. The chart image was not redrawn.

## Life and work

A doctorate in medicinal chemistry at Zürich in 1929, then Sandoz in Basel, director of natural products in 1956, retired in 1971 [S1]. The deliberate LSD dose is 19 April 1943 [S1]. Psilocybin and psilocin are 1958 [S1].

## Contribution and impact

The span used is 1938 to 1979. The coarse band is 20c_late.

## Childhood and education

The article says the family lacked means, and that he worked as a teenager when his father became ill [S1]. No childhood church is named.

## Adult working worldview

The scored paragraph follows a quotation of John 14. He calls that promise the heart of his Christian beliefs and of his scientific call, and he reads it as being one with God [S2]. The next sentence says ecclesiastical Christianity's duality of creator and creation has largely obliterated an older unity [S2]. A is 2. The alternative is 4. B is not taken from this paragraph. It is the chemist's inference, 3 at 0.5. mid_basin stays below the bar because A is 2 and B is at 0.5.

Session reports printed in the same book are other people's words. They were not scored.

## Heritage (context only)

Swiss is the article's word [S1]. Nothing further was read.

## Timing

He was 32 in 1938 [S1]. The sentence is in the 1979 book, at the end of the span. The English wording read is 1980 [S2]. No axis is at 3 or 4 with certainty 0.7.

## Lane B notes (labeled belief model)

The lasting results are specified molecules [S1]. The labeled circle is the unity with a comprehensive reality [S2]. Belief, not a finding. It does not change A or B.

## Open questions

The German paragraph, if Ott's English departs from it. A sentence of his on whether physical events have exceptions, which would move B off the inference.

## Research log

- 2026-12-12: Read Pallardy's Britannica article body, skipping the Top Questions and the Quick Facts, and the text layer of the 1980 English of LSD: My Problem Child. The German 1979 printing was not opened. Page images were not viewed.
- 2026-12-31: Read the MAPS English of Natural Science and the Mystical World View. He describes laws that govern the material universe, and he says that picture is only half of reality. B stays 3 at 0.5. He would plot faded.
