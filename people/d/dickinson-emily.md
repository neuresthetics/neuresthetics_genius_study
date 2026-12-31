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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read letter 785 to Louise and Frances Norcross, late November 1882. She says they do not know where her mother is, though so many tell them, and that she believes they shall be cherished by their Maker, the One who gave the earth. Beyond that, all is silence. That is still one private letter. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica scholars and the Poetry Foundation. The 1882 letter to the Norcross cousins says she believes they shall be cherished by their Maker, the One who gave the earth. That is one private letter. A stays below the bar. The poems were not scored. B stays unknown. Would not plot. Draft, not reviewed."}

identity:
  id: dickinson-emily
  display_name: "Emily Dickinson"
  roster:
    canonical_name: "Emily Dickinson"
    rank: 286
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: poetry
    field_bucket: literature
  full_name: {value: "Emily Elizabeth Dickinson", certainty: 0.7, cites: [{source: S1, locator: "Emily Elizabeth Dickinson"}], how_known: "Britannica scholars. One source for the middle name."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1830-12-10", certainty: 0.7, cites: [{source: S1, locator: "December 10, 1830"}, {source: S2, locator: "1830"}], how_known: "Britannica gives the day. The Poetry Foundation gives 1830. The day rests on one source, so 0.7."}
    place: {value: "Amherst, Massachusetts, U.S.", modern_name: "Amherst, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Amherst, Massachusetts"}], how_known: "Britannica. The Poetry Foundation page read does not repeat the town in the lines used."}
  death:
    date: {value: "1886-05-15", certainty: 0.7, cites: [{source: S1, locator: "May 15, 1886"}, {source: S2, locator: "1886"}], how_known: "Britannica gives the day. The Poetry Foundation gives 1886 and Amherst."}
    place: {value: "Amherst, Massachusetts", certainty: 1.0, cites: [{source: S1, locator: "died May 15, 1886, Amherst"}, {source: S2, locator: "died in Amherst in 1886"}], how_known: "Britannica and the Poetry Foundation."}
  first_lasting_contribution_year: {value: 1858, certainty: 0.7, cites: [{source: S1, locator: "summer 1858"}], how_known: "Britannica says that in summer 1858 she began assembling the fascicles. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1858"}], how_known: "1858 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Massachusetts, U.S."}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Amherst"}], how_known: "The writing life Britannica describes is in Amherst."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "she"}], how_known: "Britannica uses she."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S3, locator: "the letters"}], how_known: "The letters read are in English."}
  occupations: {value: ["poet"], certainty: 1.0, cites: [{source: S1, locator: "lyric poet"}, {source: S2, locator: "poets"}], how_known: "Britannica and the Poetry Foundation."}

