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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Mansel Davies's Royal Society memoir opening and a family interview printed by Gijs van Ginkel. Davies says the parents and grandparents were Roman Catholics. His daughter Mia says he stayed a Roman Catholic, with a period around 1930 when he gave it up, and that in 1938 he insisted the children go to church. Those are family and biographer reports, not a sentence of his that places God. A moves from unknown to below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel biographical note, the Nobel facts page, and the Britannica Kids scholars article. A UNKNOWN: no sentence of his on God was read. B 3 at 0.5 from the dipole and diffraction work (P35). Would not plot. Draft, not reviewed."}

identity:
  id: debye-peter
  display_name: "Peter Debye"
  roster:
    canonical_name: "Peter Debye"
    rank: 1113
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Petrus Josephus Wilhelmus Debye", certainty: 0.7, cites: [{source: S1, locator: "Petrus"}], how_known: "The Nobel biographical note. One source. Britannica gives the Dutch form Debije."}
  native_name: {value: "Petrus Josephus Wilhelmus Debije", certainty: 0.7, cites: [{source: S3, locator: "Debije"}], how_known: "The Britannica article. One source."}
  aliases:
    - {name: "Peter Debye", kind: other, cites: [{source: S3, locator: "Peter Debye"}]}

basics:
  birth:
    date: {value: "1884-03-24", certainty: 0.7, cites: [{source: S1, locator: "March 24, 1884"}], how_known: "The Nobel note. One source. Britannica gives the same day."}
    place: {value: "Maastricht, Netherlands", modern_name: "Maastricht, Netherlands", polity_then: "Netherlands", certainty: 0.7, cites: [{source: S1, locator: "Maastricht"}], how_known: "The Nobel note. One source."}
  death:
    date: {value: "1966-11-02", certainty: 0.7, cites: [{source: S1, locator: "November 2, 1966"}], how_known: "The Nobel page note. One source. Britannica gives the same day."}
    place: {value: "Ithaca, New York", modern_name: "Ithaca, New York, United States", certainty: 0.7, cites: [{source: S2, locator: "Ithaca"}], how_known: "The Nobel facts page. One source."}
  first_lasting_contribution_year: {value: 1912, certainty: 0.7, cites: [{source: S2, locator: "1912"}], how_known: "The Nobel facts page. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1912"}], how_known: "1912 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Netherlands"}], how_known: "The Netherlands is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.5, cites: [{source: S1, locator: "Zurich"}, {source: S1, locator: "Cornell"}], how_known: "Most of the prize work was in Europe. The Cornell years are later. Held at 0.5 because the places are mixed."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The Nobel note uses he."}
  languages_of_work: {value: [Dutch, German], certainty: 0.5, cites: [{source: S1, locator: "Physikalische Zeitschrift"}], how_known: "Inferred from the Dutch birth and the German editorship. Held at 0.5."}
  occupations: {value: ["physicist", "chemist", "professor"], certainty: 0.7, cites: [{source: S3, locator: "physical chemist"}], how_known: "Britannica."}

