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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the miracle pages of A Secular Age in an archive text. He sets Hume's argument beside a reading through the eyes of St François de Sales, and he says it is not obvious what is natural law and what is a breach. He does not adopt either reading as his own rule for events. B stays unknown. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from The Canadian Encyclopedia and the Gifford Lectures page. The 1996 Marianist lecture speaks of the transcendent beyond life, of God, and of opening ourselves to God. CHRIST at 0.7. A 1 at 0.7. B stays unknown: the lecture does not say whether events have exceptions, and the miracle pages in A Secular Age report Hume and Deism. Would not plot. Draft, not reviewed."}

identity:
  id: taylor-charles
  display_name: "Charles Taylor"
  roster:
    canonical_name: "Charles Taylor"
    rank: 556
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Charles Margrave Taylor", certainty: 1.0, cites: [{source: S1, locator: "Charles Margrave Taylor"}, {source: S2, locator: "Charles Margrave Taylor"}], how_known: "The Canadian Encyclopedia and the Gifford Lectures page."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1931-11-05", certainty: 1.0, cites: [{source: S1, locator: "5 November 1931"}, {source: S2, locator: "5 November 1931"}], how_known: "The Canadian Encyclopedia and the Gifford Lectures page."}
    place: {value: "Montreal, Quebec", modern_name: "Montreal, Canada", polity_then: "Canada", certainty: 1.0, cites: [{source: S1, locator: "Montreal, Quebec"}, {source: S2, locator: "Montreal, Quebec"}], how_known: "Two pages."}
  death:
    date: {value: UNKNOWN, how_known: "The Canadian Encyclopedia, last edited 2019, and the Gifford page treat him as living. No death date was in the pages read."}
    place: {value: UNKNOWN, how_known: "No death place was in the pages read."}
  first_lasting_contribution_year: {value: 1964, certainty: 0.7, cites: [{source: S2, locator: "published in 1964"}, {source: S1, locator: "1964"}], how_known: "The Gifford page says the dissertation was published in 1964 as The Explanation of Behavior. The Canadian Encyclopedia uses the same year and the spelling Behaviour."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S2, locator: "1964"}], how_known: "1964 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "Montreal"}, {source: S2, locator: "Montreal"}], how_known: "Canada is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "McGill University"}], how_known: "McGill, with Oxford posts. Canada is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The Canadian Encyclopedia uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Sources of the Self"}], how_known: "The books named are in English. A French text was not opened."}
  occupations: {value: ["philosopher", "professor"], certainty: 1.0, cites: [{source: S1, locator: "philosopher"}, {source: S2, locator: "Professor Emeritus of Philosophy"}], how_known: "The Canadian Encyclopedia and the Gifford page."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["moral philosophy", "political philosophy"], certainty: 0.7, cites: [{source: S1, locator: "Sources of the Self"}, {source: S1, locator: "political theorist"}], how_known: "The Canadian Encyclopedia. The dated window used is 1964 to 2007. Most of those years are before 2000, so the coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The Explanation of Behaviour, a critique of behaviourism", year: 1964, kind: work, lasting: "The Gifford page says it offers a critique of psychological behaviourism. The Canadian Encyclopedia says explanations of action must include purpose.", certainty: 1.0, cites: [{source: S1, locator: "1964"}, {source: S2, locator: "1964"}], how_known: "Two pages. The spelling differs."}
    - {value: "Sources of the Self", year: 1989, kind: work, lasting: "The Canadian Encyclopedia says the book drew an audience beyond fellow philosophers.", certainty: 0.7, cites: [{source: S1, locator: "1989"}], how_known: "The Canadian Encyclopedia."}
    - {value: "A Secular Age", year: 2007, kind: work, lasting: "The Gifford page lists it as the third volume from the 1998-1999 lectures.", certainty: 0.7, cites: [{source: S2, locator: "A Secular Age (2007)"}], how_known: "The Gifford Lectures page. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Templeton Prize, 2007", kind: "honours in lifetime", certainty: 1.0, cites: [{source: S1, locator: "2007"}, {source: S4, locator: "2007 Templeton Prize"}], how_known: "The Canadian Encyclopedia and the Templeton press release."}
  major_works:
    - {value: "Sources of the Self", year: 1989, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1989"}], how_known: "The Canadian Encyclopedia."}
    - {value: "A Secular Age", year: 2007, kind: book, certainty: 0.7, cites: [{source: S2, locator: "2007"}], how_known: "The Gifford page."}
    - {value: "A Catholic Modernity?", year: 1996, kind: other, certainty: 0.7, cites: [{source: S3, locator: "January 25, 1996"}], how_known: "The Dayton lecture text. The Gifford page dates a book of that title to 1999."}
  honours:
    - {value: "Templeton Prize", year: 2007, certainty: 1.0, cites: [{source: S1, locator: "Templeton Prize"}, {source: S4, locator: "2007"}], how_known: "Two pages."}
    - {value: "Kyoto Prize", year: 2008, certainty: 0.7, cites: [{source: S2, locator: "2008"}], how_known: "The Gifford page. One source."}
  definition_fit: {value: "clearly meets", rationale: "The Explanation of Behaviour, Sources of the Self, and A Secular Age are lasting original work. The Templeton Prize marks later recognition.", certainty: 0.7, cites: [{source: S1, locator: "internationally celebrated"}], how_known: "The Canadian Encyclopedia."}

childhood:
  family_religion: {value: "The Canadian Encyclopedia says the children were brought up Catholic. The father was an anglophone Protestant, and the mother a francophone Roman Catholic.", certainty: 0.7, cites: [{source: S1, locator: "brought up Catholic"}], how_known: "The Canadian Encyclopedia. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "The upbringing is stated. The practice is not described."}
  parents_and_household:
    - {value: "Father Walter Margrave Taylor, a steel magnate. Mother Simone Marguerite Beaubien, a dressmaker. The youngest of three children.", certainty: 0.7, cites: [{source: S1, locator: "Walter Margrave Taylor"}], how_known: "The Canadian Encyclopedia."}
  household_circumstances: {value: "A bilingual household in Outremont, Montreal.", certainty: 0.7, cites: [{source: S1, locator: "Outremont"}], how_known: "The Canadian Encyclopedia."}
  schooling:
    - {value: "Selwyn House, then Trinity College School in Port Hope, Ontario.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "Selwyn House"}], how_known: "The Canadian Encyclopedia."}
    - {value: "McGill University, BA in History, 1952. Oxford, Balliol, PPE, 1955. DPhil, 1961.", stage: university, years: "to 1961", certainty: 1.0, cites: [{source: S1, locator: "1952"}, {source: S2, locator: "DPhil (1961)"}], how_known: "The Canadian Encyclopedia and the Gifford page."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [French, English], certainty: 0.7, cites: [{source: S1, locator: "bilingual household"}], how_known: "The Canadian Encyclopedia."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1964-2007", certainty: 0.7, cites: [{source: S2, locator: "1964"}, {source: S2, locator: "2007"}], how_known: "From The Explanation of Behaviour to A Secular Age."}
  nominal_affiliations:
    - {value: "The 1996 lecture speaks of us who are Christians, of the Catholic Church, and of opening ourselves to God.", certainty: 0.7, cites: [{source: S3, locator: "we who are Christians"}], how_known: "The Dayton lecture text. Membership is not the code; the lecture is also the profession."}
  self_described_science_religion_relation: {value: "In the 2007 Templeton remarks, as printed by the prize, he said the divorce of natural science and religion has been damaging to both. The lecture says people interpret science and religion as at loggerheads often because of a moral incompatibility.", certainty: 0.5, cites: [{source: S4, locator: "divorce of natural science and religion"}, {source: S3, locator: "science and religion"}], how_known: "The Templeton sentence is a press-release quotation of remarks. The lecture sentence is his. Held at 0.5 because the Templeton page is a report of remarks."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "we who are Christians"}, {source: S3, locator: "open ourselves to God"}], how_known: "A published lecture text, read in the Dayton eCommons PDF, so not 1.0: the scan has OCR faults. He speaks as a Christian and a Catholic, of Incarnation, and of opening ourselves to God. Not CLASS_THEISM: he does not argue from the world to God in the pages read. Not CLTHEI: he does not state miracles as the working account.", alternatives: [{value: CLASS_THEISM, note: "If the transcendent beyond life is a philosophical theism and the church is only the setting, the code is CLASS_THEISM. The lecture keeps Incarnation and the Catholic Church in the same account.", cites: [{source: S3, locator: "Catholic Church"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "He speaks as a Christian and a Catholic, of Incarnation, and of opening ourselves to God."}
    - {code: CLASS_THEISM, reason: "Against: the lecture does not argue to God from the world by reason."}
    - {code: CLTHEI, reason: "Against: the lecture does not state an interventionist miracle account."}
    - {code: ATHE, reason: "Against: he says exclusive humanism wipes out the transcendent, and he does not take that side."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.7, support: single, cites: [{source: S3, locator: "transcendent beyond life"}, {source: S3, locator: "open ourselves to God"}], how_known: "The Dayton lecture text. He speaks of the transcendent beyond life, of the humanity that God created, and of opening ourselves to God. Incarnation is the weaving of God's life into human lives. He does not say God is outside the world, and he does not identify God with the world. Certainty 0.7 because the PDF is a scan with OCR faults. Alternative 0 if the transcendent beyond life is the full outside pole. Alternative 2 if Incarnation places God in the world as the locus.", alternatives: [{value: 0, note: "If the transcendent beyond life is a person outside the world, A is 0. The lecture does not say outside.", cites: [{source: S3, locator: "beyond life"}]}, {value: 2, note: "If the weaving of God's life into human lives is the locus, A is 2. He still speaks of the transcendent beyond life.", cites: [{source: S3, locator: "weaving of God's life"}]}], rationale: "Leans to a transcendent person. The transcendent is beyond life, and God created humanity. Not A 0: he does not say outside. Not A 3 or 4: he does not identify God with the world, and he does not deny God."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the listed lasting work is philosophy. The 1996 lecture does not say whether events have exceptions. A Secular Age was opened in an archive text. The miracle pages report Hume, Deism, and a perspective associated with François de Sales. They do not state his own rule for physical events (P42). B stays unknown."}
    C_ledger: {value: UNKNOWN, how_known: "The lecture speaks of redemption and of opening to God. A sentence on reward or punishment of persons was not scored."}
    D_authority: {value: UNKNOWN, how_known: "The lecture says philosophical discourse has to try to persuade thinkers of any metaphysical commitment. That is a rule for the lecture. It does not rank revelation against observation on facts about nature."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is unknown. The test needs B (P4, P19).", note: "He would not plot."}
  statements:
    - text: "Redemption happens through Incarnation, the weaving of God's life into human lives."
      cites: [{source: S3, locator: "weaving of God's life"}]
      date: "1996-01-25"
      context: "A Catholic Modernity?, the Marianist Award lecture at the University of Dayton."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The eCommons PDF. The printed pamphlet was not compared."
    - text: "The first danger that threatens an exclusive humanism, which wipes out the transcendent beyond life, is that it provoke as reaction an immanent negation of life."
      cites: [{source: S3, locator: "transcendent beyond life"}]
      date: "1996-01-25"
      context: "The same lecture, introducing the transcendent."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The eCommons PDF. OCR reads 'an exclusive' as 'atl exclusive' in one line; the sense is exclusive humanism."
    - text: "I think it is, but only to the extent that we open ourselves to God, which means in fact, overstepping the limits set in theory by exclusive humanisms."
      cites: [{source: S3, locator: "open ourselves to God"}]
      date: "1996-01-25"
      context: "The same lecture, on whether the love he has described is a possibility for humans."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The eCommons PDF."
  changes_over_life: []
  coder_notes: "Coder's call: CHRIST at 0.7 and A 1 at 0.7 from the 1996 lecture. B stays unknown. He would not plot. Sources of the Self was not opened."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "A bilingual Montreal household: an anglophone father and a francophone mother.", certainty: 0.7, cites: [{source: S1, locator: "bilingual household"}], how_known: "The Canadian Encyclopedia. Context only."}
  religious_heritage_by_birth: {value: "Brought up Catholic. The father was Protestant, the mother Roman Catholic.", certainty: 0.7, cites: [{source: S1, locator: "brought up Catholic"}], how_known: "The Canadian Encyclopedia. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Catholic upbringing is stated. A baptism is not."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1964-2007", certainty: 0.7, cites: [{source: S2, locator: "1964"}, {source: S2, locator: "2007"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 33, certainty: 0.7, cites: [{source: S1, locator: "1931"}, {source: S2, locator: "1964"}], how_known: "1964 minus 1931 (P30). The birthday is in November, and the month of the 1964 book was not used."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 1. B is unknown. No axis at 3 or 4."}
  lio_views_relative_to_major_work: {value: "during major work", certainty: 0.7, cites: [{source: S3, locator: "January 25, 1996"}], how_known: "The 1996 lecture falls inside 1964-2007."}
  worldview_during_major_work: {value: "The 1996 lecture is inside the span. It speaks as a Christian of the transcendent beyond life.", certainty: 0.7, cites: [{source: S3, locator: "we who are Christians"}], how_known: "The Dayton text."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is philosophy in prose, not a definition-to-consequence system.", certainty: 0.7, cites: [{source: S1, locator: "philosopher"}], how_known: "The Canadian Encyclopedia. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "McGill University"}], how_known: "Lane B only."}
  circle_present: {value: "no", rationale: "He speaks of the transcendent beyond life, and of God. He does not identify God with the world.", certainty: 0.7, cites: [{source: S3, locator: "beyond life"}], how_known: "The lecture. Lane B only."}
  reading: "Lane B, as belief, not a finding. A transcendent God with B unknown is not a plotted mid-basin case."
  notes: "The lecture is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "1996 lecture: he speaks of us who are Christians, of the Catholic Church, and of opening ourselves to God."
    cites: [{source: S3, locator: "Catholic Church"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: aligned
    evidence: "The lecture states the Christian and Catholic stance it describes. No adult text in the pages read leaves it."
    cites: [{source: S3, locator: "we who are Christians"}]

institutions:
  - {value: "McGill University", role: "professor, later emeritus", kind: university, years: "from 1961", certainty: 0.7, cites: [{source: S1, locator: "McGill University"}], how_known: "The Canadian Encyclopedia. The Gifford page says he is professor emeritus."}
  - {value: "University of Oxford, Chichele Chair", role: professor, years: "1976-1981", kind: university, certainty: 0.5, cites: [{source: S1, locator: "1976"}, {source: S3, locator: "1976-1981"}], how_known: "The Canadian Encyclopedia dates the chair to 1976. The Dayton pamphlet dates the chair 1976-1981. The return to McGill is 1982 in the encyclopedia. Held at 0.5 because the end year is from the pamphlet."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 556"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Explanation of Behaviour / Behavior spelling differs across the two life pages."
    - "The Dayton PDF is a scan with OCR faults. The printed pamphlet was not compared."
    - "A Secular Age was read in an archive text. The printed page was not compared."
  open_questions:
    - "A sentence of his own that says whether physical events have exceptions. That would move B."
    - "Sources of the Self, if a page there states a locus or a law of events."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Thomas Mathien, Karen Grandy, updated by Celine Cooper"
    citation: "Mathien, Thomas, and Karen Grandy. 'Charles Taylor.' The Canadian Encyclopedia. Last edited 8 July 2019. Born 5 November 1931 in Montreal. Brought up Catholic. The Explanation of Behaviour, 1964. Sources of the Self, 1989. Templeton Prize, 2007. https://thecanadianencyclopedia.ca/en/article/charles-taylor"
    url: "https://thecanadianencyclopedia.ca/en/article/charles-taylor"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia article."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions]
  - id: S2
    type: tertiary
    kind: "institutional page"
    author: "The Gifford Lectures"
    citation: "Charles Margrave Taylor. The Gifford Lectures. Born 5 November 1931, Montreal. The Explanation of Behavior, 1964. Gifford Lectures 1998-1999. A Secular Age, 2007. Templeton Prize 2007. Kyoto Prize 2008. https://giffordarchives.org/lecturers/charles-margrave-taylor"
    url: "https://giffordarchives.org/lecturers/charles-margrave-taylor"
    accessed: 2026-12-26
    reliability_note: "The Gifford Lectures lecturer page."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Charles Taylor"
    year: 1996
    citation: "Taylor, Charles. A Catholic Modernity? Marianist Award Lecture, University of Dayton, 25 January 1996. eCommons PDF. 'we who are Christians.' 'the transcendent beyond life.' 'we open ourselves to God.' https://ecommons.udayton.edu/cgi/viewcontent.cgi?article=1009&context=uscc_marianist_award"
    url: "https://ecommons.udayton.edu/cgi/viewcontent.cgi?article=1009&context=uscc_marianist_award"
    accessed: 2026-12-26
    reliability_note: "The university eCommons PDF of the lecture. The scan has OCR faults. The printed pamphlet was not compared."
    source_quality: "primary / own words"
    used_for: [contribution, worldview, timing, religion_conformity, institutions]
  - id: S4
    type: tertiary
    kind: "institutional page"
    author: "Templeton Prize"
    citation: "Charles Taylor – 2007 Press Release. Templeton Prize, 14 March 2007. Templeton Prize. The divorce of natural science and religion has been damaging to both. https://www.templetonprize.org/laureate-sub/taylor-press-release/"
    url: "https://www.templetonprize.org/laureate-sub/taylor-press-release/"
    accessed: 2026-12-26
    reliability_note: "The prize press release. Used for the honour and for one reported remark."
    source_quality: "reference entry"
    used_for: [contribution, worldview]
  - id: S5
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S6
    type: primary
    kind: "published work by the subject"
    author: "Charles Taylor"
    year: 2007
    citation: "Taylor, Charles. A Secular Age. Belknap Press, 2007. Archive text of the miracle pages, including the report of Hume and the François de Sales perspective. https://archive.org/stream/CharlesTaylorASecularAge2007BelknapPressOfHarvardUniversityPress/Charles-Taylor-A-Secular-Age-2007-Belknap-Press-of-Harvard-University-Press_djvu.txt"
    url: "https://archive.org/stream/CharlesTaylorASecularAge2007BelknapPressOfHarvardUniversityPress/Charles-Taylor-A-Secular-Age-2007-Belknap-Press-of-Harvard-University-Press_djvu.txt"
    accessed: 2026-12-26
    reliability_note: "An archive text of the book. Used only to record that the miracle pages were checked and did not state his own rule for events."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Charles Taylor

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Charles Margrave Taylor was born on 5 November 1931 in Montreal [S1] [S2]. He wrote The Explanation of Behaviour, Sources of the Self, and A Secular Age [S1] [S2]. In the 1996 lecture A Catholic Modernity? he speaks of the transcendent beyond life and of opening ourselves to God [S3]. A is 1 at 0.7. B stays unknown. He would not plot. The chart image was not redrawn.

## Life and work

McGill and Oxford [S1]. The pages read treat him as living.

## Contribution and impact

The span used is 1964 to 2007. The coarse band is 20c_late. The Templeton Prize is 2007 [S1].

## Childhood and education

Brought up Catholic in a bilingual household [S1]. McGill, then Oxford [S1] [S2].

## Adult working worldview

He speaks as a Christian of the transcendent beyond life [S3]. A is 1 at 0.7. The lecture does not say whether events have exceptions. The miracle pages in A Secular Age report Hume and Deism [S6]. B stays unknown. He would not plot.

## Heritage (context only)

Brought up Catholic [S1]. Context only.

## Timing

He was 33 in 1964. The 1996 lecture falls inside the span.

## Lane B notes (labeled belief model)

The work is philosophy in prose [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his own on whether events have exceptions.

## Research log

- 2026-12-31: Re-read the miracle pages of A Secular Age. Hume and François de Sales are both presented. He does not choose a rule for events. B stays unknown.
- 2026-12-26: Read The Canadian Encyclopedia, the Gifford page, the Templeton release, the Dayton lecture PDF, and the miracle pages of A Secular Age in an archive text. A is 1 at 0.7. B stays unknown. The chart image was not redrawn.