contribution:
  primary_domain: literature
  era_bucket: 19c
  fields: {value: ["poetry", "letters"], certainty: 0.7, cites: [{source: S1, locator: "fascicles"}, {source: S1, locator: "letters"}], how_known: "The dated window used is 1858 to 1865, the fascicle years Britannica names. The coarse band is 19c."}
  lasting_original_contributions:
    - {value: "The fascicles, manuscript books of her poems", year: 1858, kind: work, lasting: "Britannica says that from summer 1858, over the next seven years, she created 40 booklets holding about 800 poems. The Poetry Foundation says the fascicles found after her death held nearly 1,800 poems.", certainty: 0.7, cites: [{source: S1, locator: "summer 1858"}, {source: S2, locator: "fascicles"}], how_known: "Britannica dates the start. The Poetry Foundation describes the books."}
    - {value: "The later fascicle years", year: 1865, kind: work, lasting: "Britannica says the assembling ran over the next seven years from 1858. This is the latest listed lasting contribution.", certainty: 0.7, cites: [{source: S1, locator: "next seven years"}], how_known: "Britannica. Poems after those years were not given a closing year in the pages read."}
  evidence_of_impact:
    - {value: "Britannica: with Whitman, one of the two leading 19th-century American poets", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "two leading"}], how_known: "Britannica scholars."}
  major_works:
    - {value: "Poems, first published selection", year: 1890, kind: book, certainty: 1.0, cites: [{source: S1, locator: "published in her lifetime"}, {source: S2, locator: "1890"}], how_known: "Britannica says only 10 poems are known to have been published in her lifetime. The Poetry Foundation dates the first selection to 1890, after her death."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The poems are lasting original work. Britannica places her with Whitman.", certainty: 0.7, cites: [{source: S1, locator: "leading 19th-century American poets"}], how_known: "Britannica."}

childhood:
  family_religion: {value: "Britannica says the religious faith that ruled her early years was evangelical Calvinism.", certainty: 0.7, cites: [{source: S1, locator: "evangelical Calvinism"}], how_known: "Britannica. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "The church and the revival are named. The household practice is not described beyond that."}
  parents_and_household:
    - {value: "Father Edward Dickinson, a lawyer and treasurer of Amherst College. Mother Emily Norcross Dickinson. Brother Austin and sister Lavinia.", certainty: 0.7, cites: [{source: S1, locator: "Edward Dickinson"}], how_known: "Britannica."}
  household_circumstances: {value: "Moderate privilege, in Amherst. The family moved back to the Dickinson mansion in 1855.", certainty: 0.7, cites: [{source: S1, locator: "moderate privilege"}], how_known: "Britannica."}
  schooling:
    - {value: "Amherst Academy, then one year at Mount Holyoke Female Seminary.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "Mount Holyoke"}], how_known: "Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "A botany class, and an herbarium of pressed plants named in Latin.", certainty: 0.7, cites: [{source: S1, locator: "herbarium"}], how_known: "Britannica."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Latin"}], how_known: "The schooling Britannica describes is in English, with Latin as a subject."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1858-1865", certainty: 0.7, cites: [{source: S1, locator: "summer 1858"}, {source: S1, locator: "next seven years"}], how_known: "From the start of the fascicles through the seven years Britannica names."}
  nominal_affiliations:
    - {value: "Britannica says she was the only member of her family who did not experience conversion or join Amherst's First Congregational Church.", certainty: 0.7, cites: [{source: S1, locator: "First Congregational Church"}], how_known: "Britannica. Membership is not the code."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The letters read do not state a science-and-religion relation."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The 1862 letter to Higginson says the family is religious, except her, and that they address an Eclipse whom they call Father. That refuses their practice. It does not deny a Maker. The 1882 letter to the Norcross cousins says she believes they shall be cherished by their Maker. That letter was not published by her. One private letter is not enough for a code. CHRIST and a refusal of CHRIST were both considered and not coded.", note: "The two letters pull in different directions, and the clearer Maker sentence is one private letter."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The 1882 Maker sentence. Against as a code: one private letter, and the 1862 letter says the family is religious except her."}
    - {code: ATHE, reason: "Against: the 1882 letter names a Maker."}
    - {code: AGNOS, reason: "The 1882 letter ends 'Beyond that all is silence.' That is a limit on what she will say after death, not a suspension of judgment on a Maker."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The 1882 letter says the One who gave this earth has power still farther to surprise what He has caused. That would lean toward a Maker who is not the earth. It is one private letter. A single private letter stays below the bar unless a second document agrees or a scholar backs the reading. Britannica says her mature religious views elude specification, and that sentence was not used as her words. The poems were not scored (P42).", note: "The Maker sentence is quoted. It does not clear the private-letter bar."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). She is not a scientist (P30). The 1882 sentence is about being cherished after a death, and about a power to surprise what the Maker has caused. It does not say how ordinary events run. The poems were not scored."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored. The poems were not scored."}
    D_authority: {value: UNKNOWN, how_known: "The letters read do not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "No sentence on whether one order covers every kind of being was scored (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar, and B is unknown. UNKNOWN takes precedence (P19).", note: "She would not plot."}
  statements:
    - text: "They are religious, except me, and address an Eclipse, every morning, whom they call their \"Father.\""
      cites: [{source: S3, locator: "religious, except me"}]
      date: "1862-04"
      context: "Second letter to T. W. Higginson, in the 1894 Life and Letters. She is describing the household."
      axes: [A_locus]
      kind: "unpublished manuscript"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Wikisource of the 1894 letters. She did not publish the letter. Not scored as a denial of a Maker."
    - text: "I believe we shall in some manner be cherished by our Maker — that the One who gave us this remarkable earth has the power still farther to surprise that which He has caused. Beyond that all is silence."
      cites: [{source: S3, locator: "cherished by our Maker"}]
      date: "1882-11"
      context: "Letter to Louisa and Fannie Norcross, after her mother's death."
      axes: [A_locus]
      kind: "unpublished manuscript"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "One private letter. A stays below the bar. The Wikisource text has OCR slips in the heading. The sentence quoted was readable."
  changes_over_life:
    - {value: "Britannica says she questioned the evangelical Calvinism of her early years soon after leaving Mount Holyoke, and that she did not join the church.", certainty: 0.7, cites: [{source: S1, locator: "Questioning this tradition"}], how_known: "Britannica. The adult letters are the evidence used for the score, and they do not clear the bar."}
  coder_notes: "Coder's call: A stays below the bar. The 1882 Maker sentence is one private letter. B stays unknown. The poems were not scored. She would not plot."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Amherst family. Father a lawyer and college treasurer.", certainty: 0.7, cites: [{source: S1, locator: "Amherst"}], how_known: "Britannica. Context only."}
  religious_heritage_by_birth: {value: "Evangelical Calvinist household, in Britannica's account.", certainty: 0.7, cites: [{source: S1, locator: "evangelical Calvinism"}], how_known: "Britannica. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1858-1865", certainty: 0.7, cites: [{source: S1, locator: "1858"}, {source: S1, locator: "seven years"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 27, certainty: 0.7, cites: [{source: S1, locator: "1830"}, {source: S1, locator: "1858"}], how_known: "1858 minus 1830 (P30). The day is not needed for the year."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No statement was scored at 3 or 4.", certainty: 0.7, cites: [{source: S3, locator: "Maker"}], how_known: "The letters read."}
  worldview_during_major_work: {value: "The 1862 letter falls inside the fascicle years. The 1882 letter is after them. No change of view between those letters was scored, and neither letter cleared the bar.", certainty: 0.5, cites: [{source: S3, locator: "1862"}, {source: S3, locator: "1882"}], how_known: "The letters."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The poems use hymn and ballad measures. That is verse form, not a formal system.", certainty: 0.5, cites: [{source: S1, locator: "hymns and ballads"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "Amherst Academy"}], how_known: "Lane B only."}
  circle_present: {value: "unclear", rationale: "The Maker sentence does not identify the Maker with the earth. It did not clear the bar.", certainty: 0.5, cites: [{source: S3, locator: "gave us this remarkable earth"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. A Maker sentence that stays below the bar is not the mid-basin shape."
  notes: "The letters are Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "The 1862 letter says the family is religious, except her. Britannica says she did not join the Amherst church."
    cites: [{source: S3, locator: "religious, except me"}, {source: S1, locator: "First Congregational Church"}]
  conformity_pressure:
    level: unknown
    evidence: "Britannica describes a revival in 1857 and 1858 that renewed pressure to convert. It does not document a sanction for her refusal."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 286"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The birth day and the death day are on Britannica. The Poetry Foundation gives the years."
    - "The letters were read on Wikisource. The Johnson edition was not compared."
    - "Britannica says her mature religious views elude specification. That sentence is the encyclopedia's, and it was not scored as her words."
  open_questions:
    - "A second letter, or a letter she published, that places the Maker. That could move A."
    - "A sentence of hers, outside the poems, on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Editors"
    citation: "Emily Dickinson. Britannica Kids, Scholars. Born 10 December 1830, Amherst. Died 15 May 1886, Amherst. Fascicles from summer 1858. https://kids.britannica.com/scholars/article/Emily-Dickinson/30338"
    url: "https://kids.britannica.com/scholars/article/Emily-Dickinson/30338"
    accessed: 2026-12-26
    reliability_note: "The Britannica scholars article. The Top Questions box was not used."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, religion_conformity]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Poetry Foundation"
    citation: "Emily Dickinson. Poetry Foundation. 1830-1886. Died in Amherst in 1886. Fascicles found after her death. First selection, 1890. https://www.poetryfoundation.org/poets/emily-dickinson"
    url: "https://www.poetryfoundation.org/poets/emily-dickinson"
    accessed: 2026-12-26
    reliability_note: "The Poetry Foundation poet page."
    source_quality: "reference entry"
    used_for: [basics, contribution]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Emily Dickinson"
    year: 1894
    citation: "Dickinson, Emily. Letters, in The Life and Letters of Emily Dickinson. Wikisource. Letter to Higginson, April 1862: 'They are religious, except me.' Letter to the Norcross cousins, November 1882: 'cherished by our Maker.' https://en.wikisource.org/wiki/The_Life_and_Letters_of_Emily_Dickinson/Letters_of_Emily_Dickinson"
    url: "https://en.wikisource.org/wiki/The_Life_and_Letters_of_Emily_Dickinson/Letters_of_Emily_Dickinson"
    accessed: 2026-12-26
    reliability_note: "A web transcription of the 1894 letters. She did not publish these letters. The printed Johnson text was not compared."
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

# Emily Dickinson

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Emily Dickinson was born on 10 December 1830 in Amherst and died there on 15 May 1886 [S1]. She began assembling the fascicles in 1858 [S1]. In 1882 she wrote that she believed they would be cherished by their Maker, the One who gave the earth [S3]. That is one private letter. A stays below the bar. B stays unknown. She would not plot. The chart image was not redrawn.

## Life and work

Amherst, the fascicles, and the poems published after her death [S1] [S2].

## Contribution and impact

The span used is 1858 to 1865. The coarse band is 19c.

## Childhood and education

Amherst Academy and one year at Mount Holyoke [S1]. The early faith Britannica names is evangelical Calvinism [S1].

## Adult working worldview

The 1862 letter says the family is religious, except her [S3]. The 1882 letter names a Maker [S3]. A stays below the bar. B stays unknown. She would not plot.

## Heritage (context only)

The household faith is context only [S1].

## Timing

She was 27 in 1858 [S1].

## Lane B notes (labeled belief model)

The poems use hymn measures [S1]. No circle was scored. Belief, not a finding.

## Open questions

A second letter that places the Maker.

## Research log

- 2026-12-26: Read Britannica scholars, the Poetry Foundation page, and the Wikisource letters. The 1882 Maker sentence was found and left below the bar, because it is one private letter. The poems were not scored. A stays below the bar. B stays unknown. The chart image was not redrawn.
- 2026-12-31: Re-read letter 785. The Maker sentence is still one private letter. A stays below the bar.
