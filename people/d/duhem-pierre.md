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
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from MacTutor and the Stanford Encyclopedia. In Physique de croyant he says he believes with all his soul the truths God has revealed and teaches through the Church. CHRIST at 0.7. A 1 at 0.7. B 3 at 0.5 from the thermodynamic work. Would plot faded and hollow. Draft, not reviewed."}

identity:
  id: duhem-pierre
  display_name: "Pierre Duhem"
  roster:
    canonical_name: "Pierre Duhem"
    rank: 1132
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: science studies-history
    field_bucket: history
  full_name: {value: "Pierre Maurice Marie Duhem", certainty: 1.0, cites: [{source: S1, locator: "Pierre Maurice Marie Duhem"}, {source: S2, locator: "Pierre Maurice Marie Duhem"}], how_known: "MacTutor and the Stanford Encyclopedia."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1861-06-10", certainty: 1.0, cites: [{source: S1, locator: "10 June 1861"}, {source: S2, locator: "June 10, 1861"}], how_known: "MacTutor and the Stanford Encyclopedia."}
    place: {value: "Paris, France", modern_name: "Paris, France", polity_then: "France", certainty: 1.0, cites: [{source: S1, locator: "Paris, France"}, {source: S2, locator: "Paris"}], how_known: "Two sources."}
  death:
    date: {value: "1916-09-14", certainty: 1.0, cites: [{source: S1, locator: "14 September 1916"}, {source: S2, locator: "September 14, 1916"}], how_known: "Two sources."}
    place: {value: "Cabrespine, France", certainty: 1.0, cites: [{source: S1, locator: "Cabrespine"}, {source: S2, locator: "Cabrespine"}], how_known: "MacTutor and the Stanford Encyclopedia. The encyclopedia spells the family town Cabesprine in one sentence and Cabrespine in the death sentence. The death place used is Cabrespine."}
  first_lasting_contribution_year: {value: 1886, certainty: 0.7, cites: [{source: S1, locator: "published the rejected thesis in 1886"}], how_known: "MacTutor says he published the rejected thesis on thermodynamic potential in 1886. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1886"}], how_known: "1886 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "France"}, {source: S2, locator: "Paris"}], how_known: "France is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "University of Bordeaux"}], how_known: "Lille, Rennes, and Bordeaux. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "He"}], how_known: "The Stanford Encyclopedia uses he."}
  languages_of_work: {value: [French], certainty: 0.7, cites: [{source: S3, locator: "Physique de croyant"}], how_known: "The essay read is in French."}
  occupations: {value: ["physicist", "historian of science", "philosopher of science"], certainty: 1.0, cites: [{source: S1, locator: "physicist, mathematician, historian and philosopher of science"}, {source: S2, locator: "physicist and historian and philosopher of science"}], how_known: "Two sources."}

