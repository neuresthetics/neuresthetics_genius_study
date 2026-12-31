---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 3
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "B stays 3 at 0.5. The basis moves from the vaccination work to the letter to Miss Calcraft, printed by Baron. He says we cannot alter the laws of nature, and that they are immutable. One private letter cannot clear the 0.7 private-letter bar. He does not say events have no exceptions, so not 4. A stays 1 at 0.7. mid_basin stays below the bar. He would plot faded."}
    - {date: 2026-12-31, by: "Grok Bot", summary: "A moves from below the bar to 1 at 0.7. A second private letter, to Baron on 12 January 1821, says he will not be ungrateful to the Almighty God who bestowed his mercies. It agrees with the 1810 Hicks letter. He does not say God is outside the world. B stays 3 at 0.5 from the vaccination work. mid_basin stays below the bar because B is only at 0.5. He would plot faded. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica scholars and the BBC history page. A 1810 letter printed by Baron says God's will be done and asks how mysterious the ways of Providence are. That is one private letter. A stays below the bar. B 3 at 0.5 from the vaccination work. Would not plot. Draft, not reviewed."}

identity:
  id: jenner-edward
  display_name: "Edward Jenner"
  roster:
    canonical_name: "Edward Jenner"
    rank: 278
    F: 2
    models: [Claude, DeepSeek]
    band: "extended (2)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Edward Jenner", certainty: 1.0, cites: [{source: S1, locator: "Edward Jenner"}, {source: S2, locator: "Edward Jenner"}], how_known: "Britannica and the BBC."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1749-05-17", certainty: 1.0, cites: [{source: S1, locator: "May 17, 1749"}, {source: S2, locator: "17 May 1749"}], how_known: "Britannica and the BBC."}
    place: {value: "Berkeley, Gloucestershire, England", modern_name: "Berkeley, United Kingdom", polity_then: "Great Britain", certainty: 1.0, cites: [{source: S1, locator: "Berkeley, Gloucestershire"}, {source: S2, locator: "Berkeley, Gloucestershire"}], how_known: "Two sources."}
  death:
    date: {value: "1823-01-26", certainty: 1.0, cites: [{source: S1, locator: "January 26, 1823"}, {source: S2, locator: "26 January 1823"}], how_known: "Two sources."}
    place: {value: "Berkeley", certainty: 0.7, cites: [{source: S1, locator: "Berkeley"}], how_known: "Britannica. The BBC gives the death day and does not repeat the place."}
  first_lasting_contribution_year: {value: 1796, certainty: 1.0, cites: [{source: S1, locator: "May 1796"}, {source: S2, locator: "1796"}], how_known: "Both pages date the Phipps inoculation to 1796."}
  era_bucket: {value: "1750 to 1849", certainty: 1.0, cites: [{source: S1, locator: "1796"}], how_known: "1796 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 1.0, cites: [{source: S1, locator: "England"}, {source: S2, locator: "Gloucestershire"}], how_known: "The United Kingdom is Northern Europe."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Berkeley"}, {source: S2, locator: "Berkeley"}], how_known: "Country practice in Berkeley, with London training. The United Kingdom is Northern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Britannica uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "An Inquiry"}], how_known: "The 1798 book named by Britannica is in English."}
  occupations: {value: ["surgeon", "physician"], certainty: 1.0, cites: [{source: S1, locator: "surgeon"}, {source: S2, locator: "doctor"}], how_known: "Britannica and the BBC."}

