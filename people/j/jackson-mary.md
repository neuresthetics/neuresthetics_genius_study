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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Daily Press obituary. It says she was a member of Bethel AME Church and that the funeral was held there. Membership is not a sentence of hers on God. A circulating line, 'I am a Christian with room to spare,' had no source on the page that carried it, and it was not used. A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the NASA biography by Margot Lee Shetterly and the NASA history page. Church membership from The Christian Recorder. A UNKNOWN: no sentence of hers on God was read. B UNKNOWN: the boundary-layer reports were not opened, and the NASA pages do not state a new result about nature. Would not plot. Draft, not reviewed."}

identity:
  id: jackson-mary
  display_name: "Mary Jackson"
  roster:
    canonical_name: "Mary Jackson"
    rank: 356
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: engineering
    field_bucket: invention / engineering
  full_name: {value: "Mary Winston Jackson", certainty: 0.7, cites: [{source: S1, locator: "Mary Winston Jackson"}], how_known: "The NASA biography. One source. The history page gives Mary Winston Jackson as well."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Mary W. Jackson", kind: other, cites: [{source: S1, locator: "Mary W. Jackson"}]}

basics:
  birth:
    date: {value: "1921-04-09", certainty: 0.7, cites: [{source: S1, locator: "April 9, 1921"}], how_known: "The NASA biography. One source."}
    place: {value: "Hampton, Virginia", modern_name: "Hampton, Virginia, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Hampton, VA"}], how_known: "The NASA biography. One source."}
  death:
    date: {value: "2005-02-11", certainty: 0.7, cites: [{source: S1, locator: "February 11, 2005"}], how_known: "The NASA biography. One source. The history page gives the same day."}
    place: {value: "Hampton, Virginia", modern_name: "Hampton, Virginia, United States", certainty: 0.7, cites: [{source: S2, locator: "Hampton"}], how_known: "The NASA history page. One source."}
  first_lasting_contribution_year: {value: 1958, certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "The NASA biography dates her first coauthored report to 1958. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "1958 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Hampton"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Langley"}], how_known: "Langley. The United States is North America."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "she"}], how_known: "The biography uses she."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "research reports"}], how_known: "The reports named are in English."}
  occupations: {value: ["mathematician", "aerospace engineer"], certainty: 0.7, cites: [{source: S1, locator: "Mathematician and Engineer"}], how_known: "The NASA biography."}