contribution:
  primary_domain: physics
  era_bucket: 20c_early
  fields: {value: ["thermodynamics", "philosophy of science", "history of science"], certainty: 0.7, cites: [{source: S2, locator: "energetics"}, {source: S1, locator: "La Théorie physique"}], how_known: "The dated window used is 1886 to 1913. The years 1900 to 1913 are as many as 1886 to 1899, so the tie goes to the later band, 20c_early."}
  lasting_original_contributions:
    - {value: "The published thesis on thermodynamic potential", year: 1886, kind: theory, lasting: "MacTutor says the thesis defined the criterion for chemical reactions in terms of free energy, against Berthelot's criterion.", certainty: 0.7, cites: [{source: S1, locator: "1886"}], how_known: "MacTutor."}
    - {value: "La Théorie physique, son objet et sa structure", year: 1906, kind: work, lasting: "MacTutor calls it one of his most important works on the philosophy of science. The Stanford Encyclopedia says he argued that hypotheses are not straightforwardly refuted by experiment.", certainty: 1.0, cites: [{source: S1, locator: "1906"}, {source: S2, locator: "no crucial experiments"}], how_known: "MacTutor dates the book. The encyclopedia states the thesis."}
    - {value: "Le Système du monde, begun in publication", year: 1913, kind: work, lasting: "MacTutor says this history of cosmological doctrines was his most important historical work, and that five volumes had appeared before his death.", certainty: 0.7, cites: [{source: S1, locator: "1913"}], how_known: "MacTutor. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Corresponding member of the Académie des Sciences, 1900", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "30 July 1900"}], how_known: "MacTutor. One source."}
  major_works:
    - {value: "La Théorie physique, son objet et sa structure", year: 1906, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1906"}], how_known: "MacTutor."}
    - {value: "Le Système du monde", year: 1913, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1913-17"}], how_known: "MacTutor."}
  honours:
    - {value: "Corresponding member of the Académie des Sciences", year: 1900, certainty: 0.7, cites: [{source: S1, locator: "1900"}], how_known: "MacTutor."}
  definition_fit: {value: "clearly meets", rationale: "The thermodynamic work, the account of physical theory, and the history of medieval science are lasting original work.", certainty: 0.7, cites: [{source: S2, locator: "groundbreaking work in medieval science"}], how_known: "The Stanford Encyclopedia."}

childhood:
  family_religion: {value: "MacTutor says his mother had instilled Roman Catholic beliefs in her children.", certainty: 0.7, cites: [{source: S1, locator: "Roman Catholic beliefs"}], how_known: "MacTutor. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "The Catholic schooling is stated. The household practice is not described."}
  parents_and_household:
    - {value: "Father Pierre-Joseph Duhem, a commercial traveller. Mother Alexandrine Fabre. The eldest of four children.", certainty: 0.7, cites: [{source: S1, locator: "Pierre-Joseph Duhem"}], how_known: "MacTutor."}
  household_circumstances: {value: "Born in the Rue des Jeûneurs in Paris.", certainty: 1.0, cites: [{source: S1, locator: "Rue des Jeûneurs"}, {source: S2, locator: "Rue des Jeûneurs"}], how_known: "Two sources."}
  schooling:
    - {value: "Collège Stanislas from age eleven.", stage: "grammar or secondary school", run_by: "religious body", certainty: 0.7, cites: [{source: S1, locator: "Collège Stanislas"}, {source: S2, locator: "Catholic school"}], how_known: "MacTutor and the Stanford Encyclopedia."}
    - {value: "École Normale, from 2 August 1882. Doctorate in 1888, after a first thesis was rejected.", stage: university, years: "1882-1888", certainty: 0.7, cites: [{source: S1, locator: "2 August 1882"}, {source: S1, locator: "1888"}], how_known: "MacTutor."}
  early_mathematics: {value: UNKNOWN, how_known: "MacTutor says he left Stanislas with outstanding achievements in mathematics. The level is not named."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Latin and Greek are named as school subjects. The childhood languages are not stated."}
  notable_events:
    - {value: "In 1872 a diphtheria epidemic killed his younger sister and a newborn brother.", certainty: 0.7, cites: [{source: S2, locator: "1872"}], how_known: "The Stanford Encyclopedia."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1886-1913", certainty: 0.7, cites: [{source: S1, locator: "1886"}, {source: S1, locator: "1913"}], how_known: "From the published thesis to the start of Le Système du monde."}
  nominal_affiliations:
    - {value: "He says he has never hidden his faith, and he speaks of our Catholic faith.", certainty: 0.7, cites: [{source: S3, locator: "foi catholique"}], how_known: "Physique de croyant. The confession is also the code."}
  self_described_science_religion_relation: {value: "He says physics proceeds by an autonomous method, independent of every metaphysical opinion, and that believer and unbeliever can work together at the progress of physical science.", certainty: 0.7, cites: [{source: S3, locator: "croyant et l'incroyant"}], how_known: "Physique de croyant, OpenEdition text."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "Dieu nous a révélées"}, {source: S3, locator: "foi catholique"}], how_known: "A published essay, read in the ENS OpenEdition text, so not 1.0. He believes the truths God has revealed and teaches through the Church, and he speaks of our Catholic faith. Not CLASS_THEISM: he does not argue from the world to God in the pages read. Not CLTHEI: he does not state miracles as the working account.", alternatives: [{value: CLASS_THEISM, note: "If the revealed truths are only a philosophical theism and the Church is only the setting, the code is CLASS_THEISM. He names the Church as the teacher of those truths.", cites: [{source: S3, locator: "son Église"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "He believes what God has revealed and teaches through the Church, and he names the Catholic faith."}
    - {code: CLASS_THEISM, reason: "Against: the route in this essay is revelation and the Church, not an argument from the world."}
    - {code: CLTHEI, reason: "Against: the essay does not state miracles."}
    - {code: DEISM, reason: "Against: he does not reject revelation. He says he believes what God has revealed (P27)."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.7, support: single, cites: [{source: S3, locator: "Dieu nous a révélées"}], how_known: "Physique de croyant. He believes truths that God has revealed and teaches through the Church. He does not say God is outside the world, and he does not identify God with the world. Certainty 0.7 because the text is a web edition of the essay. Alternative 0 if a God who reveals and teaches through the Church is the full transcendent pole.", alternatives: [{value: 0, note: "If the revealing God of the Church is a person outside the world, A is 0. The essay does not say outside.", cites: [{source: S3, locator: "son Église"}]}], rationale: "Leans to a transcendent person. God reveals truths and teaches them through the Church. Not A 0: he does not say outside. Not A 3 or 4: he does not identify God with the world, and he confesses God."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, support: corroborated, cites: [{source: S1, locator: "thermodynamic potential"}, {source: S2, locator: "energetics"}], how_known: "Scored on the account of nature (P6). He is a scientist (P30): the thermodynamic work is a theory of physical and chemical change. The essay says a physical theory represents experimental laws. He does not say events have no exceptions, so not 4. P35: the work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the thermodynamic theory is read as an exceptionless account, B is 4. The pages do not say that.", cites: [{source: S2, locator: "thermodynamics"}]}], rationale: "Leans LIO, from the work alone: thermodynamic potentials and experimental laws. Not a no-exception statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "méthode autonome"}, {source: S3, locator: "Dieu nous a révélées"}], how_known: "The essay. Physics has its own method. Revelation through the Church is the faith he confesses. He says a theoretical principle neither contradicts nor confirms a dogma. Alternative 3 if physics keeps the whole say on facts and revelation keeps only the revealed truths.", alternatives: [{value: 3, note: "If the autonomous method leaves revelation no say on any question of nature, D is 3. He still confesses revealed truths as truths.", cites: [{source: S3, locator: "indépendante de toute opinion métaphysique"}]}], rationale: "D 2: physics decides physical theory by its own method, and the revealed truths taught by the Church are the other domain. Neither is said to cancel the other."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 1 at 0.7. B is 3 at 0.5. The true branch needs both at 0.7 (P4).", note: "He would plot faded and hollow."}
  statements:
    - text: "Certes, je crois de toute mon âme aux vérités que Dieu nous a révélées et qu'il nous enseigne par son Église ; je n'ai jamais dissimulé ma foi, et Celui de qui je la tiens me gardera, je l'espère du fond du cœur, d'en jamais rougir ; en ce sens, il est permis de dire que la Physique que je professe est la Physique d'un croyant."
      cites: [{source: S3, locator: "Dieu nous a révélées"}]
      date: "1905"
      context: "Physique de croyant, answering Abel Rey. The essay was later printed in the second edition of La Théorie physique."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "ENS OpenEdition text of the essay. The 1905 journal pages were not compared."
    - text: "Au progrès de la science physique, telle que j'ai essayé de la définir, le croyant et l'incroyant peuvent travailler d'un commun accord."
      cites: [{source: S3, locator: "croyant et l'incroyant"}]
      date: "1905"
      context: "The same essay, after he says physics proceeds by an autonomous method."
      axes: [D_authority]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-26
      note: "ENS OpenEdition text."
  changes_over_life: []
  coder_notes: "Coder's call: CHRIST and A 1 at 0.7 from Physique de croyant. B 3 at 0.5 from the thermodynamic work. He would plot faded and hollow. mid_basin stays below the bar because B is 0.5."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "MacTutor says the family was Flemish.", certainty: 0.7, cites: [{source: S1, locator: "Flemish family"}], how_known: "MacTutor. Context only."}
  religious_heritage_by_birth: {value: "Roman Catholic beliefs instilled by his mother.", certainty: 0.7, cites: [{source: S1, locator: "Roman Catholic beliefs"}], how_known: "MacTutor. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Catholic schooling is stated. A catechism text is not."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1886-1913", certainty: 0.7, cites: [{source: S1, locator: "1886"}, {source: S1, locator: "1913"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 25, certainty: 0.7, cites: [{source: S1, locator: "1861"}, {source: S1, locator: "1886"}], how_known: "1886 minus 1861 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 1. B is an inference from the work. No axis at 3 or 4 above 0.5."}
  lio_views_relative_to_major_work: {value: "during major work", certainty: 0.7, cites: [{source: S3, locator: "1905"}], how_known: "The 1905 essay falls inside 1886-1913."}
  worldview_during_major_work: {value: "The 1905 essay is inside the span. He confesses the Catholic faith and separates it from the method of physics.", certainty: 0.7, cites: [{source: S3, locator: "foi catholique"}], how_known: "Physique de croyant."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The thermodynamic work and the account of physical theory are mathematical.", certainty: 0.7, cites: [{source: S1, locator: "thermodynamic potential"}], how_known: "MacTutor. Lane B only."}
  form_acquired: {value: "adulthood, before major work", certainty: 0.5, cites: [{source: S1, locator: "École Normale"}], how_known: "The Normale training is before 1886. Lane B only."}
  circle_present: {value: "no", rationale: "He confesses a God who reveals. He does not identify God with the world.", certainty: 0.7, cites: [{source: S3, locator: "Dieu nous a révélées"}], how_known: "The essay. Lane B only."}
  reading: "Lane B, as belief, not a finding. A Catholic confession with B at 0.5 is not a settled mid-basin case."
  notes: "The essay is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "1905 essay: he believes the truths God has revealed and teaches through the Church, and he speaks of our Catholic faith."
    cites: [{source: S3, locator: "foi catholique"}]
  conformity_pressure:
    level: unknown
    evidence: "MacTutor says he was at odds with Berthelot on religious issues. It does not document a legal sanction for his stance."
  practice_gap:
    gap: aligned
    evidence: "The essay states the Catholic faith it describes. No text in the pages read leaves it."
    cites: [{source: S3, locator: "Dieu nous a révélées"}]

institutions:
  - {value: "University of Bordeaux", role: "professor of theoretical physics", years: "from 1894", kind: university, certainty: 0.7, cites: [{source: S1, locator: "13 October 1894"}], how_known: "MacTutor."}
  - {value: "Faculté des Sciences, Lille", role: "maître de conférences", years: "1887-1893", kind: university, certainty: 0.7, cites: [{source: S1, locator: "13 October 1887"}], how_known: "MacTutor."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 1132"}], how_known: "The study roster."}
  controversies:
    - {value: "MacTutor records the dispute with Berthelot over the rejected thesis, and says Duhem was also at odds with Berthelot on religious issues.", certainty: 0.7, cites: [{source: S1, locator: "Berthelot"}], how_known: "MacTutor. Not a worldview score."}
  data_quality_flags:
    - "The Stanford Encyclopedia spells the family town Cabesprine in the life paragraph. The death sentence and MacTutor use Cabrespine."
    - "Physique de croyant was read in the ENS OpenEdition text. The 1905 journal pages were not compared."
    - "MacTutor says five volumes of Le Système du monde had appeared before his death. The Stanford Encyclopedia says the first five were published from 1914 to 1919."
  open_questions:
    - "A sentence of his that says whether physical events have exceptions. That would move B."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "J. J. O'Connor and E. F. Robertson"
    citation: "O'Connor, J. J., and E. F. Robertson. 'Pierre Duhem.' MacTutor History of Mathematics. Last update March 2001. Born 10 June 1861, Paris. Died 14 September 1916, Cabrespine. Thesis published 1886. La Théorie physique, 1906. Le Système du monde from 1913. https://mathshistory.st-andrews.ac.uk/Biographies/Duhem/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Duhem/"
    accessed: 2026-12-26
    reliability_note: "The MacTutor biography."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Stanford Encyclopedia of Philosophy"
    citation: "Pierre Duhem. Stanford Encyclopedia of Philosophy. First published 13 July 2007; substantive revision 13 February 2026. Born 10 June 1861, Paris. Died 14 September 1916 at Cabrespine. Energetics. No crucial experiments. Medieval science. https://plato.stanford.edu/entries/duhem/"
    url: "https://plato.stanford.edu/entries/duhem/"
    accessed: 2026-12-26
    reliability_note: "The Stanford Encyclopedia entry."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Pierre Duhem"
    year: 1905
    citation: "Duhem, Pierre. 'Physique de croyant.' First published in Annales de philosophie chrétienne, 1905. ENS OpenEdition text. 'je crois de toute mon âme aux vérités que Dieu nous a révélées et qu'il nous enseigne par son Église.' https://doi.org/10.4000/books.enseditions.6925"
    url: "https://doi.org/10.4000/books.enseditions.6925"
    accessed: 2026-12-26
    reliability_note: "A scholarly web edition of his essay. The 1905 journal pages were not compared."
    source_quality: "primary / own words"
    used_for: [worldview, timing, religion_conformity]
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

# Pierre Duhem

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Pierre Duhem was born on 10 June 1861 in Paris and died on 14 September 1916 at Cabrespine [S1] [S2]. He worked on thermodynamics, on the aim of physical theory, and on the history of medieval science [S1] [S2]. In Physique de croyant he says he believes the truths God has revealed and teaches through the Church [S3]. A is 1 at 0.7. B is 3 at 0.5. He would plot faded and hollow. The chart image was not redrawn.

## Life and work

Stanislas, the École Normale, Lille, Rennes, and Bordeaux [S1]. He died at Cabrespine [S2].

## Contribution and impact

The span used is 1886 to 1913. The coarse band is 20c_early.

## Childhood and education

A Catholic schooling at Stanislas [S2]. The École Normale [S1].

## Adult working worldview

He confesses the Catholic faith [S3]. A is 1 at 0.7. B is 3 at 0.5 from the work. He would plot faded and hollow.

## Heritage (context only)

His mother instilled Roman Catholic beliefs [S1]. Context only.

## Timing

He was 25 in 1886 [S1]. The 1905 essay falls inside the span.

## Lane B notes (labeled belief model)

The thermodynamic work is mathematical [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence on whether events have exceptions.

## Research log

- 2026-12-26: Read MacTutor, the Stanford Encyclopedia, and Physique de croyant in the ENS OpenEdition text. A is 1 at 0.7. B is 3 at 0.5. The chart image was not redrawn.
