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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read selected Danmark expedition diary entries in Kehrt's transcription. He writes Ach du lieber Gott, and he answers Koch with the Danish phrase the translators gloss as only God knows. Those are idioms. They do not place or deny God. A moves from unknown to below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica Kids and the Encyclopedia.com DSB entry. A UNKNOWN: no sentence of his on God was read. B 3 at 0.5 from the continental-drift theory (P35). Would not plot. Draft, not reviewed."}

identity:
  id: wegener-alfred
  display_name: "Alfred Wegener"
  roster:
    canonical_name: "Alfred Wegener"
    rank: 239
    F: 2
    models: [Claude, Gemini]
    band: "extended (2)"
    status: core
    field: geology
    field_bucket: earth science
  full_name: {value: "Alfred Lothar Wegener", certainty: 1.0, cites: [{source: S1, locator: "Alfred Lothar Wegener"}, {source: S2, locator: "Alfred Lothar Wegener"}], how_known: "Britannica Kids and the Encyclopedia.com entry."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1880-11-01", certainty: 1.0, cites: [{source: S1, locator: "November 1, 1880"}, {source: S2, locator: "1 November 1880"}], how_known: "Both sources."}
    place: {value: "Berlin, Germany", modern_name: "Berlin, Germany", polity_then: "German Empire", certainty: 1.0, cites: [{source: S1, locator: "Berlin, Germany"}, {source: S2, locator: "Berlin, Germany"}], how_known: "Both sources."}
  death:
    date: {value: "1930-11", certainty: 0.7, cites: [{source: S1, locator: "November 1930"}, {source: S2, locator: "November 1930"}], how_known: "Both sources give November 1930 and do not give the day."}
    place: {value: "Greenland", modern_name: "Greenland", certainty: 0.7, cites: [{source: S1, locator: "Greenland"}, {source: S2, locator: "West Greenland"}], how_known: "Britannica Kids says Greenland. The Encyclopedia.com entry says West Greenland. The place is held at 0.7 because the two pages differ on the part of Greenland."}
  first_lasting_contribution_year: {value: 1912, certainty: 0.7, cites: [{source: S1, locator: "1912"}, {source: S2, locator: "1912"}], how_known: "Britannica Kids says he first presented the theory in lectures in 1912. The Encyclopedia.com entry says he published two papers on the origin of continents in 1912. The book is 1915."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1912"}], how_known: "1912 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Germany"}, {source: S2, locator: "Germany"}], how_known: "Germany is Western Europe in the region list."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Marburg and Hamburg"}, {source: S1, locator: "Graz"}], how_known: "Marburg, Hamburg, and Graz. Germany and Austria are Western Europe. The Greenland expeditions are field seasons, not the base."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [German], certainty: 0.7, cites: [{source: S1, locator: "Die Entstehung der Kontinente und Ozeane"}], how_known: "The book title is German. The lectures were in Germany."}
  occupations: {value: ["meteorologist", "geophysicist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "meteorologist and geophysicist"}], how_known: "Britannica Kids."}

contribution:
  primary_domain: geology
  era_bucket: 20c_early
  fields: {value: ["continental drift", "meteorology", "atmospheric physics"], certainty: 0.7, cites: [{source: S1, locator: "1912"}, {source: S2, locator: "1911"}], how_known: "From the 1911 atmosphere book and the 1912 lectures to the Graz professorship that ends in 1930. The coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "The continental-drift hypothesis, first presented in 1912 and published as Die Entstehung der Kontinente und Ozeane in 1915", year: 1912, kind: theory, lasting: "Britannica Kids says the hypothesis later underpinned part of plate tectonics.", certainty: 0.7, cites: [{source: S1, locator: "1912"}, {source: S1, locator: "1915"}], how_known: "Britannica Kids. The book was not opened. He is a scientist under P30: the lasting work is a theory of the Earth's crust."}
    - {value: "Thermodynamik der Atmosphäre, a textbook of atmospheric thermodynamics", year: 1911, kind: work, lasting: "The Encyclopedia.com entry says the book stayed in print until his brother replaced it in 1935.", certainty: 0.7, cites: [{source: S2, locator: "1911"}], how_known: "The Encyclopedia.com entry. The book was not opened."}
  evidence_of_impact:
    - {value: "Britannica Kids says continental drift, rejected by most geologists by 1930, was resurrected as part of plate tectonics in the 1960s.", kind: "institutional or technological lineage", certainty: 0.7, cites: [{source: S1, locator: "1960s"}], how_known: "Britannica Kids."}
  major_works:
    - {value: "Die Entstehung der Kontinente und Ozeane", year: 1915, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1915"}], how_known: "Britannica Kids. Not opened."}
    - {value: "Thermodynamik der Atmosphäre", year: 1911, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1911"}], how_known: "The Encyclopedia.com entry. Not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The continental-drift hypothesis is lasting original work. Britannica Kids marks the later uptake.", certainty: 0.7, cites: [{source: S1, locator: "continental drift"}], how_known: "Britannica Kids."}

childhood:
  family_religion: {value: "The father was an Evangelical preacher, on the Encyclopedia.com line, and an orphanage director, on Britannica Kids.", certainty: 0.5, cites: [{source: S2, locator: "Evangelical preacher"}, {source: S1, locator: "orphanage director"}], how_known: "The two pages name different offices of the father. Childhood, not the adult code."}
  family_religious_practice: {value: UNKNOWN, how_known: "The pages read do not describe household practice."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Berlin is the birthplace. The household is not described beyond the father's office."}
  schooling:
    - {value: "University of Berlin, Heidelberg, and Innsbruck. Ph.D. in astronomy, University of Berlin, 1905.", stage: university, years: "to 1905", certainty: 0.7, cites: [{source: S1, locator: "1905"}, {source: S2, locator: "1905"}], how_known: "Both sources give 1905. A NASA page seen in search gave 1904 and was not used."}
  early_mathematics: {value: UNKNOWN, how_known: "The university mathematics is adulthood. Nothing earlier is dated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "Berlin"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1912-1930", certainty: 0.7, cites: [{source: S1, locator: "1912"}, {source: S1, locator: "1930"}], how_known: "From the 1912 lectures to his death in 1930. The 1911 textbook is listed, and the span used starts at the drift lectures the article dates. The start might be 1911 if the textbook is taken as the first lasting work. The 1912 year is the one used."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The life pages do not say how science stands to religion. A letter quoted by Krause and Thiede, in which he calls the expedition's work a Heiligtum and his Expeditionsreligion, was seen in a search extract and was not used: it is about the work, and the letter was not opened."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The diary entries read use God in two idioms. They do not confess a church and do not deny God. The NDB label evangelisch is not his sentence."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The NDB label and the father's office. Neither is his adult sentence. Not scored."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "In the Danmark diary he writes Ach du lieber Gott, and he answers Koch with det maa Herren vede, which the translators gloss as only God knows. Those are idioms. They do not say where God is, or that there is no God.", note: "The diary idioms are the evidence, and they are not a locus."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "continental drift"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the drift theory is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the drift theory is read as an exceptionless account of the crust, B is 4. The article does not say that, and the book was not opened.", cites: [{source: S1, locator: "1915"}]}], rationale: "Leans LIO, from the work alone: the continents move by a geophysical process. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements:
    - text: "Ach du lieber Gott!"
      cites: [{source: S4, locator: "NL001-004_083"}]
      context: "Diary of the Danmark expedition, comparing Drygalski's men with his Danish companions. Kehrt's transcription."
      axes: [A_locus]
      kind: "notebook or diary"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "An idiom of dismay. It does not place God."
    - text: "det maa Herren vede"
      cites: [{source: S4, locator: "NL001-007_024"}]
      context: "Diary entry. Koch asked how Wegener's life would turn out. The translators gloss the Danish as Das weiss nur Gott."
      axes: [A_locus]
      kind: "notebook or diary"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "An idiom. It does not place God."
  changes_over_life: []
  coder_notes: "Coder's call: A moves from unknown to below the bar. The diary idioms do not place or deny God. B is 3 at 0.5 from the work. He would not plot. The 1915 book and the Expeditionsreligion letter were not opened."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond Berlin."}
  religious_heritage_by_birth: {value: "The father was an Evangelical preacher, on one page.", certainty: 0.5, cites: [{source: S2, locator: "Evangelical preacher"}], how_known: "Encyclopedia.com. Context only. Britannica Kids calls the father an orphanage director."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1912-1930", certainty: 0.7, cites: [{source: S1, locator: "1912"}, {source: S1, locator: "1930"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.7, cites: [{source: S1, locator: "1880"}, {source: S1, locator: "1912"}], how_known: "1912 minus 1880, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work, which is not an LIO-type view. No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored B is an inference. A is unknown.", certainty: 0.7, cites: [{source: S1, locator: "1912"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is a geophysical theory of moving continents.", certainty: 0.7, cites: [{source: S1, locator: "continental drift"}], how_known: "Britannica Kids. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1905"}], how_known: "The doctorate is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A geophysical theory with the locus unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The father's office is heritage. It is not the adult code."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The NDB extract lists him as evangelisch. That is a biographical label. No sentence of his naming an affiliation was read."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation of his own to compare."

institutions:
  - {value: "University of Berlin", role: "Ph.D. in astronomy, 1905", kind: university, years: "to 1905", certainty: 0.7, cites: [{source: S1, locator: "1905"}], how_known: "Britannica Kids."}
  - {value: "University of Marburg", role: "lecturer in meteorology", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Marburg"}], how_known: "Britannica Kids. The years are not fully dated on that page."}
  - {value: "University of Graz", role: "professor of meteorology and geophysics, 1924-1930", kind: university, years: "1924-1930", certainty: 0.7, cites: [{source: S1, locator: "1924 to 1930"}], how_known: "Britannica Kids."}
collaborators:
  - {value: "Wladimir Köppen, his mentor and later father-in-law", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Köppen"}], how_known: "Britannica Kids. No roster id was checked for this name in this run."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 239"}], how_known: "The study roster."}
  controversies:
    - {value: "The father's office. Encyclopedia.com says Evangelical preacher. Britannica Kids says orphanage director. The NDB extract names both a teaching post and a preaching post.", certainty: 0.5, cites: [{source: S2, locator: "Evangelical preacher"}, {source: S1, locator: "orphanage director"}], how_known: "Named on family religion. Not used for a score."}
  data_quality_flags:
    - "The death day was not in the sources used. The month is November 1930."
    - "Die Entstehung der Kontinente und Ozeane was not opened."
    - "The letters were not opened. The Expeditionsreligion sentence was not used."
    - "A NASA page seen in search gave the doctorate as 1904. The two sources used give 1905."
  open_questions:
    - "A sentence of his that places God, or that denies God. The diary idioms do not."
    - "Open Die Entstehung der Kontinente und Ozeane for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Kids"
    citation: "Britannica Kids, Scholars. 'Alfred Wegener.' Born 1 November 1880, Berlin. Died November 1930, Greenland. Ph.D. 1905. Lectures 1912. Die Entstehung der Kontinente und Ozeane, 1915. Graz, 1924-1930. https://kids.britannica.com/scholars/article/Alfred-Wegener/76423"
    url: "https://kids.britannica.com/scholars/article/Alfred-Wegener/76423"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. The page fetched does not print a byline. Used for the life and the work."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Encyclopedia.com, from the Dictionary of Scientific Biography"
    citation: "Encyclopedia.com. 'Wegener, Alfred Lothar.' Born Berlin, 1 November 1880. Died West Greenland, November 1930. Ph.D. 1905. Thermodynamik der Atmosphäre, 1911. Papers of 1912. https://www.encyclopedia.com/people/science-and-technology/geology-and-oceanography-biographies/alfred-lothar-wegener"
    url: "https://www.encyclopedia.com/people/science-and-technology/geology-and-oceanography-biographies/alfred-lothar-wegener"
    accessed: 2026-12-26
    reliability_note: "A signed dictionary entry hosted by Encyclopedia.com. Used with Britannica for the life dates, and for the 1911 book. The father is called an Evangelical preacher on this page."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage]
  - id: S4
    type: primary
    kind: "diary or notebook"
    author: "Alfred Wegener"
    citation: "Wegener, Alfred. Tagebücher, Danmark expedition, entries NL001-004_083 and NL001-007_024. Transcribed by Christian Kehrt, translated by Claudia Whiteus, Kerry Jago, and Brenda Black. Environment and Society Portal, 2013. PDF. https://rachelcarsoncenter.ub.lmu.de/rccve/article/download/127/105/161"
    url: "https://rachelcarsoncenter.ub.lmu.de/rccve/article/download/127/105/161"
    accessed: 2026-12-31
    reliability_note: "His diary, in a scholarly transcription and translation. Used for the two God idioms. Not used to score A."
    source_quality: "unofficial web copy"
    used_for: [worldview]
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

# Alfred Wegener

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alfred Wegener was born on 1 November 1880 in Berlin and died in Greenland in November 1930 [S1] [S2]. He presented continental drift in 1912 and published the book in 1915 [S1]. The Danmark diary uses God in two idioms [S4]. A stays below the bar. B is 3 at 0.5 from the theory. He would not plot. The chart image was not redrawn.

## Life and work

Berlin, Greenland expeditions, Marburg, Hamburg, and Graz [S1].

## Contribution and impact

The span used is 1912 to 1930. The coarse band is 20c_early. The drift hypothesis was later taken up in plate tectonics [S1].

## Childhood and education

Berlin, then a doctorate in astronomy in 1905 [S1] [S2]. The father's office is described differently on the two pages.

## Adult working worldview

The diary idioms do not place or deny God [S4]. A stays below the bar. The drift theory supports B 3 at 0.5. He would not plot.

## Heritage (context only)

One page calls the father an Evangelical preacher [S2]. That does not set the adult code.

## Timing

He was 32 in 1912 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is a geophysical theory [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The 1915 book.

## Research log

- 2026-12-31: Read selected Danmark diary entries in Kehrt's transcription. The God phrases are idioms. A moves to below the bar. The Expeditionsreligion letter was not opened.
- 2026-12-26: Read Britannica Kids and the Encyclopedia.com DSB entry. Saw an NDB extract that lists him as evangelisch. Did not open the 1915 book or the letters. A search extract of a letter about Expeditionsreligion was not used.
