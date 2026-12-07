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
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created from Merritt, From Captivity to Fame (1929), including the reprinted farm bulletin. primary_system BELOW_THRESHOLD (leads CHRIST and CLTHEI). A 0 at 0.7 from the bulletin. B 3 at 0.5 inferred from the experiment-station work (P35, alt 4). Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: carver-george-washington
  display_name: "George Washington Carver"
  roster:
    canonical_name: "George Washington Carver"
    rank: 305
    F: 2
    models: [Gemini, Grok]
    band: "extended (2)"
    status: core
    field: biology
    field_bucket: "biology / life science"
  full_name: {value: "George Washington Carver", certainty: 0.7, cites: [{source: S1, locator: "title"}], how_known: "Merritt's biography, 1929."}
  native_name: {value: UNKNOWN, how_known: "The English name is the one in the book."}
  aliases: []

basics:
  birth:
    date: {value: "1864", certainty: 0.5, cites: [{source: S1, locator: "Birth"}, {source: S1, locator: "subject heading"}], how_known: "Merritt says he was born in 1864, in the days of emancipation. The library subject heading on the same electronic edition prints 1864? The day is not given."}
    place: {value: "near Diamond Grove, Missouri", certainty: 0.7, cites: [{source: S1, locator: "Birth"}], how_known: "A log cabin on the farm of Moses Carver."}
  death:
    date: {value: "1943", certainty: 0.5, cites: [{source: S1, locator: "subject heading"}], how_known: "The 1929 book was written while he was alive. The Documenting the American South subject heading gives 1943. No day, and no place, in that heading."}
    place: {value: UNKNOWN, how_known: "Not in the 1929 book or the subject heading."}
  first_lasting_contribution_year: {value: 1896, certainty: 0.7, cites: [{source: S1, locator: "1896"}], how_known: "He entered on his work at Tuskegee in 1896. The first experiment-station report Merritt cites is 1897."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1864; 1896"}], how_known: "1864 and 1896 both fall in 1850 to 1949 (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Missouri"}], how_known: "Missouri is in the United States."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Tuskegee"}], how_known: "Tuskegee Institute, Alabama, from 1896. Iowa study was earlier."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "biography"}], how_known: "The book's grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "bulletin"}], how_known: "The reprinted bulletin and the biography are English."}
  occupations: {value: ["agricultural chemist", "teacher"], certainty: 0.7, cites: [{source: S1, locator: "preface"}], how_known: "Merritt calls him an agricultural chemist at Tuskegee."}