contribution:
  primary_domain: chemistry
  era_bucket: 20c_early
  fields: {value: ["dipole moments", "X-ray diffraction", "electrolytes"], certainty: 0.7, cites: [{source: S2, locator: "1912"}, {source: S3, locator: "1923"}], how_known: "From the 1912 dipole method to the 1923 electrolyte and Compton work. The coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "A method, dated 1912, to determine how electrical charges are distributed in a molecule", year: 1912, kind: method, lasting: "The Nobel facts page says the method became important in the mapping of molecular structures.", certainty: 0.7, cites: [{source: S2, locator: "1912"}], how_known: "The Nobel facts page."}
    - {value: "The use of powdered solids for X-ray study of crystal structures, dated 1916", year: 1916, kind: method, lasting: "Britannica says the method eliminated the difficult step of first preparing good crystals.", certainty: 0.7, cites: [{source: S3, locator: "1916"}], how_known: "The Britannica article."}
  evidence_of_impact:
    - {value: "Nobel Prize in Chemistry, 1936", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Nobel Prize"}], how_known: "The Nobel note."}
  major_works:
    - {value: "The dipole-moment studies and the powder diffraction method", year: 1912, kind: "paper or paper series", certainty: 0.7, cites: [{source: S2, locator: "1912"}, {source: S3, locator: "1916"}], how_known: "The Nobel facts page and Britannica. The papers were not opened."}
  honours:
    - {value: "Nobel Prize in Chemistry", year: 1936, certainty: 0.7, cites: [{source: S1, locator: "1936"}], how_known: "The Nobel note."}
  definition_fit: {value: "clearly meets", rationale: "The dipole and diffraction work is lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S3, locator: "Nobel Prize"}], how_known: "Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not name the household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: "Early education in the elementary and secondary schools of Maastricht.", certainty: 0.7, cites: [{source: S1, locator: "Maastricht"}], how_known: "The Nobel note."}
  schooling:
    - {value: "Aachen Institute of Technology, degree in electrical technology, 1905.", stage: university, years: "to 1905", certainty: 0.7, cites: [{source: S1, locator: "1905"}], how_known: "The Nobel note."}
    - {value: "University of Munich, Ph.D. in physics, 1908.", stage: university, years: "to 1908", certainty: 0.7, cites: [{source: S1, locator: "1908"}], how_known: "The Nobel note."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1912-1923", certainty: 0.7, cites: [{source: S2, locator: "1912"}, {source: S3, locator: "1923"}], how_known: "From the 1912 dipole method to the 1923 work named by Britannica."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not say how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Davies says the family were Roman Catholics. Mia says he stayed a Roman Catholic. Those are reports about him. No sentence of his was read that confesses the faith. CHRIST is the candidate and is not coded from these reports alone."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Family and biographer reports of Roman Catholic practice. No sentence of his. Not coded."}
    - {code: ATHE, reason: "Not stated."}
    - {code: AGNOS, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "Davies says the parents and grandparents were Roman Catholics. Mia says he stayed a Roman Catholic, that he gave it up around 1930, and that in 1938 he insisted the children go to church. Those reports describe affiliation and practice. They do not say where God is, or that there is no God.", note: "The family report is the evidence, and it is not his sentence."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S2, locator: "1912"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30). No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the dipole and diffraction work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the dipole method is read as an exceptionless account of those molecules, B is 4. The pages do not say that.", cites: [{source: S2, locator: "dipole moments"}]}], rationale: "Leans LIO, from the work alone: molecular charge distribution and crystal structure are measured by stated methods. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The dipole work is one physical system. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements:
    - text: "He stayed a Roman Catholic. That was very peculiar, since normally great scientists give up everything. There was a period that he gave it all up. But later he came back to it."
      cites: [{source: S5, locator: "He stayed a Roman Catholic"}]
      context: "Mia Debye, interviewed with the family, as printed by Gijs van Ginkel, 2006. She is describing her father."
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-31
      note: "A daughter's report. It cannot score A on its own."
  changes_over_life: []
  coder_notes: "Coder's call: A moves from unknown to below the bar. The Catholic reports are not his sentence. B is 3 at 0.5 from the dipole and diffraction work. He would not plot."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Britannica calls him a Dutch-born physical chemist. He took American citizenship in 1946, according to the Nobel note.", certainty: 0.7, cites: [{source: S3, locator: "Netherlands"}, {source: S1, locator: "1946"}], how_known: "Britannica and the Nobel note. Context only."}
  religious_heritage_by_birth: {value: "Davies says the parents and grandparents were Roman Catholics.", certainty: 0.7, cites: [{source: S6, locator: "They were all also Roman Catholics"}], how_known: "The Royal Society memoir. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1912-1923", certainty: 0.7, cites: [{source: S2, locator: "1912"}, {source: S3, locator: "1923"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 28, certainty: 0.7, cites: [{source: S1, locator: "1884"}, {source: S2, locator: "1912"}], how_known: "1912 minus 1884."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4. The B score is inferred from the work."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is unknown. The B score is inferred from the work.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "No sentence of his on God was read for the span.", certainty: 0.7, cites: [{source: S1, locator: "the note"}], how_known: "The pages read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work maps molecular charge distribution and crystal structure.", certainty: 0.7, cites: [{source: S2, locator: "molecular structures"}], how_known: "The Nobel facts page. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1908"}], how_known: "The doctorate is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S1, locator: "the note"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A dipole method with A unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The method is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages read do not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Aachen Institute of Technology", role: "student, then assistant", kind: university, years: "to 1905 and after", certainty: 0.7, cites: [{source: S1, locator: "Aachen"}], how_known: "The Nobel note."}
  - {value: "Cornell University", role: "professor of chemistry, then chairman", kind: university, years: "from 1940", certainty: 0.7, cites: [{source: S1, locator: "Cornell"}], how_known: "The Nobel note."}
collaborators:
  - {value: "Erich Huckel, coauthor of the 1923 electrolyte work", relation: collaborator, certainty: 0.7, cites: [{source: S3, locator: "Erich Huckel"}], how_known: "Britannica. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 1113"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on the Nobel note, the Nobel facts page, and one Britannica article."
    - "The papers were not opened."
    - "The main place of work is mixed, so the region is held at 0.5."
  open_questions:
    - "A sentence of his on God. The family reports do not score A."

sources:
  - id: S1
    type: secondary
    kind: "institutional page"
    author: "Nobel Foundation"
    citation: "NobelPrize.org. 'Peter Debye.' Biographical. Born Maastricht, 24 March 1884. Died 2 November 1966. https://www.nobelprize.org/prizes/chemistry/1936/debye/biographical/"
    url: "https://www.nobelprize.org/prizes/chemistry/1936/debye/biographical/"
    accessed: 2026-12-26
    reliability_note: "The Nobel biographical note, with a later death line. Used for the life."
    source_quality: "other"
    used_for: [identity, basics, contribution, childhood, timing, institutions, heritage]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "Nobel Foundation"
    citation: "NobelPrize.org. 'Peter Debye.' Facts. Dipole method, 1912. Died Ithaca. https://www.nobelprize.org/prizes/chemistry/1936/debye/facts/"
    url: "https://www.nobelprize.org/prizes/chemistry/1936/debye/facts/"
    accessed: 2026-12-26
    reliability_note: "The Nobel facts page. Used for the 1912 method and the death place."
    source_quality: "other"
    used_for: [basics, contribution, worldview, timing]
  - id: S3
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Peter Debye.' Britannica Kids, Scholars. Born 24 March 1884, Maastricht. Died 2 November 1966, Ithaca. Dipole moments. Powder diffraction, 1916. https://kids.britannica.com/scholars/article/Peter-Debye/29673"
    url: "https://kids.britannica.com/scholars/article/Peter-Debye/29673"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. Used for the work and the Dutch name."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, collaborators, heritage]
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
    author: "Gijs van Ginkel"
    citation: "van Ginkel, Gijs. Historical sources Debye 1935-1945. 2006. Family interview: Mia says he stayed a Roman Catholic. https://www.theochem.ru.nl/~pwormer/Historical%20sources%20Debye%201935-1945.pdf"
    url: "https://www.theochem.ru.nl/~pwormer/Historical%20sources%20Debye%201935-1945.pdf"
    accessed: 2026-12-31
    reliability_note: "A printed family interview. Mia's Catholic line is her report. Not used to score A."
    source_quality: "other"
    used_for: [worldview]
  - id: S6
    type: secondary
    kind: "journal article"
    author: "Mansel Davies"
    citation: "Davies, Mansel. 'Peter Joseph Wilhelm Debye, 1884-1966.' Biographical Memoirs of Fellows of the Royal Society 16 (1970): 175-232. 'They were all also Roman Catholics.' https://royalsocietypublishing.org/rsbm/article/doi/10.1098/rsbm.1970.0007/88097/Peter-Joseph-Wilhelm-Debye-1884-1966"
    url: "https://royalsocietypublishing.org/rsbm/article/doi/10.1098/rsbm.1970.0007/88097/Peter-Joseph-Wilhelm-Debye-1884-1966"
    accessed: 2026-12-31
    reliability_note: "The Royal Society memoir. The opening was read. The Catholic line is about the family. Context only."
    source_quality: "scholarly edition or monograph"
    used_for: [heritage, worldview]
---

# Peter Debye

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Peter Debye was born on 24 March 1884 in Maastricht and died on 2 November 1966 in Ithaca [S1] [S2]. In 1912 he developed a method for the distribution of charge in a molecule [S2]. Family reports say he stayed a Roman Catholic [S5]. That is not his sentence. A stays below the bar. B is 3 at 0.5 from the dipole and diffraction work. He would not plot. The chart image was not redrawn.

## Life and work

Maastricht, Aachen, Munich, and later Cornell [S1].

## Contribution and impact

The span used runs from 1912 to 1923. The coarse band is 20c_early.

## Childhood and education

Maastricht schools, Aachen, and Munich [S1]. Davies says the family were Roman Catholics [S6].

## Adult working worldview

Family reports describe Catholic practice [S5]. No sentence of his places or denies God. A stays below the bar. B is 3 at 0.5 from the dipole and diffraction work. He would not plot.

## Heritage (context only)

Britannica calls him Dutch-born. The Nobel note says he took American citizenship in 1946 [S3] [S1]. Context only.

## Timing

The age at the first lasting work is 28. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work maps molecular structure [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his on God. The family reports do not score A.

## Research log

- 2026-12-31: Read Davies's memoir opening and the family interview printed by van Ginkel. The Catholic reports are not his sentence. A moves to below the bar.
- 2026-12-26: Read the Nobel biographical note, the Nobel facts page, and the Britannica Kids scholars article. The papers were not opened.
