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
    - {date: 2026-12-31, by: "Grok Bot", summary: "The Self and Its Brain preface, signed by Popper and Eccles, says Popper may be described as an agnostic. AGNOS at 0.5. A stays below the bar: the sentence does not place God and does not deny God (P20). B stays 3 at 0.5. He would not plot. The 1969 interview is still not used: the English Skeptic text was not opened. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica and the Dictionary of New Zealand Biography. Unended Quest says Spinoza gave him a dislike of theorizing about God, and that he shares a metaphysical faith in regularities. A stays below the bar. B 3 at 0.5 from that faith in regularities, with no no-exception sentence. Would not plot. Draft, not reviewed."}

identity:
  id: popper-karl
  display_name: "Karl Popper"
  roster:
    canonical_name: "Karl Popper"
    rank: 337
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: philosophy of science
    field_bucket: philosophy
  full_name: {value: "Karl Raimund Popper", certainty: 1.0, cites: [{source: S1, locator: "Karl Raimund Popper"}, {source: S2, locator: "Karl Raimund Popper"}], how_known: "Britannica and the Dictionary of New Zealand Biography."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases:
    - {name: "Sir Karl Popper", kind: "title or honorific"}

basics:
  birth:
    date: {value: "1902-07-28", certainty: 1.0, cites: [{source: S1, locator: "July 28, 1902"}, {source: S2, locator: "28 July 1902"}], how_known: "Britannica and the Dictionary of New Zealand Biography."}
    place: {value: "Vienna, Austria", modern_name: "Vienna, Austria", polity_then: "Austria-Hungary", certainty: 1.0, cites: [{source: S1, locator: "Vienna, Austria"}, {source: S2, locator: "Vienna, Austria"}], how_known: "Two sources."}
  death:
    date: {value: "1994-09-17", certainty: 1.0, cites: [{source: S1, locator: "September 17, 1994"}, {source: S2, locator: "17 September 1994"}], how_known: "Two sources."}
    place: {value: "Croydon", certainty: 1.0, cites: [{source: S1, locator: "Croydon, Greater London"}, {source: S2, locator: "Croydon, Surrey"}], how_known: "Britannica says Greater London. The Dictionary says Surrey. Croydon is the place both name."}
  first_lasting_contribution_year: {value: 1934, certainty: 1.0, cites: [{source: S1, locator: "1934"}, {source: S2, locator: "1934"}], how_known: "Both pages date Logik der Forschung to 1934."}
  era_bucket: {value: "1850 to 1949", certainty: 1.0, cites: [{source: S1, locator: "1934"}, {source: S2, locator: "1934"}], how_known: "1934 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Austria"}, {source: S2, locator: "Austria"}], how_known: "Austria is Western Europe."}
  region_of_work: {value: "Oceania", certainty: 0.5, cites: [{source: S2, locator: "Christchurch, New Zealand"}], how_known: "The Open Society was written in New Zealand. The 1934 book was written in Vienna. The span used runs to 1945, and most of the later years are in New Zealand. Held at 0.5 because the first book is Viennese. New Zealand is Oceania."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "He"}], how_known: "The Dictionary uses he."}
  languages_of_work: {value: [German, English], certainty: 0.7, cites: [{source: S1, locator: "Logik der Forschung"}, {source: S1, locator: "The Logic of Scientific Discovery"}], how_known: "The 1934 book is German. The later books named are English."}
  occupations: {value: ["philosopher", "professor"], certainty: 1.0, cites: [{source: S1, locator: "philosopher"}, {source: S2, locator: "Philosopher"}], how_known: "Two sources."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_early
  fields: {value: ["philosophy of science", "political philosophy"], certainty: 0.7, cites: [{source: S1, locator: "philosophy of science"}, {source: S2, locator: "The open society"}], how_known: "The dated window used is 1934 to 1945. Both years are before 1950, so the coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "Logik der Forschung, the falsifiability criterion", year: 1934, kind: work, lasting: "Britannica says his principal contribution rests on the rejection of induction and the falsifiability criterion.", certainty: 1.0, cites: [{source: S1, locator: "1934"}, {source: S2, locator: "1934"}], how_known: "Two sources."}
    - {value: "The Open Society and Its Enemies", year: 1945, kind: work, lasting: "The Dictionary says the book remains influential in political and social thought.", certainty: 0.7, cites: [{source: S2, locator: "1945"}, {source: S1, locator: "1945"}], how_known: "The Dictionary and Britannica. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Knighted in 1965", kind: "honours in lifetime", certainty: 1.0, cites: [{source: S1, locator: "knighted in 1965"}, {source: S2, locator: "knighted in 1965"}], how_known: "Two sources."}
  major_works:
    - {value: "The Logic of Scientific Discovery", year: 1934, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1934"}, {source: S2, locator: "1934"}], how_known: "The German edition is 1934. The English translation is 1959."}
    - {value: "The Open Society and Its Enemies", year: 1945, kind: book, certainty: 1.0, cites: [{source: S1, locator: "1945"}, {source: S2, locator: "1945"}], how_known: "Two sources."}
  honours:
    - {value: "Knighthood", year: 1965, certainty: 1.0, cites: [{source: S1, locator: "1965"}, {source: S2, locator: "1965"}], how_known: "Two sources."}
  definition_fit: {value: "clearly meets", rationale: "Falsifiability and The Open Society are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "principal contribution"}], how_known: "Britannica."}

childhood:
  family_religion: {value: "The Dictionary says he was of Jewish origin, though not a practising Jew.", certainty: 0.7, cites: [{source: S2, locator: "Jewish origin"}], how_known: "The Dictionary. The origin is heritage. The practice sentence is about the emigration years."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Son of Simon Siegmund Carl Popper, a lawyer, and Jenny Schiff.", certainty: 0.7, cites: [{source: S2, locator: "Simon Siegmund Carl Popper"}], how_known: "The Dictionary."}
  household_circumstances: {value: UNKNOWN, how_known: "The Dictionary does not describe the household means."}
  schooling:
    - {value: "University of Vienna, Ph.D., 1928. He also studied mathematics, physics, and psychology.", stage: university, years: "to 1928", certainty: 1.0, cites: [{source: S1, locator: "University of Vienna"}, {source: S2, locator: "PhD in 1928"}], how_known: "Britannica and the Dictionary."}
  early_mathematics: {value: UNKNOWN, how_known: "The Dictionary says he taught himself mathematics. The level before 18 is not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading:
    - {value: "Spinoza's Ethics, which he says gave him a dislike of theorizing about God.", certainty: 0.5, cites: [{source: S3, locator: "theorizing about God"}], how_known: "Unended Quest. The age is not pinned to childhood in the sentence read. Held at 0.5."}
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1934-1945", certainty: 1.0, cites: [{source: S1, locator: "1934"}, {source: S2, locator: "1945"}], how_known: "From Logik der Forschung to The Open Society."}
  nominal_affiliations:
    - {value: "Of Jewish origin, though not a practising Jew.", certainty: 0.7, cites: [{source: S2, locator: "not a practising Jew"}], how_known: "The Dictionary. Membership is not the code."}
  self_described_science_religion_relation: {value: "In Unended Quest he says scientists had to demarcate their work from theology and metaphysics. He does not state a science-and-religion settlement beyond that.", certainty: 0.5, cites: [{source: S3, locator: "theology and metaphysics"}], how_known: "Unended Quest, read in a web PDF."}
  primary_system: {value: AGNOS, basis: written_profession, certainty: 0.5, cites: [{source: S5, locator: "may be described as an agnostic"}], how_known: "The 1977 preface, signed by both authors, says Popper may be described as an agnostic. Certainty 0.5 because the wording is 'may be described', and the text was read in a publisher preview, not the printed book.", alternatives: [{value: BELOW_THRESHOLD, note: "If 'may be described' is the co-author's label and not his own, the code stays below the bar. The preface is signed by Popper and Eccles.", cites: [{source: S5, locator: "Karl R. Popper"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: AGNOS, reason: "The dislike of theorizing about God. Against: he does not say he suspends judgment on whether God exists, in the pages used."}
    - {code: ATHE, reason: "Against: he does not deny God in Unended Quest."}
    - {code: JUDA, reason: "Jewish origin. The Dictionary says he was not a practising Jew."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The autobiography refuses to theorize about God. The 1977 preface says he may be described as an agnostic. Neither sentence places a God or denies one. P20: an unsettled locus stays below the bar. The 1969 interview was not used, because the English Skeptic text was not opened.", note: "The agnostic sentence does not score A."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, support: single, cites: [{source: S3, locator: "regularities in our world"}], how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the lasting works are philosophy. In Unended Quest he says a realist argument expresses the metaphysical faith in the existence of regularities in our world, a faith which he shares. He does not say the regularities have no exceptions, so not 4. Certainty 0.5 because the sentence is a faith he shares, inside a discussion of realism, and the web PDF was not compared with a printed page. Alternative 4 if a shared faith in regularities is exceptionless. Alternative BELOW_THRESHOLD if the sentence only reports a faith he once confessed.", alternatives: [{value: 4, note: "If the faith in regularities rules out exceptions, B is 4. He does not say that.", cites: [{source: S3, locator: "faith which I share"}]}, {value: BELOW_THRESHOLD, note: "If the sentence only reports an earlier confession of faith, B stays below the bar. He says he shares the faith.", cites: [{source: S3, locator: "a faith which I share"}]}], rationale: "Leans LIO, on nature: he shares a faith in regularities in the world. Not B 4, because he does not rule exceptions out."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored."}
    D_authority: {value: UNKNOWN, how_known: "He ranks testability as the mark of empirical science. He does not rank revelation against observation in the pages used."}
    E_scope: {value: UNKNOWN, how_known: "The regularities sentence does not say whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements:
    - text: "It gave me a lifetime's dislike of theorizing about God. (Theology, I still think, is due to lack of faith.)"
      cites: [{source: S3, locator: "theorizing about God"}]
      date: "1974"
      context: "Unended Quest, the schoolboy reading of Spinoza."
      axes: [A_locus]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "A web PDF of the Routledge text. The printed page was not compared."
    - text: "the metaphysical faith in the existence of regularities in our world (a faith which I share, and without which practical action is hardly conceivable)"
      cites: [{source: S3, locator: "regularities in our world"}]
      date: "1974"
      context: "Unended Quest, the section on metaphysical research programmes. He is quoting an earlier realist argument and saying he shares the faith."
      axes: [B_cause]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "A web PDF. The printed page was not compared."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The autobiography refuses to theorize about God and does not deny God. B is 3 at 0.5 from the shared faith in regularities. He would not plot. The 1969 interview was not used."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Jewish origin.", certainty: 0.7, cites: [{source: S2, locator: "Jewish origin"}], how_known: "The Dictionary. Context only."}
  religious_heritage_by_birth: {value: "Jewish origin.", certainty: 0.7, cites: [{source: S2, locator: "Jewish origin"}], how_known: "The Dictionary. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1934-1945", certainty: 1.0, cites: [{source: S1, locator: "1934"}, {source: S2, locator: "1945"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 1.0, cites: [{source: S1, locator: "1902"}, {source: S1, locator: "1934"}], how_known: "1934 minus 1902 (P30)."}
  first_evidence_of_lio_type_views: {value: "1974, Unended Quest: a shared faith in regularities in the world.", year: 1974, certainty: 0.5, cites: [{source: S3, locator: "regularities in our world"}], how_known: "The autobiography is after the span. No change of view is documented, so it counts (P31). Certainty 0.5 because earlier works were not read for this sentence."}
  lio_views_relative_to_major_work: {value: "after major work", certainty: 0.5, cites: [{source: S3, locator: "1974"}], how_known: "Unended Quest is 1974. The span ends in 1945."}
  worldview_during_major_work: {value: "The 1974 autobiography is after the span. No change of view is documented, so the regularities sentence counts for the span (P31), at 0.5.", certainty: 0.5, cites: [{source: S3, locator: "regularities in our world"}], how_known: "Logik der Forschung was not opened for a sentence on God or on exceptions."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is philosophy of science in prose.", certainty: 0.7, cites: [{source: S1, locator: "falsifiability"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S2, locator: "University of Vienna"}], how_known: "Lane B only."}
  circle_present: {value: "no", rationale: "He does not identify God with the world.", certainty: 0.7, cites: [{source: S3, locator: "theorizing about God"}], how_known: "Unended Quest. Lane B only."}
  reading: "Lane B, as belief, not a finding. A faith in regularities, with no scored locus, is not the mid-basin shape."
  notes: "The autobiography is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The Dictionary says he was of Jewish origin and not a practising Jew. Unended Quest refuses to theorize about God. No adult affiliation was stated in the pages used."
  conformity_pressure:
    level: unknown
    evidence: "The Dictionary documents anti-Semitic pressure around the emigration. It does not document a sanction for religious dissent as such."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions:
  - {value: "Canterbury University College, Christchurch", role: lecturer, years: "1937-1945", kind: university, certainty: 1.0, cites: [{source: S1, locator: "1937–45"}, {source: S2, locator: "1937"}], how_known: "Britannica and the Dictionary."}
  - {value: "London School of Economics", role: "reader, then professor", years: "1945-1969", kind: university, certainty: 1.0, cites: [{source: S1, locator: "London School of Economics"}, {source: S2, locator: "1949"}], how_known: "Britannica and the Dictionary. The professorship is from 1949."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 337"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Britannica says he died in Croydon, Greater London. The Dictionary says Croydon, Surrey."
    - "Unended Quest was read in a web PDF. The printed page was not compared."
    - "The 1969 Zerin interview was seen only in a Persian retranslation and was not used."
  open_questions:
    - "The English text of the 1969 interview, if it says he does not know whether God exists. That could move A and the code."
    - "A sentence that says the regularities have no exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Editors"
    citation: "Britannica Editors. 'Karl Popper.' Encyclopaedia Britannica. Last updated 3 December 2026. Born 28 July 1902, Vienna. Died 17 September 1994, Croydon. Logik der Forschung, 1934. The Open Society, 1945. Knighted 1965. https://www.britannica.com/biography/Karl-Popper"
    url: "https://www.britannica.com/biography/Karl-Popper"
    accessed: 2026-12-26
    reliability_note: "The Britannica article. The Top Questions box was not used."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Peter Munz"
    citation: "Munz, Peter. 'Popper, Karl Raimund.' Dictionary of New Zealand Biography, 1998. Te Ara. Born 28 July 1902, Vienna. Ph.D. 1928. Canterbury from 1937. Died 17 September 1994, Croydon. Jewish origin, not a practising Jew. https://teara.govt.nz/en/biographies/4p18/popper-karl-raimund"
    url: "https://teara.govt.nz/en/biographies/4p18/popper-karl-raimund"
    accessed: 2026-12-26
    reliability_note: "A signed Dictionary of New Zealand Biography entry."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, religion_conformity]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Karl Popper"
    year: 1974
    citation: "Popper, Karl. Unended Quest: An Intellectual Autobiography. Web PDF of the Routledge text. 'a lifetime's dislike of theorizing about God.' 'the metaphysical faith in the existence of regularities in our world (a faith which I share).' https://www.psicopolis.com/filosofia/Popper,%20Karl/zpopperpdf/Popper,%20Karl%20-%20Unended%20Quest%20(Routledge,%202002).pdf"
    url: "https://www.psicopolis.com/filosofia/Popper,%20Karl/zpopperpdf/Popper,%20Karl%20-%20Unended%20Quest%20(Routledge,%202002).pdf"
    accessed: 2026-12-26
    reliability_note: "An unofficial web PDF of the autobiography. The printed page was not compared."
    source_quality: "unofficial web copy"
    used_for: [childhood, worldview, timing]
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "Karl Popper and John Eccles"
    year: 1977
    citation: "Popper, Karl R., and John C. Eccles. The Self and Its Brain. Preface, publisher preview. 'the other (Popper) may be described as an agnostic.' Signed Karl R. Popper and John C. Eccles. https://api.pageplace.de/preview/DT0400.9781135973544_A23812712/preview-9781135973544_A23812712.pdf"
    url: "https://api.pageplace.de/preview/DT0400.9781135973544_A23812712/preview-9781135973544_A23812712.pdf"
    accessed: 2026-12-31
    reliability_note: "A publisher preview of the preface. The printed book was not compared. The sentence is in the joint preface."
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

# Karl Popper

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Karl Raimund Popper was born on 28 July 1902 in Vienna and died on 17 September 1994 in Croydon [S1] [S2]. He wrote Logik der Forschung and The Open Society and Its Enemies [S1] [S2]. In Unended Quest he says he shares a faith in regularities in the world, and that he dislikes theorizing about God [S3]. A stays below the bar. B is 3 at 0.5. He would not plot. The chart image was not redrawn.

## Life and work

Vienna, Christchurch, and the London School of Economics [S1] [S2]. He died in Croydon [S1].

## Contribution and impact

The span used is 1934 to 1945. The coarse band is 20c_early.

## Childhood and education

Vienna, then the University of Vienna [S1] [S2].

## Adult working worldview

He refuses to theorize about God [S3]. A stays below the bar. He shares a faith in regularities [S3]. B is 3 at 0.5. He would not plot.

## Heritage (context only)

Jewish origin [S2]. Context only.

## Timing

He was 32 in 1934 [S1].

## Lane B notes (labeled belief model)

The work is philosophy in prose [S1]. No circle was scored. Belief, not a finding.

## Open questions

The English text of the 1969 interview. A no-exception sentence.

## Research log

- 2026-12-31: Read the Self and Its Brain preface in a publisher preview. AGNOS at 0.5. A stays below the bar. He would not plot. The chart image was not redrawn.
- 2026-12-26: Read Britannica, the Dictionary of New Zealand Biography, and Unended Quest in a web PDF. A stays below the bar. B is 3 at 0.5. The chart image was not redrawn.