contribution:
  primary_domain: biology
  era_bucket: 20c_early
  fields: {value: ["crop chemistry", "soil and crop experiments"], certainty: 0.7, cites: [{source: S1, locator: "1896-1929"}], how_known: "The dated work in the book runs from 1896 to the 1929 reprint of the bulletins. Four years fall before 1900. The rest are 1900-1929. Majority 20c_early."}
  lasting_original_contributions:
    - {value: "Experiment-station work on poor Alabama soils, rotations, and the use of the peanut and the sweet potato", kind: discovery, year: 1897, lasting: "Merritt: the station is nineteen acres; a 1897 report showed a loss, later years a gain; in 1904 eighty bushels of sweet potatoes an acre; products drawn from the peanut and the sweet potato.", certainty: 0.7, cites: [{source: S1, locator: "Experiment Station"}], how_known: "The 1929 biography. The station reports themselves were not opened."}
  evidence_of_impact:
    - {value: "A silver cup from the North Carolina Negro Farmers Congress, 8 February 1922, for scientific research", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "cup"}], how_known: "The inscription is printed in the book."}
  major_works:
    - {value: "How to Make and Save Money on the Farm", kind: other, certainty: 0.7, cites: [{source: S1, locator: "supplement"}], how_known: "A farm bulletin reprinted in the 1929 book. Merritt says the supplement is bulletins issued by Carver. The bulletin's own year is not on the pages around the flower answer."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The station work and the crop uses are lasting original results in agricultural science, as the 1929 book presents them.", certainty: 0.7, cites: [{source: S1, locator: "preface"}], how_known: "Merritt."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not stated."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "Born in a log cabin on Moses Carver's farm near Diamond Grove, in 1864.", certainty: 0.7, cites: [{source: S1, locator: "Birth"}], how_known: "Merritt. Moses Carver is named as the farmer, not as the father."}
  schooling:
    - {value: "Simpson College, about three years; then a degree in agriculture at Iowa State College, Ames", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Hillman letter"}], how_known: "A letter from John L. Hillman, president of Simpson, printed by Merritt. Years not given."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1896-1929", certainty: 0.5, cites: [{source: S1, locator: "1896; 1929"}], how_known: "From the start at Tuskegee through the 1929 book, which still describes him at work. He lived past 1929. The end is the book's date, not a last paper."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In a 1927 address reported by the Black Dispatch, he says science is truth and the Bible supports that. In the farm bulletin, flowers are God's silent messengers.", certainty: 0.5, cites: [{source: S1, locator: "Tulsa; bulletin"}], how_known: "The address is a newspaper report reprinted by Merritt. The bulletin sentence is his printed text."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The bulletin names God the maker of the flowers and does not name a church or Christ. The Tulsa lines that use the Bible are a newspaper report and do not score a code on their own. Leads: CHRIST, from that report; CLTHEI, from the maker in the bulletin. Not opened."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "For: the 1927 address, as the Black Dispatch reports it, ties science to Bible verses he uses as his own."}
    - {code: CLTHEI, reason: "Against as the only code: the bulletin's God who made the flowers is a personal maker. The address's use of Christian scripture is why CHRIST is the lead."}
    - {code: DEISM, reason: "Against: the address uses revealed scripture. He does not reject it."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "How to Make and Save Money, question 12"}], how_known: "His farm bulletin, reprinted in the 1929 book. Flowers are God's messengers, and the sweetest thing he made. Alternative 1 if a messenger means God is present in the flower.", alternatives: [{value: 1, note: "A silent messenger can be read as God at work inside the flower, not only as its maker.", cites: [{source: S1, locator: "question 12"}]}], rationale: "Transcendent pole: God made the flowers and they carry a message from him. He is not the flower."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "Experiment Station"}], how_known: "Scientist under P30: the station work is results about soils and crops. No statement of his own on law and exception was read, so P35: B 3 at 0.5, alternative 4, not 4. The flower sentence is about making, not about exceptions.", alternatives: [{value: 4, note: "P35: working science cannot separate one stated exception from none.", cites: [{source: S1, locator: "Experiment Station"}]}], rationale: "The station treats soils and crops as regular enough to test. No exception is stated, and no ban on exceptions is stated."}
    C_ledger: {value: UNKNOWN, how_known: "The pages read do not state a ledger of reward or punishment."}
    D_authority: {value: UNKNOWN, how_known: "The Tulsa line that science is truth and that the Bible supports it is a newspaper report. Reported speech does not score an axis on its own. The bulletin does not rank scripture against observation."}
    E_scope: {value: UNKNOWN, how_known: "The flower sentence is about door-yard flowers. It does not say how widely any natural order holds. Working science does not score E (P19)."}
  mid_basin: {value: BELOW_THRESHOLD, certainty: 0.5, cites: [{source: S1, locator: "Experiment Station"}], how_known: "A is 0 at 0.7 and B is 3 only at 0.5. The true branch needs both at 0.7.", rationale: "Not scored as mid-basin."}
  statements:
    - text: "They are another form of God's silent messengers, and the 'sweetest thing he ever made and forgot to put a soul into.'"
      cites: [{source: S1, locator: "question 12"}]
      context: "Answer (a) in the reprinted bulletin How to Make and Save Money on the Farm, on whether a farmer should have flowers in the door-yard. The bulletin year is not printed beside the answer."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-07
      note: "Documenting the American South transcription of Merritt 1929, which reprints the bulletin. Checked as the electronic text, not the 1929 page image."
    - text: "Science is truth, a theory is a theory only because it lacks truth. The Bible gives us the best support in this conception when we read, 'We shall know the truth and the truth shall set you free.'"
      cites: [{source: S1, locator: "Tulsa, 11 October 1927"}]
      date: "1927-10-11"
      context: "Black Dispatch report of his Tulsa address, reprinted by Merritt. Reported speech."
      axes: []
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-07
      note: "A newspaper report. It does not score an axis on its own."
  changes_over_life: []
  coder_notes: "Coder's call: no system code, because the bulletin does not name Christ and the Bible lines are a newspaper report. Coder's call: B 3 at 0.5 under P35. The bulletin year was not on the page."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Born on a Missouri farm in 1864. The book does not give a further ethnic label in the birth paragraph used here."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1896-1929", certainty: 0.5, cites: [{source: S1, locator: "1896; book date"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.5, cites: [{source: S1, locator: "1864; 1896"}], how_known: "1896 minus 1864. The birth year is given as 1864 with a question in the library heading, so the age is 0.5."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference. No statement that nature is exceptionless was read."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The station work is science. The bulletin does not state a ban on exceptions.", certainty: 0.5, cites: [{source: S1, locator: "bulletin"}], how_known: "P35."}
  worldview_during_major_work: {value: "The bulletin and the 1927 address fall inside 1896-1929. God made the flowers. Science is called truth, with the Bible as support, in a reported address.", certainty: 0.5, cites: [{source: S1, locator: "1927; bulletin"}], how_known: "Both are inside the span used here. The bulletin is undated."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The bulletin is farm advice. The address is a talk.", certainty: 0.5, cites: [{source: S1, locator: "bulletin"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "God made the flowers. He is not the flowers.", certainty: 0.7, cites: [{source: S1, locator: "question 12"}], how_known: "The bulletin."}
  reading: "Lane B, as belief, not a finding. A maker, and crop experiments read as lawful. The fear hypothesis is not applied."
  notes: "The Tulsa lines are a newspaper report."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_other
    detail: "1927 Tulsa address, as the Black Dispatch reports it: he uses Bible verses, including 'Study to show thyself approved of God,' as his own. No denomination is named."
    cites: [{source: S1, locator: "11 October 1927"}]
  conformity_pressure:
    level: unknown
    evidence: "The 1929 book does not document a sanction for religious dissent at Tuskegee."
  practice_gap:
    gap: aligned
    evidence: "The address uses the Christian scriptures it cites, and the bulletin names God. No contrary text is in the pages read."
    cites: [{source: S1, locator: "Tulsa; bulletin"}]

institutions:
  - {value: "Tuskegee Institute", role: "agricultural chemist and teacher", kind: university, years: "from 1896", certainty: 0.7, cites: [{source: S1, locator: "1896"}], how_known: "Merritt. Still there in the 1929 book."}
  - {value: "Iowa State College", role: "student, then briefly on the faculty", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Hillman"}], how_known: "Hillman's letter, as Merritt prints it. Years not given."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S2, locator: "roster.csv rank 305"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Birth is 1864 in the narrative and 1864? in the library heading. Death 1943 is only the library heading. The 1929 book does not record the death."
    - "The flower sentence is from a bulletin reprinted in the biography. The bulletin's own year was not beside the answer."
    - "The Tulsa sentences are a Black Dispatch report, not a stenographic text."
  open_questions:
    - "The original bulletin's title page and year."
    - "A death record with place and day."

sources:
  - id: S1
    type: secondary
    kind: "scholarly edition"
    author: "Raleigh H. Merritt"
    citation: "Merritt, Raleigh H. From Captivity to Fame; or, The Life of George Washington Carver. Boston: Meador, 1929. Electronic text, Documenting the American South. https://docsouth.unc.edu/neh/merritt/merritt.html Includes Carver's bulletin 'How to Make and Save Money on the Farm' and a Black Dispatch report of his Tulsa address, 11 October 1927."
    url: "https://docsouth.unc.edu/neh/merritt/merritt.html"
    accessed: 2026-12-07
    reliability_note: "A 1929 biography. The supplement reprints bulletins Merritt says Carver issued. The Tulsa passage is a newspaper report. The electronic text says it was checked against the print. The page images were not opened."
    source_quality: "scholarly edition or monograph"
    used_for: [identity, basics, contribution, childhood, worldview, religion_conformity, institutions]
  - id: S2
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

# George Washington Carver

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

George Washington Carver began the agricultural work at Tuskegee in 1896 and ran crop and soil experiments there [S1]. A farm bulletin of his calls flowers God's silent messengers, the sweetest thing God made [S1]. A reported 1927 address says science is truth and cites the Bible [S1]. primary_system stays below the bar. A 0 at 0.7. B 3 at 0.5, inferred. He would plot, faded and hollow. The chart image was not redrawn.

## Life and work

Merritt says he was born in 1864 in a log cabin near Diamond Grove, Missouri [S1]. The library heading on the electronic edition adds a question mark to 1864 and gives 1943 as the death year. The 1929 book does not record the death [S1]. He entered Tuskegee in 1896 [S1].

## Contribution and impact

The lasting work, as that book states it, is the experiment station and the uses of the peanut and the sweet potato [S1]. The coarse band of 1896 through 1929 is 20c_early.

## Childhood and education

Simpson College, then a degree in agriculture at Iowa State, according to a letter Merritt prints [S1].

## Adult working worldview

The bulletin says flowers are God's silent messengers and the sweetest thing he made and forgot to put a soul into [S1]. The Tulsa report has him say that science is truth and that the Bible supports that [S1]. The lawful score on soils and crops is an inference. He does not state whether nature has exceptions [S1].

## Heritage (context only)

Not stated beyond the Missouri birth [S1].

## Timing

The span used is 1896 to 1929. He was 32 in 1896 if the birth year is 1864 [S1].

## Lane B notes (labeled belief model)

A maker of the flowers, and crop experiments read as regular. Not the circle. Belief, not a finding.

## Open questions

The bulletin's own year. A death record.

## Research log

- 2026-12-07: Read Merritt 1929 in the Documenting the American South text, including the reprinted farm bulletin and the Tulsa report. Did not open the station reports or the page images.
