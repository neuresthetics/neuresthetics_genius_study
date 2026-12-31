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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Thomas Howard's Cambridge chapter, which quotes a letter to Friedrich von Preen of 7 July 1878: he studied theology and then found he did not have the faith required for the pulpit, and transferred to history. The letter was not opened. Lack of pulpit faith is not a place for God and not a denial of God. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. A BELOW_THRESHOLD: Britannica says he abandoned the explicit profession of Christian faith and avoided clarifying his religious position. That is the article's account, not a sentence of his. B UNKNOWN. Would not plot. Draft, not reviewed."}

identity:
  id: burckhardt-jacob
  display_name: "Jacob Burckhardt"
  roster:
    canonical_name: "Jacob Burckhardt"
    rank: 832
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Jacob Christopher Burckhardt", certainty: 0.7, cites: [{source: S1, locator: "Jacob Christopher Burckhardt"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: "Jakob Christoph Burckhardt", certainty: 0.7, cites: [{source: S1, locator: "Jakob Christoph"}], how_known: "The article gives the German spelling."}
  aliases:
    - {name: "Jakob Burckhardt", kind: other, cites: [{source: S1, locator: "Jakob Christoph"}]}

basics:
  birth:
    date: {value: "1818-05-25", certainty: 0.7, cites: [{source: S1, locator: "born May 25, 1818"}], how_known: "The Britannica article. One source."}
    place: {value: "Basel, Switzerland", modern_name: "Basel, Switzerland", polity_then: "Basel", certainty: 0.7, cites: [{source: S1, locator: "Basel, Switzerland"}], how_known: "The Britannica article. One source."}
  death:
    date: {value: "1897-08-08", certainty: 0.7, cites: [{source: S1, locator: "died August 8, 1897"}], how_known: "The Britannica article. One source."}
    place: {value: "Basel", modern_name: "Basel, Switzerland", certainty: 0.7, cites: [{source: S1, locator: "Basel"}], how_known: "The Britannica article. One source."}
  first_lasting_contribution_year: {value: 1853, certainty: 0.7, cites: [{source: S1, locator: "1853"}], how_known: "Die Zeit Konstantins des Grossen, 1853. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1853"}], how_known: "1853 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Switzerland"}], how_known: "Switzerland is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Basel"}], how_known: "Basel and Zurich. Switzerland is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "his"}], how_known: "The article uses his."}
  languages_of_work: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "Die Kultur der Renaissance"}], how_known: "The books named are in German. Held at 0.5 because the page does not name the language."}
  occupations: {value: ["historian", "art historian"], certainty: 0.7, cites: [{source: S1, locator: "historians of art and culture"}], how_known: "The Britannica article."}