contribution:
  primary_domain: medicine
  era_bucket: 18c
  fields: {value: ["vaccination", "smallpox"], certainty: 0.7, cites: [{source: S1, locator: "vaccine"}, {source: S2, locator: "vaccination"}], how_known: "The dated window used is 1796 to 1798. The coarse band is 18c."}
  lasting_original_contributions:
    - {value: "The cowpox inoculation of James Phipps, and the later smallpox challenge", year: 1796, kind: discovery, lasting: "Britannica says that on 1 July, after the May inoculation, no smallpox disease developed. The BBC says Jenner proved that Phipps was immune.", certainty: 1.0, cites: [{source: S1, locator: "1796"}, {source: S2, locator: "1796"}], how_known: "Britannica and the BBC."}
    - {value: "An Inquiry into the Causes and Effects of the Variolae Vaccinae", year: 1798, kind: work, lasting: "Britannica says he published the slender book in 1798, after adding further cases. The BBC says the results were published in 1798 and that he coined the word vaccine.", certainty: 1.0, cites: [{source: S1, locator: "1798"}, {source: S2, locator: "1798"}], how_known: "Two sources. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Parliament voted him £10,000 in 1802 and £20,000 in 1806", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "£10,000"}], how_known: "Britannica. One source."}
  major_works:
    - {value: "An Inquiry into the Causes and Effects of the Variolae Vaccinae", year: 1798, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1798"}], how_known: "Britannica."}
  honours:
    - {value: "Parliamentary grants for the vaccination work", year: 1802, certainty: 0.7, cites: [{source: S1, locator: "1802"}], how_known: "Britannica. The second grant is 1806."}
  definition_fit: {value: "clearly meets", rationale: "Vaccination is lasting original work. Britannica calls him the discoverer of a vaccine for smallpox.", certainty: 0.7, cites: [{source: S1, locator: "discoverer"}], how_known: "Britannica."}

childhood:
  family_religion: {value: "Britannica says he was the son of a clergyman, and that an older brother, also a clergyman, brought him up after the father died.", certainty: 0.7, cites: [{source: S1, locator: "clergyman"}], how_known: "Britannica. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "The clerical household is stated. The practice is not described."}
  parents_and_household:
    - {value: "Son of a clergyman. The father died when Edward was five. An older brother brought him up.", certainty: 0.7, cites: [{source: S1, locator: "only five"}], how_known: "Britannica."}
  household_circumstances: {value: "A country youth in Berkeley.", certainty: 0.7, cites: [{source: S1, locator: "country youth"}], how_known: "Britannica."}
  schooling:
    - {value: "Grammar school, then apprenticeship to a nearby surgeon at 13.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "grammar school"}], how_known: "Britannica. The BBC says the apprenticeship began at 14."}
    - {value: "House pupil of John Hunter in London, from 1770 to 1773.", stage: other, years: "1770-1773", certainty: 0.7, cites: [{source: S1, locator: "John Hunter"}], how_known: "Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "Britannica says he acquired a love of nature that remained with him.", certainty: 0.7, cites: [{source: S1, locator: "love of nature"}], how_known: "Britannica."}
  key_early_reading: []
  childhood_mentors:
    - {value: "John Hunter, his London teacher.", certainty: 0.7, cites: [{source: S1, locator: "John Hunter"}], how_known: "Britannica. The pupillage began at 21, so this is early adulthood."}
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "His father died when he was five.", certainty: 0.7, cites: [{source: S1, locator: "only five"}], how_known: "Britannica."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1796-1798", certainty: 1.0, cites: [{source: S1, locator: "1796"}, {source: S2, locator: "1798"}], how_known: "From the Phipps inoculation to the Inquiry. Both pages date those years."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The life pages do not state a science-and-religion relation in his voice. The 1810 letter is about a death, not about the vaccination."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The 1810 letter printed by Baron says God's will be done and asks how mysterious the ways of Providence are. That is one private letter, printed after his death. It is not enough for a code. CHRIST was considered and not coded.", note: "The letter is quoted. It does not clear the private-letter bar."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The Providence letter, and the clerical family. Against as a code: one private letter, and the family faith is childhood."}
    - {code: CLTHEI, reason: "Not stated."}
  lio_axes:
    A_locus: {value: 1, basis: consistent_private_letters, certainty: 0.7, support: single, cites: [{source: S3, locator: "God's will be done"}, {source: S3, locator: "Almighty God who bestowed them"}], how_known: "Two private letters printed by Baron. The 1810 letter to Hicks says God's will be done and that the ways of Providence are mysterious. The 12 January 1821 letter to Baron says he will not be ungrateful to the Almighty God who bestowed his mercies. He does not say God is outside the world, and he does not identify God with the world. Certainty 0.7 is the ceiling for private letters, and the letters were read in an OCR of Baron. Support is single because both letters are known through the same printing (P48). Alternative 0 if an Almighty God is the full transcendent pole. Alternative BELOW_THRESHOLD if gratitude to God is not a locus.", alternatives: [{value: 0, note: "If the Almighty God of the 1821 letter is a person outside the world, A is 0. The letter does not say outside.", cites: [{source: S3, locator: "Almighty God"}]}, {value: BELOW_THRESHOLD, note: "If thanks to God for mercies does not place God, A stays below the bar. The 1810 letter also says God's will be done.", cites: [{source: S3, locator: "God's will be done"}]}], rationale: "Leans to a God whose will and gifts stand over his life. Not A 0: he does not say outside. Not A 3 or 4: he does not identify God with the world, and he does not deny God."}
    B_cause: {value: 3, basis: consistent_private_letters, certainty: 0.5, support: single, cites: [{source: S3, locator: "laws of nature"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). In the letter to Miss Calcraft, printed by Baron, he says we cannot alter the laws of nature, and that they are immutable. That is his statement of a lawful order. He does not say events have no exceptions. One private letter is not consistent private letters, so the certainty stays 0.5. Alternative 4 if immutable laws are read as an exceptionless order. Alternative BELOW_THRESHOLD if the sentence only answers a failed vaccination and is not his account of events.", alternatives: [{value: 4, note: "If 'they are immutable' is a claim that nature has no exceptions, B is 4. He uses the sentence to explain why one failure should not surprise, and he does not say there are no exceptions.", cites: [{source: S3, locator: "immutable"}]}, {value: BELOW_THRESHOLD, note: "If the sentence only says vaccination cannot guarantee every case, B stays below the bar.", cites: [{source: S3, locator: "laws of nature"}]}], rationale: "Leans LIO, on nature: the laws of nature cannot be altered, and they are immutable. Not B 4: he does not say the order has no exceptions. Not B 2: the failure he discusses is a limit of the protection, not a miracle."}
    C_ledger: {value: UNKNOWN, how_known: "The letter says his sorrowing will be profitable to him. That is one grief. It was not scored as a ledger."}
    D_authority: {value: UNKNOWN, how_known: "The pages read do not rank revelation against observation."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The vaccination result is one disease. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 1 at 0.7 and B is 3 at 0.5. The true branch needs both axes at 0.7 or higher (P4).", note: "He would plot faded."}
  statements:
    - text: "I had no conception till it happened that the gash would have been so deep; but God's will be done! In the midst of my wretchedness a ray of comfort sometimes breaks in upon me and tells me my sorrowing will be profitable to me. How mysterious and unsearchable are the ways of Providence!"
      cites: [{source: S3, locator: "God's will be done"}]
      date: "1810-02-10"
      context: "Letter to Mr. Hicks, printed by John Baron, after the death of Jenner's son. The archive text dates it Berkeley, 10 February 1810."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read in the Internet Archive text of Baron, volume 2. The OCR has slips in the place name."
    - text: "But, my dear Baron, I will not repine, I have enough and enough of mercies to be thankful for; and trust you never will find me ungrateful to the Almighty God who bestowed them."
      cites: [{source: S3, locator: "Almighty God who bestowed them"}]
      date: "1821-01-12"
      context: "Letter to Dr. Baron, Berkeley, Monday, 12 January 1821, printed in Baron, volume 2. The OCR reads the year as 182 J."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Second private letter. With the 1810 letter it clears the private-letter bar. A is 1 at 0.7."
    - text: "We cannot alter the laws of nature; they are immutable."
      cites: [{source: S3, locator: "laws of nature"}]
      context: "Letter to Miss Calcraft, printed by Baron, volume 2, after a vaccination failure in Lord Grosvenor's family. The OCR does not give the day. He has just said cowpox cannot give uniform security, because smallpox itself does not."
      axes: [B_cause]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "One private letter. The manuscript was not seen. The OCR breaks 'alter' across a line."
  changes_over_life: []
  coder_notes: "Coder's call: A 1 at 0.7 from two private letters. Coder's call: B 3 at 0.5 from the Calcraft letter. One private letter cannot reach 0.7. He would plot faded. The Providence sentence is about a death, not a law of events."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Berkeley, Gloucestershire.", certainty: 1.0, cites: [{source: S1, locator: "Berkeley"}, {source: S2, locator: "Berkeley"}], how_known: "Two sources. Context only."}
  religious_heritage_by_birth: {value: "Son of a clergyman.", certainty: 0.7, cites: [{source: S1, locator: "clergyman"}, {source: S2, locator: "vicar"}], how_known: "Britannica and the BBC. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1796-1798", certainty: 1.0, cites: [{source: S1, locator: "1796"}, {source: S2, locator: "1798"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 47, certainty: 1.0, cites: [{source: S1, locator: "1749"}, {source: S1, locator: "1796"}], how_known: "1796 minus 1749 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work. A is below the bar."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No statement was scored at 3 or 4.", certainty: 0.7, cites: [{source: S1, locator: "vaccination"}], how_known: "The life pages."}
  worldview_during_major_work: {value: "The life pages give the vaccination and do not state a worldview. The 1810 letter is after the span and did not clear the bar.", certainty: 0.5, cites: [{source: S3, locator: "1810"}], how_known: "The letter."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The discovery is an experiment and a clinical result, not a formal system.", certainty: 0.5, cites: [{source: S1, locator: "inoculated"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "John Hunter"}], how_known: "Lane B only."}
  circle_present: {value: "unclear", rationale: "The Providence letter did not clear the bar.", certainty: 0.5, cites: [{source: S3, locator: "Providence"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. A vaccination result, with no scored locus, is not the mid-basin shape."
  notes: "The letter is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The life pages do not state an adult church affiliation. The 1810 letter names God and Providence. It does not name a church."
  conformity_pressure:
    level: unknown
    evidence: "The BBC says some clergy called the inoculation ungodly. That is opposition to the method. It is not documented here as a sanction for Jenner's own religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions: []
collaborators:
  - {value: "John Hunter", relation: "teacher", note: "house pupil in London", certainty: 0.7, cites: [{source: S1, locator: "John Hunter"}], how_known: "Britannica. Hunter is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 278"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Britannica says the apprenticeship began at 13. The BBC says 14."
    - "The 1810 letter was read in an Internet Archive text of Baron. The printed page was not compared."
  open_questions:
    - "A second letter, or a published sentence, that places God. That could move A."
    - "A sentence of his that says the protection has no exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Lester S. King"
    citation: "King, Lester S. 'Edward Jenner.' Britannica Kids, Scholars. Born 17 May 1749, Berkeley. Died 26 January 1823, Berkeley. Phipps inoculation, 1796. Inquiry, 1798. https://kids.britannica.com/scholars/article/Edward-Jenner/43524"
    url: "https://kids.britannica.com/scholars/article/Edward-Jenner/43524"
    accessed: 2026-12-26
    reliability_note: "The signed Britannica scholars article."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, collaborators]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "BBC"
    citation: "Edward Jenner. BBC History. Born 17 May 1749, Berkeley. Died 26 January 1823. Phipps, 1796. Results published 1798. https://www.bbc.com/history/historic_figures/jenner_edward.shtml"
    url: "https://www.bbc.com/history/historic_figures/jenner_edward.shtml"
    accessed: 2026-12-26
    reliability_note: "The BBC history page."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, heritage, religion_conformity]
  - id: S3
    type: primary
    kind: letter
    author: "Edward Jenner"
    year: 1810
    citation: "Jenner, Edward. Letter to Mr. Hicks, 10 February 1810, letter to Dr. Baron, 12 January 1821, and letter to Miss Calcraft. Printed in John Baron, The Life of Edward Jenner, vol. 2. Internet Archive text. 'God's will be done!' 'ungrateful to the Almighty God who bestowed them.' 'We cannot alter the laws of nature; they are immutable.' https://archive.org/stream/lifeofedwardjenn02barouoft/lifeofedwardjenn02barouoft_djvu.txt"
    url: "https://archive.org/stream/lifeofedwardjenn02barouoft/lifeofedwardjenn02barouoft_djvu.txt"
    accessed: 2026-12-26
    reliability_note: "An OCR text of Baron's printing of the letter. The manuscript was not seen."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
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

# Edward Jenner

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Edward Jenner was born on 17 May 1749 in Berkeley and died there on 26 January 1823 [S1] [S2]. In 1796 he inoculated James Phipps with cowpox, and the later smallpox challenge produced no disease [S1] [S2]. A 1810 letter says God's will be done, and a 1821 letter thanks the Almighty God who bestowed his mercies [S3]. A is 1 at 0.7. B is 3 at 0.5 from the letter that says the laws of nature are immutable [S3]. He would plot faded. The chart image was not redrawn.

## Life and work

Berkeley, Hunter in London, and the 1798 Inquiry [S1] [S2].

## Contribution and impact

The span used is 1796 to 1798. The coarse band is 18c.

## Childhood and education

Son of a clergyman [S1] [S2]. Grammar school, apprenticeship, and Hunter [S1].

## Adult working worldview

The 1810 letter names God's will and Providence, and the 1821 letter thanks the Almighty God [S3]. A is 1 at 0.7. The letter to Miss Calcraft says the laws of nature are immutable [S3]. B is 3 at 0.5, because one private letter cannot clear the private-letter bar. He would plot faded.

## Heritage (context only)

A clerical household [S1] [S2]. Context only.

## Timing

He was 47 in 1796 [S1].

## Lane B notes (labeled belief model)

The work is an experiment [S1]. No circle was scored. Belief, not a finding.

## Open questions

A manuscript check of the letters. A second letter, or a published sentence, that says the laws have no exceptions. That could move B to 0.7.

## Research log

- 2026-12-31: Read Baron's printing of the 12 January 1821 letter to Baron. With the 1810 letter, A moves to 1 at 0.7. He would plot faded. The chart image was not redrawn.
- 2026-12-31: Read Baron's printing of the letter to Miss Calcraft. B stays 3 at 0.5. The basis is now that letter. One private letter cannot raise the certainty. He would plot faded.
- 2026-12-26: Read Britannica scholars, the BBC page, and Baron's printing of the 1810 letter. The letter did not clear the private-letter bar. A stays below the bar. B is 3 at 0.5. The chart image was not redrawn.
