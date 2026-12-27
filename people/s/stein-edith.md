---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created from the 2002 English of Finite and Eternal Being. A 0 at 0.7: God's point of view, and a life pre-designed in providence. B stays below the bar. The claim is about her life, not physical events. Would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "B moved from below the bar to 2 at 0.7. The essay Spirituality of the Christian Woman says God can intervene by miracles in the normal course of external natural occurrences. A stays 0. mid_basin has no branch, because A is at most 1 and B is 2, and was not decided. She would plot dark and hollow."}

identity:
  id: stein-edith
  display_name: "Edith Stein"
  roster:
    canonical_name: "Edith Stein"
    rank: 275
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Edith Stein", certainty: 0.7, cites: [{source: S1, locator: "biographical sketch"}], how_known: "The edition's biographical sketch. The religious name is in the same volume."}
  native_name: {value: UNKNOWN, how_known: "The pages read are the English translation."}
  aliases:
    - {name: "Teresa Benedicta of the Cross", kind: "religious name"}

basics:
  birth:
    date: {value: "1891", certainty: 0.7, cites: [{source: S1, locator: "1891"}], how_known: "The edition's biographical sketch. No day was given there."}
    place: {value: "Breslau", modern_name: "Wrocław, Poland", polity_then: "German Empire", certainty: 0.7, cites: [{source: S1, locator: "Breslau"}], how_known: "The sketch. Breslau in 1891 was in Germany."}
  death:
    date: {value: "1942-08-09", certainty: 0.7, cites: [{source: S1, locator: "9 August 1942"}], how_known: "The sketch. Auschwitz-Birkenau."}
    place: {value: "Auschwitz-Birkenau", modern_name: "Oświęcim, Poland", polity_then: "German-occupied Poland", certainty: 0.7, cites: [{source: S1, locator: "Auschwitz"}], how_known: "The sketch."}
  first_lasting_contribution_year: {value: 1936, certainty: 0.7, cites: [{source: S1, locator: "1 September 1936"}], how_known: "The author's preface is dated Cologne-Lindenthal, 1 September 1936. She says she wrote the book in the novitiate. Potency and Act, 1931, was not used as the first lasting work. The published book is the revision."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1936"}], how_known: "1936 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Breslau"}], how_known: "Breslau in 1891 was in Germany. Germany is Western Europe in the region list."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Cologne"}], how_known: "Freiburg, Speyer, Cologne, and Echt in the Netherlands. The Netherlands is Western Europe."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "she"}], how_known: "The sketch. One source."}
  languages_of_work: {value: [German], certainty: 0.7, cites: [{source: S1, locator: "Endliches und Ewiges Sein"}], how_known: "The book was written in German. The pages read are the English translation."}
  occupations: {value: ["philosopher", "teacher", "Carmelite"], certainty: 0.7, cites: [{source: S1, locator: "Carmel"}], how_known: "The sketch and her letter in the introduction."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_early
  fields: {value: ["phenomenology", "ontology"], certainty: 0.7, cites: [{source: S1, locator: "1936"}, {source: S1, locator: "1942"}], how_known: "The 1936 preface through her death in 1942. The coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "Finite and Eternal Being", year: 1936, kind: work, lasting: "Her ontology, written in the novitiate and dated 1 September 1936. It was not published until 1950.", certainty: 0.7, cites: [{source: S1, locator: "1 September 1936"}], how_known: "The preface and the publication note in the same volume."}
  evidence_of_impact:
    - {value: "The German edition appeared in 1950. The English translation used here is 2002.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "1950"}], how_known: "The introduction."}
  major_works:
    - {value: "Finite and Eternal Being", year: 1936, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1936"}], how_known: "The preface date. Printed in 1950."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Finite and Eternal Being is a lasting work in philosophy.", certainty: 0.7, cites: [{source: S1, locator: "ontology"}], how_known: "The edition."}

childhood:
  family_religion: {value: "A practicing Jewish family. The sketch says she abandoned that faith as a teenager.", certainty: 0.7, cites: [{source: S1, locator: "Jewish family"}], how_known: "The edition's biographical sketch. A teenage abandonment does not score the adult axes (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "The family is called practicing. A home rite is not described."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Not described in the pages used."}
  schooling:
    - {value: "Student and assistant of Edmund Husserl. Dissertation On the Problem of Empathy.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Husserl"}], how_known: "The sketch."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "Breslau"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1936-1942", certainty: 0.7, cites: [{source: S1, locator: "1936"}, {source: S1, locator: "1942"}], how_known: "From the dated preface to her death. The 1931 Potency and Act was the earlier draft and was not used to start the span."}
  nominal_affiliations:
    - {value: "The preface says she had found the way to Christ and his church. The sketch says she was baptized in 1922 and later entered the Carmel in Cologne.", certainty: 0.7, cites: [{source: S1, locator: "Christ and his church"}], how_known: "The author's preface and the sketch in the same volume."}
  self_described_science_religion_relation: {value: "She says God can intervene by miracles in the normal course of external natural occurrences. She does not say how science stands to that claim.", certainty: 0.7, cites: [{source: S3, locator: "miracles"}], how_known: "The essay, her words, in the ICS English. The German was not opened."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "Christ and his church"}, {source: S1, locator: "p. 113"}], how_known: "She names Christ and his church, and she writes of God's providence. One English translation of the German, so not 1.0. The German was not opened.", alternatives: [{value: CLASS_THEISM, note: "If the code follows the eternal divine I and not the church she names, the code is classical theism. She names the church.", cites: [{source: S1, locator: "I am"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the pages used."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The preface names Christ and his church, and the book is written from that faith."}
    - {code: CLASS_THEISM, reason: "The alternative, if the eternal I of God carries the code and the church is only the setting."}
    - {code: JUDA, reason: "Against for the adult years: the sketch says she left the Jewish faith as a teenager and was baptized in 1922. The family faith is heritage."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "p. 113"}], how_known: "One translation, so not 1.0. She writes of God's point of view, the all-seeing eye of God, and divine providence. The divine I is an eternal act, not a thing in the world.", alternatives: [{value: 1, note: "If God's point of view is not a person outside the world, A is 1. She does not say outside in those words. The eternal act is not identified with the world.", cites: [{source: S1, locator: "divine I"}]}], rationale: "At the transcendent pole. A personal God who sees and whose plan holds her life. Not the world."}
    B_cause: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "miracles"}], how_known: "Scored on the account of nature (P6). She is not a scientist (P30). The essay says God can intervene by miracles in the normal course of external natural occurrences. That is a normal course, and a stated intervention in it. The page is a web copy of the ICS English, so not 1.0. Alternative 1 if the intervention is the ordinary course and the normal course is only the human limit. Alternative 3 if the parenthesis is only a comparison for education and not her account of events.", alternatives: [{value: 1, note: "If miracles are how external events ordinarily go, B is 1. She calls the course normal, and the miracle an intervention in it.", cites: [{source: S3, locator: "normal course"}]}, {value: 3, note: "If the miracle clause is only an analogy for forming the soul, and not a claim about external events, B is 3 or stays below the bar. The clause says external natural occurrences.", cites: [{source: S3, locator: "external natural occurrences"}]}], rationale: "Mixed. There is a normal course of external natural occurrences, and God can intervene in it by miracles. The exception is stated, and it is not limited to one past event. Not B 3, because the intervention is left open as something God can do."}
    C_ledger: {value: UNKNOWN, how_known: "The light of glory is hoped for. A stated judgment of persons was not the sentence used."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "faith and theology"}], how_known: "She says reason should not bar out what faith and theology make visible, and she also uses phenomenological analysis. Neither cancels the other in the pages read.", alternatives: [{value: 1, note: "If faith is the final authority and the analysis only serves it, D is 1. She keeps the analysis.", cites: [{source: S1, locator: "natural reason"}]}], rationale: "D 2. Faith informs the question of the first existent. The method of the book is still an analysis of being."}
    E_scope: {value: UNKNOWN, how_known: "Providence over her life is not a statement that the rules differ for a group across physical events (P7)."}
  mid_basin: {value: TODO, how_known: "A is 0 at 0.7, and the alternative 1 is also at most 1. B is 2 at 0.7. The test has no branch for A at most 1 with B at 2 (P4, P6). Not scored true or false.", note: "She would plot dark and hollow. mid_basin was not decided."}
  statements:
    - text: "What did not lie in my plan lay in God's plan. And the more often such things happen to me the more lively becomes in me the conviction of my faith that—from God's point of view—nothing is accidental, that my entire life, even in the most minute details, was pre-designed in the plans of divine providence and is thus for the all-seeing eye of God a perfect coherence of meaning."
      cites: [{source: S1, locator: "p. 113"}]
      date: "1936-09-01"
      context: "Finite and Eternal Being, the meditation on providence. The preface of the book is dated 1 September 1936. The page number is the English translation's."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
      note: "The 2002 Reinhardt English, read in a web copy of the ICS volume. The German was not opened. Line breaks were joined."
    - text: "God, who has given nature, can transform it in a manner which turns it from its natural course of development (just as He can intervene by His miracles in the normal course of external natural occurrences)."
      cites: [{source: S3, locator: "miracles"}]
      context: "Spirituality of the Christian Woman, in the section on woman's formation. She has said that nature and freedom set limits on education, and she then says those limits do not bind God."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read on the EWTN page, which says the text is taken from ICS Collected Works, volume 2, Essays on Woman, 1987. The German was not opened. The essay's own year was not on the page."
  changes_over_life:
    - {value: "The sketch says she left the Jewish faith as a teenager and was baptized Catholic in 1922, before the 1936 book.", certainty: 0.7, cites: [{source: S1, locator: "1922"}], how_known: "The sketch. The teenage years are not the scored view (P29)."}
  coder_notes: "Coder's call: A is 0 from the providence passage. Coder's call: B 2 at 0.7 from the essay on miracles in the normal course of external events. mid_basin has no branch and was not decided. She would plot dark and hollow. The German was not opened. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The sketch says Jewish ancestry, and that this dimmed her academic prospects under the Nazis.", certainty: 0.7, cites: [{source: S1, locator: "Jewish ancestry"}], how_known: "The sketch."}
  religious_heritage_by_birth: {value: "A practicing Jewish family.", certainty: 0.7, cites: [{source: S1, locator: "Jewish family"}], how_known: "The sketch."}
  baptism_or_initiation: {value: "Baptized and confirmed in the Catholic Church in 1922, after reading the Life of St. Teresa of Avila in 1921.", certainty: 0.7, cites: [{source: S1, locator: "1922"}], how_known: "The sketch."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not described."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1936-1942", certainty: 0.7, cites: [{source: S1, locator: "1936"}, {source: S1, locator: "1942"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 45, certainty: 0.7, cites: [{source: S1, locator: "1891"}, {source: S1, locator: "1936"}], how_known: "1936 minus 1891, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 0 and B is 2. No axis is at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No axis is scored at 3 or 4.", certainty: 0.7, cites: [{source: S3, locator: "miracles"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The providence passage is in the 1936 book. The miracle sentence is in an essay whose own year was not on the page read. No change of view is documented.", certainty: 0.5, cites: [{source: S1, locator: "p. 113"}, {source: S3, locator: "miracles"}], how_known: "The book and the essay."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The book is an ontology, an ordered account of being, not a formal geometric system.", certainty: 0.7, cites: [{source: S1, locator: "ontology"}], how_known: "The preface. Lane B only."}
  form_acquired: {value: "adulthood, before major work", certainty: 0.7, cites: [{source: S1, locator: "Husserl"}], how_known: "The phenomenological training is before 1936. Lane B only."}
  circle_present: {value: "no", rationale: "She writes of God's point of view and an eternal divine act. She does not identify God with the world.", certainty: 0.7, cites: [{source: S1, locator: "p. 113"}], how_known: "The book. Lane B only."}
  reading: "Lane B, as belief, not a finding. A personal God and providence are not the labeled circle. The fear hypothesis is not applied."
  notes: "The book is Lane A. This block does not change it."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "The preface says she had found the way to Christ and his church. The sketch says she was baptized in 1922 and entered the Carmel in Cologne."
    cites: [{source: S1, locator: "Christ and his church"}]
  conformity_pressure:
    level: unknown
    evidence: "The sketch records the Nazi roundup of Catholics of Jewish descent in 1942. That is a racial persecution of people who were Catholic, not a sanction for leaving the church. It was not coded as pressure for religious dissent."
  practice_gap:
    gap: aligned
    evidence: "The book states the faith, and the sketch records the baptism and the Carmel. No contrary document from the adult years was read."
    cites: [{source: S1, locator: "Carmel"}]

institutions:
  - {value: "University of Freiburg", role: "Husserl's assistant; later applied for a professorship", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Freiburg"}], how_known: "The sketch and the preface."}
  - {value: "Carmel of Cologne", role: "entered after the novitiate work on this book", kind: "religious body", certainty: 0.7, cites: [{source: S1, locator: "Cologne"}], how_known: "The sketch."}
collaborators:
  - {value: "Edmund Husserl, her teacher", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Husserl"}], how_known: "The sketch."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 275"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The German was not opened. The scored wording is Reinhardt's 2002 English, read in a web copy."
    - "Life dates are from the edition's biographical sketch, one source."
  open_questions:
    - "The German of the miracle sentence, if opened, would confirm the English."
    - "The essay's own year, if a page used here states it."
    - "mid_basin has no branch for A 0 and B 2. That decision is not made here."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Edith Stein"
    citation: "Stein, Edith. Finite and Eternal Being: An Attempt at an Ascent to the Meaning of Being. Translated by Kurt F. Reinhardt. Washington: ICS Publications, 2002. Author's preface dated Cologne-Lindenthal, 1 September 1936. The providence passage is at p. 113 of this English. Read in a web copy of that volume."
    url: "https://www.scribd.com/document/756875187/Finite-Being-and-Eternal-Being-Edith-Stein-Z-Library"
    accessed: 2026-12-12
    reliability_note: "Her book in the 2002 English. The German was not opened. The biographical sketch in the same volume is the editor's, so life facts stay at 0.7. The web copy is not the print book."
    source_quality: "unofficial web copy"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, religion_conformity, institutions, collaborators]
  - id: S2
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Edith Stein"
    citation: "Stein, Edith. 'Spirituality of the Christian Woman.' English text on EWTN. The page says the text is taken from The Collected Works of Edith Stein, Volume Two, Essays on Woman. Washington: ICS Publications, 1987. https://www.ewtn.com/catholicism/library/edith-stein-10180"
    url: "https://www.ewtn.com/catholicism/library/edith-stein-10180"
    accessed: 2026-12-26
    reliability_note: "Her essay in English, read on a web page. The German was not opened. Used for B."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
---

# Edith Stein

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Edith Stein was born in Breslau in 1891 and died at Auschwitz-Birkenau on 9 August 1942 [S1]. *Finite and Eternal Being* is dated 1 September 1936 [S1]. In it she says that what was not in her plan was in God's, and that from God's point of view nothing in her life is accidental [S1]. In an essay on Christian women she says God can intervene by miracles in the normal course of external natural occurrences [S3]. primary_system is CHRIST. A is 0 at 0.7. B is 2 at 0.7. mid_basin has no branch and was not decided. She would plot dark and hollow. The chart image was not redrawn.

## Life and work

A Jewish family, Husserl's student, baptism in 1922, then the Carmel in Cologne and later Echt [S1].

## Contribution and impact

The span used is 1936 to 1942. The coarse band is 20c_early. The book was printed in 1950 [S1].

## Childhood and education

The sketch says a practicing Jewish family and a teenage abandonment of that faith [S1]. That does not score the adult axes.

## Adult working worldview

She writes of God's point of view and of a life pre-designed in providence [S1]. A is 0. The essay says God can intervene by miracles in the normal course of external natural occurrences [S3]. B is 2. mid_basin has no branch and was not decided. She would plot dark and hollow.

## Heritage (context only)

The Jewish family and the 1922 baptism are the heritage and the change [S1]. Nothing further was read.

## Timing

She was 45 in 1936 [S1]. No axis is at 3 or 4 with certainty 0.7.

## Lane B notes (labeled belief model)

The work is an ontology [S1]. She does not identify God with the world [S1]. Belief, not a finding.

## Open questions

The German of the miracle sentence. The essay's year. mid_basin was not decided.

## Research log

- 2026-12-12: Read the 2002 English in a web copy, including the biographical sketch, the preface dated 1 September 1936, and the providence passage at p. 113. The German was not opened.
- 2026-12-26: Read the EWTN English of Spirituality of the Christian Woman. The miracle sentence moved B to 2 at 0.7. The German was not opened. The essay's own year was not on the page.
