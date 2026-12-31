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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the 1854 lecture excerpts. The laws he names are still laws of historical development. A sentence that the historian should not unveil the relation of mankind to God and nature was seen only as a catalog description of the 1880 preface, not in a text opened here, so it was not scored. B stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Deutsche Biographie entries. A 1 at 0.7 from the 1854 lecture: every epoch is immediate to God, and God is not the evolving World-Spirit. B stays below the bar: the laws he names are laws of historical development, unknown to us, not a statement about physical events. Would not plot. Draft, not reviewed."}

identity:
  id: von-ranke-leopold
  display_name: "Leopold von Ranke"
  roster:
    canonical_name: "Leopold von Ranke"
    rank: 963
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Franz Leopold von Ranke", certainty: 0.7, cites: [{source: S1, locator: "Franz Leopold von Ranke"}], how_known: "The Neue Deutsche Biographie entry. The ennoblement is 1865. One source for the full form."}
  native_name: {value: "Leopold von Ranke", certainty: 0.7, cites: [{source: S1, locator: "Ranke, Leopold von"}], how_known: "The Deutsche Biographie heading."}
  aliases:
    - {name: "Leopold Ranke", kind: other}
    - {name: "Franz Leopold Ranke", kind: other}

basics:
  birth:
    date: {value: "1795-12-21", certainty: 0.5, cites: [{source: S1, locator: "21.12."}], how_known: "The family tradition gives 21 December. The church book, as the biography reports it, gives 20 December. The two days cannot both be the birth day, so 0.5 (P25).", alternatives: [{value: "1795-12-20", note: "The church-book day reported in the biography.", cites: [{source: S1, locator: "20.12."}]}]}
    place: {value: "Wiehe an der Unstrut", modern_name: "Wiehe, Germany", polity_then: "Electorate of Saxony", certainty: 0.7, cites: [{source: S1, locator: "Wiehe/Unstrut"}], how_known: "The biography. One source for the town."}
  death:
    date: {value: "1886-05-23", certainty: 0.7, cites: [{source: S1, locator: "23.5.1886"}], how_known: "The biography. One source."}
    place: {value: "Berlin", modern_name: "Berlin, Germany", polity_then: "German Empire", certainty: 0.7, cites: [{source: S1, locator: "Berlin"}], how_known: "The biography. One source."}
  first_lasting_contribution_year: {value: 1824, certainty: 0.7, cites: [{source: S1, locator: "1824"}], how_known: "Geschichten der romanischen und germanischen Völker, with Zur Kritik neuerer Geschichtsschreiber, is 1824. The biography treats that book as the entry to the academic career."}
  era_bucket: {value: "1750 to 1849", certainty: 0.7, cites: [{source: S1, locator: "1824"}], how_known: "1824 falls in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Wiehe"}], how_known: "Wiehe is in Germany, which is Western Europe in the region list."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Berlin"}], how_known: "The long post is Berlin. Germany is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "Historiker"}], how_known: "The biography. One source."}
  languages_of_work: {value: [German], certainty: 0.7, cites: [{source: S2, locator: "1854"}], how_known: "The 1854 lectures were given in German. The English used here is Wines's translation."}
  occupations: {value: ["historian", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Professor"}], how_known: "The biography: extraordinary professor at Berlin in 1824, ordinary professor in 1834, emeritus in 1871."}

contribution:
  primary_domain: history
  era_bucket: 19c
  fields: {value: ["history", "source criticism"], certainty: 0.7, cites: [{source: S1, locator: "1824"}, {source: S2, locator: "1854"}], how_known: "From the 1824 book to the 1854 lectures used here. The coarse band is 19c. Later volumes of the Weltgeschichte were not dated in the pages used, and the end of the span may be early."}
  lasting_original_contributions:
    - {value: "Geschichten der romanischen und germanischen Völker von 1494 bis 1514, with Zur Kritik neuerer Geschichtsschreiber", year: 1824, kind: work, lasting: "The biography treats the book and the critical appendix as the start of his source-critical history.", certainty: 0.7, cites: [{source: S1, locator: "1824"}], how_known: "The biography. The book was not opened for a God sentence."}
    - {value: "Lectures on modern history to King Maximilian II of Bavaria", year: 1854, kind: work, lasting: "The first lecture states that every epoch is immediate to God. The lectures were published later as Über die Epochen der neueren Geschichte.", certainty: 0.7, cites: [{source: S2, locator: "1854"}], how_known: "The German History in Documents translation of the lecture. The critical edition was not opened."}
  evidence_of_impact:
    - {value: "Professor of history at Berlin, ordinary professor from 1834.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "1834"}], how_known: "The biography."}
  major_works:
    - {value: "Geschichten der romanischen und germanischen Völker", year: 1824, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1824"}], how_known: "The biography. Not opened."}
    - {value: "Über die Epochen der neueren Geschichte", year: 1854, kind: other, certainty: 0.7, cites: [{source: S2, locator: "1854"}], how_known: "The lectures of 1854, read in the English translation. The publication year of the book is later. The lecture year is the one used."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The 1824 book and the source-critical appendix are lasting work in history.", certainty: 0.7, cites: [{source: S1, locator: "1824"}], how_known: "The biography."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The biography names clerical ancestors. It does not state the household church of his childhood in the paragraphs read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated in the paragraphs read."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Wiehe is the birthplace. The household is not described in the paragraphs read."}
  schooling:
    - {value: "Studied at Leipzig. The biography's later paragraphs were not fully copied. The 1824 appointment is the dated adult fact used.", stage: university, certainty: 0.5, cites: [{source: S1, locator: "Berlin"}], how_known: "The Berlin appointment is in the entry. The Leipzig years were seen in the search summary and not copied from the entry. Certainty 0.5."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "Wiehe"}], how_known: "Inferred from the birth place. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1824-1854", certainty: 0.5, cites: [{source: S1, locator: "1824"}, {source: S2, locator: "1854"}], how_known: "From the 1824 book to the 1854 lectures, the latest work dated in the pages used. Later histories were not dated here, so the end may be early."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 1854 lecture he says a view that makes mankind the evolving God leads only to pantheism, and that he rejects an unworthy conception of God and man. He does not state a law of physical events.", certainty: 0.7, cites: [{source: S2, locator: "pantheism"}], how_known: "Wines's English of the lecture. The German critical edition was not opened."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.5, cites: [{source: S2, locator: "immediate to God"}], how_known: "The lecture speaks of God and of the divine, and it rejects pantheism. It does not name a church. Certainty 0.5 because the confession is of God in history, not of a church, and the German was not opened.", alternatives: [{value: CLASS_THEISM, note: "If the code follows a God who is not the world, and not a church he does not name, the code is classical theism. He does not argue to God from the world by reason in the lecture.", cites: [{source: S2, locator: "God"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "God, the divine, and a rejection of the pantheist reading. No church is named in the lecture, so the code stays at 0.5."}
    - {code: CLASS_THEISM, reason: "The alternative, if the unnamed church means the code should follow the God who is not the world."}
    - {code: PANT, reason: "Against: he says the Hegelian reading can lead only to pantheism, and he rejects it. He does not identify God with history."}
    - {code: DEISM, reason: "Against: nothing read rejects revelation."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "immediate to God"}, {source: S2, locator: "existing in no particular time"}], how_known: "The lecture in Wines's English. The German was not opened, so not 1.0. Every epoch is immediate to God. God exists in no particular time and gazes over the whole of historical humanity. He rejects the view that mankind is the evolving God.", alternatives: [{value: 0, note: "If a God who exists in no particular time is the full transcendent pole, A is 0. The lecture does not say outside the world.", cites: [{source: S2, locator: "no particular time"}]}, {value: 2, note: "If immediate to God means God is in the epoch, A is 2. He rejects the evolving God, and he does not say God is the epoch.", cites: [{source: S2, locator: "pantheism"}]}], rationale: "Leans to a God who is not the world. Epochs stand immediate to God, and God is not in any particular time. He refuses the pantheist reading. He does not say outside the world, so not 0."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). He says humanity's developments come to view according to laws which are unknown to us, more mysterious and greater than we can conceive. Those are laws of historical development. He does not say whether physical events have exceptions.", note: "The historical-laws sentence was the passage checked."}
    C_ledger: {value: UNKNOWN, how_known: "Equal rights of generations before God is a claim about historical worth. It is not a stated reward or punishment of persons."}
    D_authority: {value: UNKNOWN, how_known: "He says the historian should not conceive the universal a priori, as the philosopher does. That ranks historical study against a philosopher's scheme. It does not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7). The lecture's exclusions are peoples outside a historical movement, which is not a physical in-group rule."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 1 at 0.7. B is below the bar. The test needs B (P4).", note: "He would not plot."}
  statements:
    - text: "I would maintain that every epoch is immediate to God, and that its value consists, not in what follows it, but in its own existence, its own proper self."
      cites: [{source: S2, locator: "immediate to God"}]
      date: "1854"
      context: "The first lecture to King Maximilian II, on progress in history. Wines's English. The German critical edition was not opened."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "The translation on German History in Documents and Images, which cites Wines, The Secret of World History (1981). The German sentence was seen in a separate transcription and was not the text quoted."
    - text: "It seems to me—if I may dare the remark—that God, existing in no particular time, gazes over the whole historic humanity in its totality and finds them all equally valuable."
      cites: [{source: S2, locator: "no particular time"}]
      date: "1854"
      context: "The same lecture, after the sentence on progress as a stream."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "Wines's English. The German was not opened."
    - text: "This doctrine, by which the World-Spirit causes events equally by deception and takes advantage of human suffering in order to gain its goal, is based upon an extremely unworthy conception of God and Man. It can lead only to pantheism. Mankind would thus be the evolving God who gives birth to Himself through a spiritual process which is part of His nature."
      cites: [{source: S2, locator: "pantheism"}]
      date: "1854"
      context: "The same lecture, rejecting a Hegelian account of leading ideas."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "He is stating the view he rejects. The rejection is his."
    - text: "humanity contains within itself an endless variety of developments which come to view from time to time, according to laws which are unknown to us, more mysterious, and greater than we can conceive."
      cites: [{source: S2, locator: "laws which are unknown"}]
      date: "1854"
      context: "The same lecture, on guiding ideas. The laws are the laws of those historical developments."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "Used only to show why B stays below the bar. The laws named are historical."
  changes_over_life: []
  coder_notes: "Coder's call: A is 1 at 0.7, not 0, because the lecture does not say outside the world. Coder's call: B stays below the bar. The laws he names are historical. He would not plot. The 1820 letter to his brother Heinrich was seen only in a secondary English and was not used. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The biography traces ancestors to Mansfeld. A heritage label beyond that was not copied."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Clerical ancestors are named. The childhood church was not stated in the paragraphs read."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "The church-book day is mentioned. A baptism entry was not quoted."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1824-1854", certainty: 0.5, cites: [{source: S1, locator: "1824"}, {source: S2, locator: "1854"}], how_known: "See working_years. The end may be early."}
  age_at_first_lasting_contribution: {value: 29, certainty: 0.7, cites: [{source: S1, locator: "1795"}, {source: S1, locator: "1824"}], how_known: "1824 minus 1795, no month adjustment (P30). The birth day is disputed and is not used."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 1. B is below the bar. No axis is at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored axis is 1.", certainty: 0.7, cites: [{source: S2, locator: "1854"}], how_known: "The lecture."}
  worldview_during_major_work: {value: "The 1854 lecture is the end of the span used. The 1824 book was not opened for an earlier sentence.", certainty: 0.5, cites: [{source: S2, locator: "1854"}], how_known: "Earlier works not read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is source-critical history, not a formal system of definition and consequence.", certainty: 0.7, cites: [{source: S1, locator: "Quellenkritik"}], how_known: "The biography. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "1824"}], how_known: "The schooling was not fully copied. A geometric form is not dated."}
  circle_present: {value: "no", rationale: "He rejects the view that mankind is the evolving God. He does not identify God with history.", certainty: 0.7, cites: [{source: S2, locator: "pantheism"}], how_known: "The lecture. Lane B only."}
  reading: "Lane B, as belief, not a finding. A God to whom each epoch is immediate, with nature's course unscored, is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The lecture is Lane A. This block does not change it."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The lecture speaks of God and rejects pantheism. No church is named in the pages used. The Deutsche Biographie entry says no confession is given in the index line."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: unknown
    evidence: "No church label was set, so there is nothing to compare."

institutions:
  - {value: "University of Berlin", role: "extraordinary professor from 1824, ordinary professor from 1834, emeritus 1871", kind: university, years: "1824-1871", certainty: 0.7, cites: [{source: S1, locator: "Berlin"}], how_known: "The biography."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 963"}], how_known: "The study roster."}
  controversies:
    - {value: "The birth day. Family tradition gives 21 December 1795. The church book, as the biography reports it, gives 20 December.", certainty: 0.5, cites: [{source: S1, locator: "20.12."}], how_known: "Named on the birth date."}
  data_quality_flags:
    - "Birth day 21 December against the church-book 20 December. Certainty 0.5."
    - "The lecture was read in Wines's English. The German critical edition was not opened."
    - "The 1824 book was not opened."
    - "The working span ends at 1854 because later works were not dated in the pages used. The end may be early."
    - "The Leipzig schooling was not copied from the biography. The schooling line is capped at 0.5."
  open_questions:
    - "Open the German of the 1854 lecture and confirm the God sentences."
    - "A sentence on physical events, if one exists in the histories, could score B."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Ulrich Muhlack"
    citation: "Muhlack, Ulrich. 'Ranke, Franz Leopold von.' Neue Deutsche Biographie 21 (2003), on Deutsche Biographie. Birth 20 December, by family tradition 21 December, 1795, Wiehe. Death 23 May 1886, Berlin. Geschichten der romanischen und germanischen Völker (1824). Berlin professorship. https://www.deutsche-biographie.de/gnd118598279.html"
    url: "https://www.deutsche-biographie.de/gnd118598279.html"
    accessed: 2026-12-26
    reliability_note: "The signed NDB entry, with the older ADB life on the same page. Used for the life dates and the 1824 book. The ADB discussion of the church-book day was read on that page."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Leopold von Ranke"
    year: 1854
    citation: "Ranke, Leopold von. Lectures on modern history to King Maximilian II, 1854. English translation by Roger Wines, in The Secret of World History (Fordham University Press, 1981), as reprinted by German History in Documents and Images. https://germanhistorydocs.org/en/from-vormaerz-to-prussian-dominance-1815-1866/leopold-von-ranke-excerpts-from-selected-works-1824-1881"
    url: "https://germanhistorydocs.org/en/from-vormaerz-to-prussian-dominance-1815-1866/leopold-von-ranke-excerpts-from-selected-works-1824-1881"
    accessed: 2026-12-26
    reliability_note: "A scholarly English of the lecture, reprinted by the German Historical Institute. The German critical edition, Schieder and Berding 1971, was not opened. Capped because the wording scored is the translation."
    source_quality: "scholarly edition or monograph"
    used_for: [contribution, worldview, timing, lane_b]
  - id: S3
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

# Leopold von Ranke

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Leopold von Ranke was born at Wiehe in December 1795. The family day is 21 December. The church book, as the biography reports it, gives 20 December [S1]. He died in Berlin on 23 May 1886 [S1]. The first book is 1824 [S1]. In the 1854 lecture every epoch is immediate to God, and God exists in no particular time [S2]. A 1 at 0.7. B stays below the bar. He would not plot. The chart image was not redrawn.

## Life and work

The 1824 book opened the Berlin career. He was ordinary professor from 1834 and emeritus in 1871 [S1].

## Contribution and impact

The span used is 1824 to 1854. The coarse band is 19c. Later works were not dated in the pages used.

## Childhood and education

Wiehe is the birthplace [S1]. The household church was not stated in the paragraphs read.

## Adult working worldview

Every epoch is immediate to God. God, in no particular time, finds the generations equally valuable. The reading that makes mankind the evolving God is the one he rejects [S2]. A is 1. The laws he names are laws of historical development, unknown to us. They are not a statement about physical events. B stays below the bar.

## Heritage (context only)

No childhood church was copied from the biography.

## Timing

He was 29 in 1824 [S1]. No axis is at 3 or 4.

## Lane B notes (labeled belief model)

The work is history [S1]. He rejects the pantheist reading [S2]. Belief, not a finding.

## Open questions

The German of the 1854 lecture. A sentence on physical events.

## Research log

- 2026-12-31: Re-read the 1854 lecture excerpts. The historical-laws sentence is still not a statement about physical events. B stays below the bar.
- 2026-12-26: Read the Deutsche Biographie page and the German History in Documents English of the 1854 lecture. The 1824 book and the German critical edition were not opened. The 1820 letter to Heinrich Ranke was not used.
