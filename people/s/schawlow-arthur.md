---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel autobiographical note. A BELOW_THRESHOLD: interview quotations on an archive page say he is a fairly orthodox Protestant, and they do not say where God is. B 3 at 0.5 from the laser work (P35). Would not plot. Draft, not reviewed."}

identity:
  id: schawlow-arthur
  display_name: "Arthur Schawlow"
  roster:
    canonical_name: "Arthur Schawlow"
    rank: 486
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Arthur L. Schawlow", certainty: 0.7, cites: [{source: S1, locator: "Arthur L. Schawlow"}], how_known: "The Nobel autobiographical note. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1921-05-05", certainty: 0.7, cites: [{source: S1, locator: "May 5, 1921"}], how_known: "The Nobel note. One source."}
    place: {value: "Mount Vernon, New York", modern_name: "Mount Vernon, New York, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Mount Vernon"}], how_known: "The Nobel note. One source."}
  death:
    date: {value: "1999-04-28", certainty: 0.7, cites: [{source: S1, locator: "April 28, 1999"}], how_known: "The Nobel page note. One source."}
    place: {value: UNKNOWN, how_known: "The page does not name the place of death."}
  first_lasting_contribution_year: {value: 1958, certainty: 0.7, cites: [{source: S1, locator: "1957 and 1958"}], how_known: "The Nobel note. One source."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "1958 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "New York"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Stanford"}], how_known: "Bell Labs and Stanford. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "I"}], how_known: "The Nobel note is in his voice."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Microwave Spectroscopy"}], how_known: "The book named is in English."}
  occupations: {value: ["physicist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "professor of physics"}], how_known: "The Nobel note."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["laser", "optical maser", "laser spectroscopy"], certainty: 0.7, cites: [{source: S1, locator: "1958"}, {source: S1, locator: "lasers"}], how_known: "From the 1958 optical maser work to the later laser spectroscopy. The coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "The optical maser, later called the laser, worked out with Charles Townes in 1957 and 1958", year: 1958, kind: theory, lasting: "The Nobel note says they worked out what would be needed to extend the maser to optical wavelengths.", certainty: 0.7, cites: [{source: S1, locator: "optical maser"}], how_known: "The Nobel note."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physics, 1981", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page."}
  major_works:
    - {value: "Microwave Spectroscopy, with Charles Townes", year: 1955, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1955"}], how_known: "The Nobel note."}
  honours:
    - {value: "Nobel Prize in Physics", year: 1981, certainty: 0.7, cites: [{source: S1, locator: "Nobel"}], how_known: "The Nobel page."}
  definition_fit: {value: "clearly meets", rationale: "The optical maser work is lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S1, locator: "laser"}], how_known: "The Nobel note."}

childhood:
  family_religion: {value: "An Optica article says the Schawlows raised their son and his sister as Protestants, and that he learned at 17 that his father was Jewish.", certainty: 0.7, cites: [{source: S3, locator: "raised their son"}], how_known: "The Optica article. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated beyond the Protestant upbringing."}
  parents_and_household:
    - {value: "His father had come from Riga. His mother was Canadian.", certainty: 0.7, cites: [{source: S1, locator: "Riga"}], how_known: "The Nobel note."}
  household_circumstances: {value: "The family moved to Toronto in 1924.", certainty: 0.7, cites: [{source: S1, locator: "Toronto"}], how_known: "The Nobel note."}
  schooling:
    - {value: "Vaughan Road Collegiate Institute, high school, 1932-1937.", stage: "grammar or secondary school", years: "1932-1937", certainty: 0.7, cites: [{source: S1, locator: "Vaughan Road"}], how_known: "The Nobel note."}
    - {value: "University of Toronto, mathematics and physics, graduated 1941.", stage: university, years: "to 1941", certainty: 0.7, cites: [{source: S1, locator: "1941"}], how_known: "The Nobel note."}
  early_mathematics: {value: UNKNOWN, how_known: "The Toronto scholarship was for mathematics and physics. The level before about 18 is not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "As a boy he read nearly everything the library could provide on electrical, mechanical, and astronomical subjects.", certainty: 0.7, cites: [{source: S1, locator: "as a boy"}], how_known: "The Nobel note."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Toronto"}], how_known: "Inferred. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1958", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "The dated optical maser year used for the span."}
  nominal_affiliations:
    - {value: "An archive page quotes him as saying he joined the Methodist Church in Paradise, California.", certainty: 0.5, cites: [{source: S2, locator: "Methodist Church"}], how_known: "The archive page quotes a 1996 oral history. Held at 0.5 because the oral history itself was not opened."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Checked the Nobel note, the Optica article, and the archive page. The archive page quotes him as a fairly orthodox Protestant who hopes orthodox Christianity is true. The oral history was not opened. The code stays below the bar.", note: "CHRIST is the lead."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The quoted interview. Not scored, because the oral history was not opened."}
    - {code: JUDA, reason: "The father's background. Not his adult affiliation."}
    - {code: ATHE, reason: "Against the quoted Protestant sentences."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The archive page quotes him as a fairly orthodox Protestant, and as saying the world is too wonderful to have just happened. Those sentences do not say where God is. The oral history was not opened. The evidence stays below the bar.", note: "The quoted interview sentences were the passages checked."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "1958"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the laser work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the optical maser is read as an exceptionless account of that radiation, B is 4. The Nobel note does not say that.", cites: [{source: S1, locator: "optical maser"}]}], rationale: "Leans LIO, from the work alone: the maser principles are extended to optical wavelengths. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The laser work is one physical system. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A stays below the bar, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "I'm a fairly orthodox Protestant."
      cites: [{source: S2, locator: "fairly orthodox Protestant"}]
      context: "Quoted on the archive page from the 1996 Bancroft oral history."
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "The oral history was not opened. Not scored as a locus."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay below the bar. The interview quotations were not opened in the oral history. Coder's call: B 3 at 0.5 from the laser work. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The Optica article says his father was Jewish. That is heritage, and it is not used as a worldview code."}
  religious_heritage_by_birth: {value: "Raised Protestant, according to the Optica article.", certainty: 0.7, cites: [{source: S3, locator: "Protestants"}], how_known: "The Optica article. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1958", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 37, certainty: 0.7, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1958"}], how_known: "1958 minus 1921."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The quoted Protestant sentences are from later interviews. No locus sentence was opened.", certainty: 0.5, cites: [{source: S2, locator: "fairly orthodox Protestant"}], how_known: "The archive page."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work extends maser principles to optical wavelengths.", certainty: 0.7, cites: [{source: S1, locator: "shorter wavelengths"}], how_known: "The Nobel note. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1941"}], how_known: "The physics degree is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No opened sentence of his identifies a God with the world, or denies one.", certainty: 0.5, cites: [{source: S2, locator: "the archive page"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A laser with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The laser work is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_protestant
    detail: "An archive page quotes him as a fairly orthodox Protestant who joined a Methodist church."
    cites: [{source: S2, locator: "fairly orthodox Protestant"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The quoted affiliation is recorded. No second document was compared."

institutions:
  - {value: "University of Toronto", role: "student, then graduate student", kind: university, years: "to 1941 and after 1945", certainty: 0.7, cites: [{source: S1, locator: "University of Toronto"}], how_known: "The Nobel note."}
  - {value: "Bell Telephone Laboratories", role: "physicist", kind: commercial, years: "1951-1961", certainty: 0.7, cites: [{source: S1, locator: "Bell Telephone Laboratories"}], how_known: "The Nobel note."}
  - {value: "Stanford University", role: "professor of physics", kind: university, years: "from 1961", certainty: 0.7, cites: [{source: S1, locator: "Stanford"}], how_known: "The Nobel note."}
collaborators:
  - {value: "Charles Townes, collaborator on the optical maser", relation: collaborator, roster_id: townes-charles, certainty: 0.7, cites: [{source: S1, locator: "Charles Townes"}], how_known: "The Nobel note. The roster id is in person_ids.csv."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 486"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Nobel autobiographical note."
    - "The Protestant quotations were read on an archive compilation page. The oral history was not opened."
    - "The death place was not on the page."
  open_questions:
    - "The Bancroft oral history, opened. That could score A or the code."

sources:
  - id: S1
    type: primary
    kind: "institutional page"
    author: "Arthur L. Schawlow"
    citation: "Schawlow, Arthur L. Biographical. NobelPrize.org. Born Mount Vernon, 5 May 1921. Died 28 April 1999. Optical maser, 1957-1958. https://www.nobelprize.org/prizes/physics/1981/schawlow/biographical/"
    url: "https://www.nobelprize.org/prizes/physics/1981/schawlow/biographical/"
    accessed: 2026-12-26
    reliability_note: "His Nobel autobiographical note, with a later death line. Used for the life and the work."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: secondary
    kind: other
    author: "Adherents.com, archive copy"
    citation: "Adherents.com. 'The religion of Arthur Schawlow.' Archive copy of 15 September 2015. Quotes from Denis Brian, The Voice of Genius (1995), and the 1996 Bancroft oral history. https://web.archive.org/web/20150915014830/http://www.adherents.com/people/ps/Arthur_Schawlow.html"
    url: "https://web.archive.org/web/20150915014830/http://www.adherents.com/people/ps/Arthur_Schawlow.html"
    accessed: 2026-12-26
    reliability_note: "A compilation page. Used for the quoted interview sentences. The underlying interviews were not opened, so A stays below the bar."
    source_quality: "other"
    used_for: [worldview, religion_conformity]
  - id: S3
    type: secondary
    kind: "journal article"
    author: "Patricia Daukantas"
    citation: "Daukantas, Patricia. 'Credible (and Edible) Lasers: The Life of Arthur L. Schawlow.' Optics & Photonics News, May 2011. https://www.optica-opn.org/home/articles/volume_22/issue_5/features/credible_(and_edible)_lasers_the_life_of_arthur_l/"
    url: "https://www.optica-opn.org/home/articles/volume_22/issue_5/features/credible_(and_edible)_lasers_the_life_of_arthur_l/"
    accessed: 2026-12-26
    reliability_note: "A magazine biography. Used for the childhood religion."
    source_quality: "other"
    used_for: [childhood, heritage]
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

# Arthur Schawlow

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Arthur L. Schawlow was born on 5 May 1921 in Mount Vernon and died on 28 April 1999 [S1]. With Charles Townes he worked out the optical maser [S1]. An archive page quotes him as a fairly orthodox Protestant [S2]. A stays below the bar. B is 3 at 0.5 from the laser work. He would not plot. The chart image was not redrawn.

## Life and work

Mount Vernon, Toronto, Bell Labs, and Stanford [S1].

## Contribution and impact

The span used is 1958. The coarse band is 20c_late.

## Childhood and education

Toronto schools and the University of Toronto [S1]. The Optica article says he was raised Protestant [S3].

## Adult working worldview

The quoted Protestant sentences do not place God. A stays below the bar. B is 3 at 0.5 from the laser work. He would not plot.

## Heritage (context only)

The Optica article says he was raised Protestant [S3]. Context only.

## Timing

The age at the first lasting work is 37. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work extends maser principles [S1]. No circle was scored. Belief, not a finding.

## Open questions

The Bancroft oral history, opened.

## Research log

- 2026-12-26: Read the Nobel autobiographical note, the Optica article, and the archive compilation page. The oral history was not opened.
