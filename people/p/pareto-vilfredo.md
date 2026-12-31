---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-31)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-31
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. The Mind and Society, chapter I, was read in an unofficial web copy of the English translation. He treats religious propositions as experimental facts and says miracle proofs have scientific value zero. He does not say where God is, or that there is no God. A stays UNKNOWN. B stays UNKNOWN: the laws named are uniformities of society, and he is not scored as a scientist from economics alone. Would not plot. Draft, not reviewed."}

identity:
  id: pareto-vilfredo
  display_name: "Vilfredo Pareto"
  roster:
    canonical_name: "Vilfredo Pareto"
    rank: 404
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: economics
    field_bucket: "social science"
  full_name: {value: "Vilfredo Pareto", certainty: 0.7, cites: [{source: S1, locator: "Vilfredo Pareto"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: "Vilfredo Pareto", certainty: 0.7, cites: [{source: S1, locator: "Vilfredo Pareto"}], how_known: "The roster name. An Italian form was not separately sourced."}
  aliases:
    - {name: "Pareto-Vilfredo", kind: "roster alias"}
    - {name: "Vilfredo-Pareto", kind: "roster alias"}

basics:
  birth:
    date: {value: "1848-07-15", certainty: 0.7, cites: [{source: S1, locator: "born July 15, 1848"}], how_known: "Britannica. One source."}
    place: {value: "Paris, France", modern_name: "Paris, France", polity_then: "French Second Republic", certainty: 0.7, cites: [{source: S1, locator: "Paris, France"}], how_known: "Britannica. One source."}
  death:
    date: {value: "1923-08-19", certainty: 0.7, cites: [{source: S1, locator: "died August 19, 1923"}], how_known: "Britannica. One source."}
    place: {value: "Geneva, Switzerland", modern_name: "Geneva, Switzerland", polity_then: "Switzerland", certainty: 0.7, cites: [{source: S1, locator: "Geneva, Switzerland"}], how_known: "Britannica. One source."}
  first_lasting_contribution_year: {value: 1896, certainty: 0.7, cites: [{source: S1, locator: "Cours d'économie politique (1896–97)"}], how_known: "Britannica: the Cours, 1896-97, includes the law of income distribution. A range counts from its start year (P12). One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1896"}], how_known: "Derived from first_lasting_contribution_year (1896) under P2."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Paris, France"}], how_known: "France is Western Europe in regions.csv."}
  region_of_work: {value: "Western Europe", certainty: 0.5, cites: [{source: S1, locator: "Lausanne, Switzerland"}, {source: S1, locator: "Florence"}], how_known: "Florence, then Lausanne and Geneva. Switzerland is Western Europe. Italy is Southern Europe. Held at 0.5 because the career crosses those regions. The Lausanne chair is the post named for the lasting economics."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Britannica uses he."}
  languages_of_work: {value: ["French", "Italian"], certainty: 0.5, cites: [{source: S1, locator: "Cours d'économie politique; Trattato di sociologia generale"}], how_known: "The named titles are French and Italian. The languages are inferred from the titles. Held at 0.5."}
  occupations: {value: ["economist", "sociologist", "engineer"], certainty: 0.7, cites: [{source: S1, locator: "economist and sociologist; engineer"}], how_known: "Britannica."}

contribution:
  primary_domain: economics
  era_bucket: 20c_early
  fields: {value: ["economics", "sociology"], certainty: 0.7, cites: [{source: S1, locator: "Pareto Optimum"}, {source: S1, locator: "circulation of elites"}], how_known: "Britannica. The dated window runs from 1896 to the Treatise in 1916. Most of those years fall in 20c_early."}
  lasting_original_contributions:
    - {value: "Cours d'économie politique, including the law of income distribution", year: 1896, kind: work, lasting: "Britannica: the Cours includes the law of income distribution, a pattern he claimed across societies.", certainty: 0.7, cites: [{source: S1, locator: "1896–97"}], how_known: "Britannica. One source."}
    - {value: "Pareto Optimum, in the Manual of Political Economy", year: 1906, kind: "concept or term", lasting: "Britannica: the Manual laid the foundation of modern welfare economics with the Pareto Optimum.", certainty: 0.7, cites: [{source: S1, locator: "Manuale d'economia politica (1906)"}], how_known: "Britannica."}
    - {value: "Treatise on General Sociology, including residues, derivations, and the circulation of elites", year: 1916, kind: work, lasting: "Britannica: the Treatise, his sociology, with the circulation of elites.", certainty: 0.7, cites: [{source: S1, locator: "Trattato di sociologia generale (1916)"}], how_known: "Britannica."}
  evidence_of_impact:
    - {value: "The Pareto Optimum and Pareto efficiency remain named tools in economics.", kind: "named after them", certainty: 0.7, cites: [{source: S1, locator: "Pareto Optimum"}], how_known: "Britannica."}
  major_works:
    - {value: "Cours d'économie politique", year: 1896, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1896–97"}], how_known: "Britannica."}
    - {value: "Manuale d'economia politica", year: 1906, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1906"}], how_known: "Britannica."}
    - {value: "Trattato di sociologia generale", year: 1916, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1916"}], how_known: "Britannica."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The income distribution, the optimum, and the Treatise are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "Pareto Optimum"}], how_known: "Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Britannica page does not name a family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Britannica says he was born in Paris and does not describe the childhood household."}
  schooling:
    - {value: "University of Turin, mathematics and physics, graduated 1869.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "University of Turin (1869)"}], how_known: "Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "Britannica names mathematics and physics at Turin, graduating in 1869. That is after about 18. The before-18 level is not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Mathematics and physics at Turin are named. Proof practice before 18 is not stated."}
  early_science_exposure:
    - {value: "Mathematics and physics at the University of Turin.", year: 1869, certainty: 0.7, cites: [{source: S1, locator: "1869"}], how_known: "Britannica. Age 21, so this is not childhood exposure. Recorded because the page names it."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1896-1916", certainty: 0.7, cites: [{source: S1, locator: "1896; 1916"}], how_known: "Same span as timing.major_work_period. From the Cours to the Treatise."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "Experience is powerless against faith, and faith against experience. Each is confined to its own domain. Religious propositions are studied as experimental facts.", certainty: 0.5, cites: [{source: S2, locator: "§7; §43"}], how_known: "The Mind and Society, chapter I, read in an unofficial web copy of the English translation. Not 0.7: the Italian was not opened, and the web copy is unofficial."}
  primary_system: {value: UNKNOWN, how_known: "The Treatise studies religion from the outside. No sentence read says he believes in God, or that there is no God. The example of John the unbeliever is a figure in an argument, not his confession (P42)."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Not scored: no first-person denial of God was read. Treating miracle proofs as scientifically empty is a claim about proofs."}
    - {code: AGNOS, reason: "Not stated."}
    - {code: EMPIR, reason: "Lead for the method: he says he intends to remain in the logico-experimental field. A method is not a metaphysics of God."}
    - {code: CHRIST, reason: "Not stated."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Checked Britannica, and Mind and Society chapter I, sections 7, 17, 43, and 49. He treats theologies as experimental facts. He does not say where God is, or that there is no God. John the unbeliever is an example in the argument, not his sentence."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the listed lasting contributions are economics and sociology, not a theory of physical or natural systems. Turin physics is schooling, not a listed lasting contribution. Section 40 speaks of laws as uniformities of society. Section 49 says miracle proofs have scientific value zero. That is a claim about proofs, not a statement that physical events have no exceptions. B stays unknown."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored."}
    D_authority: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S2, locator: "§17; §43"}], how_known: "He says he intends to remain absolutely in the logico-experimental field, and that experience is powerless against faith and faith against experience, each confined to its own domain. Observation and logic decide experimental questions. Faith keeps a domain of its own. That is two domains, which would be D 2, or a lean to observation with a limited religious domain, which would be D 3. Held at 0.5 because the English is an unofficial web copy and the alternative is named. Not used for the chart: A and B are not scored.", alternatives: [{value: 2, note: "If faith's own domain is a second authority that observation may not overrule, D is 2.", cites: [{source: S2, locator: "each is confined to its own domain"}]}, {value: BELOW_THRESHOLD, note: "If the sentences are only a method for this book, D stays below the bar.", cites: [{source: S2, locator: "I intend to remain absolutely in that field"}]}], rationale: "Leans to observation and logic for questions of fact. Faith is left a domain of its own. Not D 4."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A and B are UNKNOWN, so the test cannot be applied (P19).", note: "He would not plot."}
  statements:
    - text: "Viewed from the outside without regard to any intrinsic merit with which they may be credited by faith, all such propositions and theories are experimental facts, and as experimental facts we are here obliged to consider and examine them."
      cites: [{source: S2, locator: "§7"}]
      date: "1916"
      context: "The Mind and Society, chapter I, on theories, theologies, and cosmogonies. English translation."
      axes: [D_authority]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Unofficial web copy of the English. The Italian was not opened. One TODO: map the section to a printed edition."
    - text: "In the sphere of proof, experience is powerless as against faith, and faith as against experience, with the result that each is confined to its own domain."
      cites: [{source: S2, locator: "§43"}]
      date: "1916"
      context: "The same chapter, on proofs. The next sentences use John, an unbeliever, as an example."
      axes: [D_authority, A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "John the unbeliever is a figure in the argument, not Pareto's confession."
    - text: "All the same, the man who examines such facts without the assistance of faith fails to notice any great difference in them: for him they have exactly the same scientific value, to wit, zero."
      cites: [{source: S2, locator: "§49"}]
      date: "1916"
      context: "On the proofs offered by religions, including Christian and pagan miracles."
      axes: [B_cause, D_authority]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "A claim about the scientific value of miracle proofs. Not scored as a statement that events have no exceptions."
  changes_over_life: []
  coder_notes: "Coder's call: A and B stay unknown. The experimental method does not place or deny God, and it does not state a law of physical events. D is scored and does not put him on the chart. He would not plot. He is not scored as a scientist from the economics."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Italian. Born in Paris.", certainty: 0.7, cites: [{source: S1, locator: "Italian economist; Paris"}], how_known: "Britannica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1896-1916", certainty: 0.7, cites: [{source: S1, locator: "1896; 1916"}], how_known: "From the Cours to the Treatise."}
  age_at_first_lasting_contribution: {value: 48, certainty: 0.7, cites: [{source: S1, locator: "1848; 1896"}], how_known: "1896 minus 1848."}
  first_evidence_of_lio_type_views: {value: "1916", certainty: 0.5, cites: [{source: S2, locator: "§17"}], how_known: "D 3 rests on the 1916 Treatise. Earlier works were not read, so the year is capped at 0.5. Note: earlier works not read."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "The 1916 Treatise falls at the end of 1896-1916.", certainty: 0.5, cites: [{source: S2, locator: "1916"}], how_known: "The Treatise year is from Britannica. Earlier works not read."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No sentence read places or denies God."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The economics uses mathematical tools. That is a method in the work, not a scored geometric form of nature.", certainty: 0.5, cites: [{source: S1, locator: "mathematical tools"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "mathematics and physics"}], how_known: "Turin mathematics. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence read identifies a God with the world, or denies one.", certainty: 0.5, cites: [{source: S2, locator: "§43"}], how_known: "The Treatise. Lane B only."}
  reading: "Lane B, as belief, not a finding. An experimental method is not the labeled circle. The fear hypothesis is not applied."
  notes: "The economics and the sociology are Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation in his own words."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "University of Lausanne", role: "chair of political economy", years: "from 1893", kind: university, certainty: 0.7, cites: [{source: S1, locator: "1893"}], how_known: "Britannica."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 404"}], how_known: "The study roster."}
  controversies:
    - {value: "Britannica notes that his theory of the elite has sometimes been associated with fascism.", certainty: 0.7, cites: [{source: S1, locator: "fascism"}], how_known: "Britannica. Not used for the worldview scores."}
  data_quality_flags:
    - "Life dates rest on Britannica only."
    - "The Treatise was read in an unofficial English web copy. The Italian was not opened."
    - "early_mathematics records the Turin study. The before-18 level was not stated."
    - "Region of work is held at 0.5 because the career crosses Italy and Switzerland."
  open_questions:
    - "A first-person sentence that places God or says there is no God."
    - "A sentence of his on whether physical events have exceptions."
    - "A printed check of Treatise sections 7, 43, and 49."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica, Britannica Kids scholars"
    citation: "Vilfredo Pareto. Britannica Kids scholars article. Born 15 July 1848, Paris. Died 19 August 1923, Geneva. Cours, 1896-97. Manuale, 1906. Trattato, 1916. Lausanne, 1893. https://kids.britannica.com/scholars/article/Vilfredo-Pareto/58449"
    url: "https://kids.britannica.com/scholars/article/Vilfredo-Pareto/58449"
    accessed: 2026-12-31
    reliability_note: "A Britannica reference article. Used for the life, the books, and the Lausanne chair. The body was read."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, heritage]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Vilfredo Pareto, English translation of the Treatise"
    year: 1916
    citation: "Pareto, Vilfredo. The Mind and Society (Trattato di sociologia generale). English translation. Chapter I, sections 7, 17, 40, 43, and 49. Unofficial web copy. https://paracetamom.github.io/the-mind-and-society/01.html"
    url: "https://paracetamom.github.io/the-mind-and-society/01.html"
    accessed: 2026-12-31
    reliability_note: "An unofficial web copy of the English translation. Not checked against the Italian or a printed English edition. One TODO: map the section numbers to a printed edition."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-31
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Vilfredo Pareto

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Vilfredo Pareto was born on 15 July 1848 in Paris and died on 19 August 1923 in Geneva [S1]. The lasting work is the economics of the Cours and the Manual, and the Treatise of 1916 [S1]. Chapter I of the Treatise studies religious propositions as experimental facts and does not place or deny God [S2]. A and B stay unknown. He would not plot. The chart image was not redrawn.

## Life and work

Turin, engineering, Florence, then Lausanne [S1].

## Contribution and impact

The span used is 1896 to 1916. The coarse band is 20c_early.

## Childhood and education

Born in Paris. Mathematics and physics at Turin [S1]. The family religion is not stated.

## Adult working worldview

The Treatise keeps faith and experience in separate domains [S2]. No sentence read places God or says there is no God. A and B stay unknown. He would not plot.

## Heritage (context only)

Italian, born in Paris [S1]. Context only.

## Timing

He was 48 in 1896 [S1].

## Lane B notes (labeled belief model)

The mathematics of the economics is not scored as a geometric form of nature [S1]. Belief, not a finding.

## Open questions

A first-person sentence on God. A sentence on physical events. A printed check of the Treatise sections.

## Research log

- 2026-12-31: Read the Britannica Kids scholars article and Mind and Society chapter I, sections 7, 17, 40, 43, and 49, in an unofficial English web copy. A and B stay unknown.