contribution:
  primary_domain: history
  era_bucket: 19c
  fields: {value: ["cultural history", "Renaissance", "art history"], certainty: 0.7, cites: [{source: S1, locator: "1853"}, {source: S1, locator: "1860"}], how_known: "From The Age of Constantine to The Civilization of the Renaissance. The window sits in the 19th century."}
  lasting_original_contributions:
    - {value: "Die Zeit Konstantins des Grossen, a picture of a transitional age", year: 1853, kind: work, lasting: "Britannica says he presented a picture of a transitional age teeming with religious and cultural activity.", certainty: 0.7, cites: [{source: S1, locator: "1853"}], how_known: "The Britannica article. The book was not opened."}
    - {value: "Die Kultur der Renaissance in Italien, a model for cultural history", year: 1860, kind: work, lasting: "Britannica says the book became a model for the treatment of cultural history in general.", certainty: 0.7, cites: [{source: S1, locator: "1860"}], how_known: "The Britannica article. The book was not opened."}
  evidence_of_impact:
    - {value: "Britannica says the Renaissance book became a model for cultural history in general.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "model"}], how_known: "The Britannica article."}
  major_works:
    - {value: "Die Zeit Konstantins des Grossen", year: 1853, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1853"}], how_known: "The Britannica article."}
    - {value: "Der Cicerone", year: 1855, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1855"}], how_known: "The Britannica article."}
    - {value: "Die Kultur der Renaissance in Italien", year: 1860, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1860"}], how_known: "The Britannica article."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Renaissance book is lasting original work in cultural history.", certainty: 0.7, cites: [{source: S1, locator: "major source of his fame"}], how_known: "The Britannica article."}

childhood:
  family_religion: {value: "Britannica says he was the son of a Protestant clergyman.", certainty: 0.7, cites: [{source: S1, locator: "Protestant clergyman"}], how_known: "The Britannica article. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated beyond the father's office."}
  parents_and_household:
    - {value: "The son of a Protestant clergyman, in a Basel family of merchants, professors, and pastors.", certainty: 0.7, cites: [{source: S1, locator: "Protestant clergyman"}], how_known: "The Britannica article."}
  household_circumstances: {value: "A respected Basel family.", certainty: 0.7, cites: [{source: S1, locator: "most respected"}], how_known: "The Britannica article."}
  schooling:
    - {value: "Basel grammar school.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "grammar school"}], how_known: "The Britannica article."}
    - {value: "University of Basel, then theology, then the University of Berlin, 1839-1843.", stage: university, years: "1839-1843", certainty: 0.7, cites: [{source: S1, locator: "1839 to 1843"}], how_known: "The Britannica article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1853-1860", certainty: 0.7, cites: [{source: S1, locator: "1853"}, {source: S1, locator: "1860"}], how_known: "From The Age of Constantine to the Renaissance book. Later lectures continued, and the listed books used here end in 1860."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The article does not quote a sentence of his on how history stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Britannica says he abandoned the explicit profession of Christian faith, and that he avoided clarifying his religious position, which the article describes as a kind of pantheism. That is the article's reconstruction. No sentence of his was opened. The code stays below the bar.", note: "The pantheism line is the biographer's."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The childhood faith. Britannica says he abandoned the explicit profession. Not scored."}
    - {code: PANT, reason: "The article's description. Not his sentence. Not scored."}
    - {code: ATHE, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "Britannica says he abandoned the explicit profession of Christian faith and avoided clarifying his religious position. Howard quotes a letter of 7 July 1878 in which he says he did not have the faith required for the pulpit (S3). That is not a place for God and not a denial of God. The letter was not opened. The evidence stays below the bar.", note: "The article's pantheism line, and Howard's quotation of the Preen letter, were the passages checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is a historian, not a scientist under P30. No sentence of his on whether events have exceptions was read. The Renaissance book was not opened."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. He would not plot."}
  statements:
    - text: "Once upon a time I studied theology … with the greatest interest, and then found I did not have the faith required for the pulpit, and thereupon transferred over to history."
      cites: [{source: S3, locator: "Letter to Friedrich von Preen, 7 July 1878"}]
      date: "1878-07-07"
      context: "Quoted by Thomas Howard as the letter to Friedrich von Preen. After the 1853-1860 span. No change of view inside the span is documented from this quotation. The letter edition was not opened."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "secondary quotation"
      verified_on: 2026-12-31
      note: "Secondary quotation. Lack of faith for the pulpit does not place God or deny God."
  changes_over_life:
    - {value: "Britannica says that after a prolonged crisis he abandoned divinity, together with the explicit profession of Christian faith.", certainty: 0.7, cites: [{source: S1, locator: "prolonged crisis"}], how_known: "The Britannica article. The crisis is placed before the Berlin years."}
  coder_notes: "Coder's call: A stays below the bar. The pantheism line is the article's. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "A Basel family is stated. No further label was read."}
  religious_heritage_by_birth: {value: "Son of a Protestant clergyman.", certainty: 0.7, cites: [{source: S1, locator: "Protestant clergyman"}], how_known: "The Britannica article. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1853-1860", certainty: 0.7, cites: [{source: S1, locator: "1853"}, {source: S1, locator: "1860"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 35, certainty: 0.7, cites: [{source: S1, locator: "1818"}, {source: S1, locator: "1853"}], how_known: "1853 minus 1818."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. B is unknown.", certainty: 0.7, cites: [{source: S1, locator: "the article"}], how_known: "The page read."}
  worldview_during_major_work: {value: "Britannica says he avoided clarifying his religious position. No sentence of his was opened.", certainty: 0.7, cites: [{source: S1, locator: "avoid clarification"}], how_known: "The Britannica article."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is cultural history.", certainty: 0.7, cites: [{source: S1, locator: "cultural history"}], how_known: "The Britannica article. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "The article's pantheism line is not a sentence of his that identifies a God with the world.", certainty: 0.5, cites: [{source: S1, locator: "pantheism"}], how_known: "The Britannica article. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Renaissance book is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "Britannica says he abandoned the explicit profession of Christian faith and avoided clarifying his religious position."
  conformity_pressure:
    level: unknown
    evidence: "The article does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "University of Berlin", role: "student", kind: university, years: "1839-1843", certainty: 0.7, cites: [{source: S1, locator: "University of Berlin"}], how_known: "The Britannica article."}
  - {value: "University of Basel", role: "professor of history", kind: university, years: "from 1858", certainty: 0.7, cites: [{source: S1, locator: "1858"}], how_known: "The Britannica article."}
collaborators:
  - {value: "Leopold von Ranke, teacher at Berlin", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Leopold von Ranke"}], how_known: "The Britannica article. No roster id was checked."}
  - {value: "Franz Kugler, teacher of art history", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Franz Kugler"}], how_known: "The Britannica article. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 832"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Britannica Kids scholars article."
    - "The Preen letter was seen only in Howard's quotation."
    - "The Renaissance book was not opened."
  open_questions:
    - "A letter of his on religion, opened. That could score A."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Peter G. Bietenholz"
    citation: "Bietenholz, Peter G. 'Jacob Burckhardt.' Britannica Kids, Scholars. Born 25 May 1818, Basel. Died 8 August 1897, Basel. Die Kultur der Renaissance in Italien, 1860. https://kids.britannica.com/scholars/article/Jacob-Burckhardt/18121"
    url: "https://kids.britannica.com/scholars/article/Jacob-Burckhardt/18121"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. Used for the life and the work. The pantheism line is the article's and was not scored."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, timing, institutions, collaborators]
  - id: S2
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S3
    type: secondary
    kind: "book chapter"
    author: "Thomas Albert Howard"
    year: 1999
    citation: "Howard, Thomas Albert. 'Basel, Burckhardt, and de Wette.' Religion and the Rise of Historicism. Cambridge University Press, 1999, pp. 110-136. Cambridge Core page quoting the letter to Friedrich von Preen, 7 July 1878. https://doi.org/10.1017/cbo9780511528866.005"
    url: "https://doi.org/10.1017/cbo9780511528866.005"
    accessed: 2026-12-31
    reliability_note: "Cambridge chapter page. The opening quotation of the Preen letter was read. The letter edition was not opened. Used as a secondary quotation."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
---

# Jacob Burckhardt

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Jacob Burckhardt was born on 25 May 1818 in Basel and died on 8 August 1897 in Basel [S1]. Die Kultur der Renaissance in Italien appeared in 1860 [S1]. Britannica says he abandoned the explicit profession of Christian faith and avoided clarifying his religious position [S1]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Basel, Berlin, Zurich, and Basel again [S1].

## Contribution and impact

The span used is 1853-1860. The coarse band is 19c.

## Childhood and education

A Protestant clerical family, Basel, and Berlin [S1].

## Adult working worldview

Howard quotes a letter of 1878 in which he says he did not have the faith required for the pulpit [S3]. That does not place God. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

The father was a Protestant clergyman [S1]. Context only.

## Timing

The age at the first lasting work is 35. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is cultural history [S1]. No circle was scored. Belief, not a finding.

## Open questions

A letter of his on religion.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article. The letters were not opened.
- 2026-12-31: Read Howard's quotation of the 1878 letter to Preen. Pulpit faith is refused. A stays below the bar.