contribution:
  primary_domain: engineering
  era_bucket: 20c_late
  fields: {value: ["boundary layer", "supersonic flow", "aerospace engineering"], certainty: 0.7, cites: [{source: S1, locator: "1958"}, {source: S2, locator: "1975"}], how_known: "From the 1958 report to the 1975 count of twelve publications. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "NACA and NASA reports on boundary-layer effects on aerospace vehicles at supersonic speeds", year: 1958, kind: work, lasting: "The history page says her specialty was boundary layer effects on aerospace vehicle configurations at supersonic speeds, and that by 1975 she had authored or coauthored twelve technical publications.", certainty: 0.7, cites: [{source: S2, locator: "boundary layer effects"}, {source: S2, locator: "1975"}], how_known: "The NASA history page. The reports themselves were not opened."}
  evidence_of_impact:
    - {value: "The NASA biography says that in 1958 she became NASA's first black female engineer.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "first black female engineer"}], how_known: "The NASA biography."}
    - {value: "Apollo Group Achievement Award", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Apollo Group Achievement Award"}], how_known: "The NASA biography. The year is not given."}
  major_works:
    - {value: "Effects of Nose Angle and Mach Number on Transition on Cones at Supersonic Speeds", year: 1958, kind: "paper or paper series", certainty: 0.7, cites: [{source: S1, locator: "Effects of Nose Angle"}], how_known: "The NASA biography. The report was not opened."}
  honours:
    - {value: "Apollo Group Achievement Award", certainty: 0.7, cites: [{source: S1, locator: "Apollo Group Achievement Award"}], how_known: "The NASA biography. The year is not given."}
    - {value: "Langley's Volunteer of the Year", year: 1976, certainty: 0.7, cites: [{source: S1, locator: "1976"}], how_known: "The NASA biography."}
  definition_fit: {value: "clearly meets", rationale: "The boundary-layer reports are lasting original engineering work. NASA records the first-engineer mark and the later publications.", certainty: 0.7, cites: [{source: S2, locator: "12 NACA and NASA technical publications"}], how_known: "The NASA history page."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The NASA pages do not name the household religion. A later church membership is adult and is not used here."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated on the pages used."}
  parents_and_household: []
  household_circumstances: {value: "A native of Hampton, Virginia.", certainty: 0.7, cites: [{source: S1, locator: "native of Hampton"}], how_known: "The NASA biography."}
  schooling:
    - {value: "George P. Phenix Training School, graduated with honors.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S2, locator: "Phenix Training School"}], how_known: "The NASA history page."}
    - {value: "Hampton Institute, bachelor of science in mathematics and physical sciences, 1942.", stage: university, years: "to 1942", certainty: 0.7, cites: [{source: S1, locator: "1942"}], how_known: "The NASA biography."}
  early_mathematics: {value: UNKNOWN, how_known: "The NASA pages give the 1942 degree and do not state the level reached before about 18."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "The 1942 degree included physical sciences.", certainty: 0.7, cites: [{source: S1, locator: "Physical Sciences"}], how_known: "The NASA biography."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Hampton"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1958-1975", certainty: 0.7, cites: [{source: S1, locator: "1958"}, {source: S2, locator: "1975"}], how_known: "From the 1958 report to the 1975 count of twelve publications. She left engineering in 1979 and died in 2005."}
  nominal_affiliations:
    - {value: "Member of Bethel AME Church, Hampton, Virginia.", certainty: 0.7, cites: [{source: S3, locator: "Bethel AME Church"}], how_known: "The Christian Recorder. One source. Membership is not a worldview code."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not say how science stands to religion."}
  primary_system: {value: UNKNOWN, how_known: "Checked the two NASA pages and The Christian Recorder. The Recorder says she was a member of Bethel AME Church. Membership is not a confession of hers. No sentence of hers on God was read."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Church membership is recorded. Her own confession was not read. Not scored."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked the NASA biography, the NASA history page, and The Christian Recorder. None quotes a sentence of hers that says where God is, or that there is no God. A later children's article that says God gave her a mind is the magazine's sentence, not hers, and was not used. The 2005 obituary records church membership and the funeral at Bethel AME Church. Membership is not a locus.", cites: [{source: S5, locator: "Bethel AME Church"}]}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The NASA pages name reports on boundary-layer effects. Those reports were not opened. The pages do not state a new theory or result about nature in her words. Katherine Johnson's trajectory work was held not to be a scientist contribution for the same kind of applied calculation. B stays unknown."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "She would not plot."}
  statements:
    - text: "We have to do something like this to get them interested in science."
      cites: [{source: S1, locator: "get them interested in science"}]
      context: "Quoted by the NASA biography from a local newspaper article, on the science club at the King Street Community Center."
      axes: []
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "The newspaper was not opened. The sentence is about science teaching. It is not a locus or a cause score."
  changes_over_life: []
  coder_notes: "Coder's call: A, B, and the code stay unknown. Church membership is not a locus. The reports were not opened, so B is not inferred. She would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The NASA pages describe her as a black engineer and as NASA's first black female engineer.", certainty: 0.7, cites: [{source: S1, locator: "first black female engineer"}], how_known: "The NASA biography. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1958-1975", certainty: 0.7, cites: [{source: S1, locator: "1958"}, {source: S2, locator: "1975"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 37, certainty: 0.7, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1958"}], how_known: "1958 minus 1921."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A and B are unknown.", certainty: 0.7, cites: [{source: S1, locator: "the biography"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "Church membership is recorded. No sentence of hers on God was read for the span.", certainty: 0.7, cites: [{source: S3, locator: "Bethel AME Church"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work measures the boundary layer of air around a body in flow.", certainty: 0.7, cites: [{source: S2, locator: "boundary layer"}], how_known: "The NASA history page. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "The engineering promotion is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of hers was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the biography"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. An engineer with both axes unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The reports are Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_protestant
    detail: "The Christian Recorder says she was a member of Bethel AME Church, Hampton, Virginia."
    cites: [{source: S3, locator: "Bethel AME Church"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in her working years."
  practice_gap:
    gap: unknown
    evidence: "Membership is recorded. No adult text of hers was compared with that membership."

institutions:
  - {value: "Hampton Institute", role: "student, bachelor's 1942", kind: university, years: "to 1942", certainty: 0.7, cites: [{source: S1, locator: "Hampton Institute"}], how_known: "The NASA biography."}
  - {value: "NACA Langley Memorial Aeronautical Laboratory", role: "West Area Computing, then engineer", kind: "research institute", years: "from 1951", certainty: 0.7, cites: [{source: S1, locator: "1951"}], how_known: "The NASA biography."}
  - {value: "NASA Langley Research Center", role: "aerospace engineer, then Federal Women's Program Manager", kind: "research institute", years: "1958-1985", certainty: 0.7, cites: [{source: S1, locator: "Retired from NASA: 1985"}], how_known: "The NASA biography."}
collaborators:
  - {value: "Dorothy Vaughan, supervisor of West Area Computing", relation: "mentor or employer", roster_id: vaughan-dorothy, certainty: 0.7, cites: [{source: S1, locator: "Dorothy Vaughan"}], how_known: "The NASA biography. The roster id is in person_ids.csv."}
  - {value: "Kazimierz Czarnecki, engineer who offered the tunnel work", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Kazimierz Czarnecki"}], how_known: "The NASA biography. No roster id was checked."}
  - {value: "Katherine Johnson, later West Computing colleague named by the Recorder", relation: collaborator, roster_id: johnson-katherine, certainty: 0.5, cites: [{source: S3, locator: "Katherine Johnson"}], how_known: "The Christian Recorder names Johnson among West Computing alumni. The NASA biography used here does not. Held at 0.5."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 356"}], how_known: "The study roster. The roster note records a field tie: one model listed mathematics-engineering, and the engineering identification is the one used here."}
  controversies:
    - {value: "The NASA biography records the segregated classroom permission and the later demotion to the Federal Women's Program.", certainty: 0.7, cites: [{source: S1, locator: "special permission"}], how_known: "The NASA biography."}
  data_quality_flags:
    - "Life facts rest on two NASA pages by or following Margot Lee Shetterly."
    - "The 1958 report was not opened."
    - "Church membership rests on The Christian Recorder, which compiles NASA profiles and obituaries."
    - "A children's magazine sentence about God was not used."
  open_questions:
    - "A sentence of hers on God. That could score A."
    - "The 1958 report, opened, if it states a result about nature. That could bear on B."

sources:
  - id: S1
    type: secondary
    kind: "institutional page"
    author: "Margot Lee Shetterly"
    citation: "NASA. 'Mary W. Jackson.' Biography by Margot Lee Shetterly. Born 9 April 1921, Hampton. Died 11 February 2005. Hired 1951. First black female engineer, 1958. Retired 1985. https://www.nasa.gov/people/mary-w-jackson-biography/"
    url: "https://www.nasa.gov/people/mary-w-jackson-biography/"
    accessed: 2026-12-26
    reliability_note: "A NASA biography. One source for the life facts, so those stay at 0.7. Used for the life and the work. Not used for a worldview score."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators, worldview]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "NASA"
    citation: "NASA. 'Mary W. Jackson.' History page, 25 May 2017. Boundary layer specialty. Twelve publications by 1975. Died in Hampton, 11 February 2005. https://www.nasa.gov/history/mary-w-jackson/"
    url: "https://www.nasa.gov/history/mary-w-jackson/"
    accessed: 2026-12-26
    reliability_note: "A NASA history page. Used for the specialty, the 1975 count, and the death place."
    source_quality: "other"
    used_for: [basics, contribution, childhood, timing]
  - id: S3
    type: secondary
    kind: other
    author: "The Christian Recorder"
    citation: "The Christian Recorder. 'Brilliance Revealed: In-Depth Profiles of the Women of Hidden Figures.' 7 January 2017. Mary Jackson was a member of Bethel AME Church, Hampton, Virginia. https://www.thechristianrecorder.com/articles/brilliance-revealed-in-depth-profiles-of-the-women-of-hidden-figures/"
    url: "https://www.thechristianrecorder.com/articles/brilliance-revealed-in-depth-profiles-of-the-women-of-hidden-figures/"
    accessed: 2026-12-26
    reliability_note: "A church newspaper compiling NASA profiles and obituaries. Used for church membership only. Not used for a locus score."
    source_quality: "other"
    used_for: [worldview, religion_conformity, collaborators]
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
  - id: S5
    type: secondary
    kind: other
    author: "Daily Press"
    citation: "Daily Press. Obituary of Mary Winston Jackson. Hampton, February 2005. Reprinted at https://www.legacy.com/us/obituaries/dailypress/name/mary-jackson-obituary?id=29565028"
    url: "https://www.legacy.com/us/obituaries/dailypress/name/mary-jackson-obituary?id=29565028"
    accessed: 2026-12-31
    reliability_note: "A newspaper obituary. Used for church membership and the funeral. Not used to score an axis."
    source_quality: "other"
    used_for: [worldview, religion_conformity]
---

# Mary Jackson

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Mary Winston Jackson was born on 9 April 1921 in Hampton and died on 11 February 2005 in Hampton [S1] [S2]. She became NASA's first black female engineer in 1958 and wrote reports on boundary-layer effects [S1] [S2]. No sentence of hers on God was read. A is unknown. B is unknown. She would not plot. The chart image was not redrawn.

## Life and work

Hampton, Hampton Institute, West Area Computing, and Langley [S1]. The Christian Recorder records membership at Bethel AME Church [S3].

## Contribution and impact

The span used starts at the 1958 report and ends at the 1975 count of twelve publications. The coarse band is 20c_late.

## Childhood and education

Phenix Training School and Hampton Institute [S2] [S1]. The household religion was not stated on the pages used.

## Adult working worldview

No sentence of hers on God was read. A is unknown. The reports were not opened. B is unknown. She would not plot.

## Heritage (context only)

The NASA biography describes her as NASA's first black female engineer [S1]. Context only.

## Timing

The age at the first lasting work is 37. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work measures a boundary layer [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of hers on God. The 1958 report, if it states a result about nature.

## Research log

- 2026-12-26: Read the NASA biography, the NASA history page, and The Christian Recorder. A children's magazine sentence about God was not used.
- 2026-12-31: Read the Daily Press obituary. Church membership. An unsourced Christian quotation was not used. A stays UNKNOWN.
