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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the Wikisource Considérations. The Creator sentences say how the idea of an eternal Creator was formed, and they report the sentence that God's will is free. She does not confess a God and does not deny one. A stays below the bar. She would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from MacTutor and the signed Britannica article. In the Considérations she says necessity governs the world, and that what seemed contingent is recognized as necessary. B 4 at 0.7, alternative below the bar. The God sentences describe how the idea of God was formed. A stays below the bar. Would not plot. Draft, not reviewed."}

identity:
  id: germain-sophie
  display_name: "Sophie Germain"
  roster:
    canonical_name: "Sophie Germain"
    rank: 393
    F: 2
    models: [Gemini, Grok]
    band: "extended (2)"
    status: core
    field: mathematics
    field_bucket: mathematics
  full_name: {value: "Marie-Sophie Germain", certainty: 1.0, cites: [{source: S1, locator: "Marie-Sophie Germain"}, {source: S2, locator: "Marie-Sophie Germain"}], how_known: "MacTutor and Britannica."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases:
    - {name: "M. Le Blanc", kind: "pen or art name", cites: [{source: S2, locator: "M. Le Blanc"}]}

basics:
  birth:
    date: {value: "1776-04-01", certainty: 1.0, cites: [{source: S1, locator: "1 April 1776"}, {source: S2, locator: "April 1, 1776"}], how_known: "MacTutor and Britannica."}
    place: {value: "Paris, France", modern_name: "Paris, France", polity_then: "France", certainty: 1.0, cites: [{source: S1, locator: "Paris, France"}, {source: S2, locator: "Paris, France"}], how_known: "Two sources."}
  death:
    date: {value: "1831-06-27", certainty: 1.0, cites: [{source: S1, locator: "27 June 1831"}, {source: S2, locator: "June 27, 1831"}], how_known: "Two sources."}
    place: {value: "Paris, France", certainty: 1.0, cites: [{source: S1, locator: "Paris, France"}, {source: S2, locator: "Paris"}], how_known: "Two sources. MacTutor names 13 rue de Savoie."}
  first_lasting_contribution_year: {value: 1815, certainty: 0.5, cites: [{source: S1, locator: "contest of 1815"}, {source: S2, locator: "published privately in 1821"}], how_known: "MacTutor dates the prize memoir to the contest of 1815. Britannica dates the private publication to 1821. The earlier year is used, at 0.5, because the two pages disagree."}
  era_bucket: {value: "1750 to 1849", certainty: 0.5, cites: [{source: S1, locator: "1815"}], how_known: "1815 is in this bucket (P2). The certainty follows the year."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "France"}, {source: S2, locator: "France"}], how_known: "France is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Paris"}], how_known: "The work MacTutor describes is in Paris."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "she"}], how_known: "MacTutor uses she."}
  languages_of_work: {value: [French], certainty: 0.7, cites: [{source: S3, locator: "Considérations"}], how_known: "The essay read is in French."}
  occupations: {value: ["mathematician", "philosopher"], certainty: 1.0, cites: [{source: S1, locator: "mathematics"}, {source: S2, locator: "mathematician"}], how_known: "MacTutor and Britannica. MacTutor also says she continued to work in philosophy."}

contribution:
  primary_domain: mathematics
  era_bucket: 19c
  fields: {value: ["elasticity", "number theory"], certainty: 0.7, cites: [{source: S2, locator: "elasticity"}, {source: S2, locator: "Fermat"}], how_known: "The dated window used is 1815 to 1831. The coarse band is 19c."}
  lasting_original_contributions:
    - {value: "The prize memoir on vibrating elastic surfaces", year: 1815, kind: work, lasting: "MacTutor says the third attempt was deemed worthy of the prize. Britannica says the memoir treated curved as well as plane surfaces and was published privately in 1821.", certainty: 0.5, cites: [{source: S1, locator: "1815"}, {source: S2, locator: "1821"}], how_known: "The prize year and the publication year differ. The memoir is the lasting work."}
    - {value: "The special case of Fermat's last theorem, printed in Legendre's supplement", year: 1825, kind: theory, lasting: "Britannica says the result appeared in 1825 in a supplement to Legendre's Théorie des nombres, and that her method formed the basis for his proof for n = 5.", certainty: 0.7, cites: [{source: S2, locator: "1825"}], how_known: "Britannica. MacTutor calls Germain's theorem the most important result on the problem from 1738 until Kummer."}
    - {value: "The paper on the curvature of surfaces", year: 1831, kind: work, lasting: "MacTutor says she completed papers on number theory and on the curvature of surfaces in 1831.", certainty: 0.7, cites: [{source: S1, locator: "1831"}], how_known: "MacTutor. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "The prize of the Paris Academy for the memoir on vibrating surfaces", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "prize"}, {source: S2, locator: "won the prize"}], how_known: "MacTutor and Britannica."}
  major_works:
    - {value: "Recherches sur la théorie des surfaces élastiques, privately published", year: 1821, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1821"}], how_known: "Britannica."}
    - {value: "Considérations générales sur l'état des sciences et des lettres", year: 1833, kind: book, certainty: 0.5, cites: [{source: S1, locator: "published posthumously"}], how_known: "MacTutor says the essay was published posthumously. The year 1833 is not on the MacTutor page read. Held at 0.5 and not used as a lasting-contribution year."}
  honours:
    - {value: "Prize of the Academy for the vibrating-surface memoir", year: 1815, certainty: 0.5, cites: [{source: S1, locator: "1815"}], how_known: "MacTutor. Britannica confirms the prize and does not give the year in the article body."}
  definition_fit: {value: "clearly meets", rationale: "The elasticity memoir and the Fermat result are lasting original work.", certainty: 0.7, cites: [{source: S2, locator: "most significant result"}], how_known: "Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "MacTutor and Britannica do not state the family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Middle daughter of Ambroise-François Germain, a merchant, and Marie-Madeleine Gruguelu.", certainty: 0.7, cites: [{source: S1, locator: "Ambroise-François Germain"}], how_known: "MacTutor."}
  household_circumstances: {value: "Born at 336 rue Saint-Denis. The house was a meeting place for people interested in liberal reforms.", certainty: 0.7, cites: [{source: S1, locator: "rue St Denis"}], how_known: "MacTutor."}
  schooling:
    - {value: "Educated at home. She was refused the École Polytechnique and obtained lecture notes under the name M. Le Blanc.", stage: other, certainty: 1.0, cites: [{source: S1, locator: "M LeBlanc"}, {source: S2, locator: "M. Le Blanc"}], how_known: "MacTutor and Britannica."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.7, cites: [{source: S1, locator: "Bézout"}], how_known: "MacTutor says she read Bézout and a book on the differential and integral calculus in her father's library."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading:
    - {value: "Montucla's history of mathematics, and the account of Archimedes.", certainty: 0.7, cites: [{source: S1, locator: "Montucla"}], how_known: "MacTutor."}
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "The Revolution began when she was thirteen. MacTutor says her parents opposed mathematics as no occupation for a girl.", certainty: 0.7, cites: [{source: S1, locator: "thirteen"}], how_known: "MacTutor."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1815-1831", certainty: 0.5, cites: [{source: S1, locator: "1815"}, {source: S1, locator: "1831"}], how_known: "From the prize contest to the curvature paper. The start year is 0.5 because Britannica dates the publication to 1821."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the Considérations she says the idea of God was formed on the model of human intelligence, and that calling God's will free breaks the chain of necessity. She does not say, in the sentences read, that she believes or denies God.", certainty: 0.7, cites: [{source: S3, locator: "l'idée de Dieu"}], how_known: "The Considérations, Wikisource text of the posthumous essay."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The essay describes how people formed the idea of a Creator, and it says necessity governs the world. It does not confess a God and does not say there is none. ATHE was considered and not coded.", note: "The necessity sentence is about the world. It is not a denial of God."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "The account of how the idea of God was formed. Against: she does not say there is no God."}
    - {code: DEISM, reason: "Not stated."}
    - {code: CHRIST, reason: "Not stated in the pages read."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "Re-read 2026-12-31. The essay says the Creator of the universe has not begun and will not end, as the limit the intelligence reached when it had no further model. It says the idea of God was formed on the model of our intelligence, and it reports 'Dieu est nécessaire; sa volonté est libre.' Those sentences describe how the idea arose, and they criticize free divine will for breaking the chain of necessity. They do not place a God and do not deny one. A stays below the bar.", note: "The Creator sentences were the passages checked."}
    B_cause: {value: 4, basis: written_profession, certainty: 0.7, support: single, cites: [{source: S3, locator: "la nécessité gouverne le monde"}], how_known: "Scored on the account of nature (P6). She is a scientist (P30): the elasticity work is a theory of physical surfaces. P40: a stated strict necessity that treats contingency as ignorance is B 4, at most 0.7, with BELOW_THRESHOLD as the named alternative. She says necessity governs the world, and that the distinction between contingent and necessary facts is the distinction between facts whose nature we do not know and facts whose nature we know. Certainty 0.7 because the text is a web transcription of the posthumous essay, and because the alternative is named.", alternatives: [{value: BELOW_THRESHOLD, note: "If 'la nécessité gouverne le monde' is only a hope about the progress of science, and not her account of events, B stays below the bar. She says the more one reflects, the more one recognizes that necessity governs the world.", cites: [{source: S3, locator: "Plus on réfléchit"}]}], rationale: "At the LIO pole: necessity governs the world, and what passed for contingent is recognized as necessary as the sciences advance. She treats a break in that order as something we have not yet understood."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored."}
    D_authority: {value: UNKNOWN, how_known: "The essay ranks the progress of the sciences. It does not rank revelation against observation in the sentences read."}
    E_scope: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S3, locator: "gouverne le monde"}], how_known: "Scored on the world's order (P7). Necessity governs the world. Certainty 0.5 because she does not say the same necessity covers every kind of being in one sentence, and the alternative is live.", alternatives: [{value: 4, note: "If governing the world covers every kind of being, E is 4. She does not list stars, animals, and persons.", cites: [{source: S3, locator: "le monde"}]}], rationale: "Leans LIO on the world's order: one necessity for the world. No in-group exception is stated. The limit is that the sentence is the world, not a roll call of kinds of being."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "She would not plot."}
  statements:
    - text: "Plus on réfléchit, plus on reconnaît que la nécessité gouverne le monde. À chaque progrès nouveau des sciences, ce qui passait pour contingent est reconnu comme étant nécessaire."
      cites: [{source: S3, locator: "la nécessité gouverne le monde"}]
      date: "1831"
      context: "Considérations générales sur l'état des sciences et des lettres, outlined before her death and published posthumously. The year 1831 is the year MacTutor gives for the unfinished essay, not a printed date on the Wikisource page."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Wikisource of the posthumous essay. The printed Œuvres were not compared."
    - text: "Concluons donc que la distinction entre les faits contingents et les faits nécessaires est, quant au fond, la même qu'entre les faits dont on ignore et ceux dont on connaît la nature."
      cites: [{source: S3, locator: "faits contingents"}]
      date: "1831"
      context: "The same essay, just before the sentence on the universe."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Contingency is treated as ignorance of the determining circumstances."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The God sentences describe how the idea was formed. B is 4 at 0.7 from the necessity sentence, with below the bar as the alternative. She would not plot. The essay was published after her death."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Paris, daughter of a merchant.", certainty: 0.7, cites: [{source: S1, locator: "Paris"}], how_known: "MacTutor. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1815-1831", certainty: 0.5, cites: [{source: S1, locator: "1815"}, {source: S1, locator: "1831"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 39, certainty: 0.5, cites: [{source: S1, locator: "1776"}, {source: S1, locator: "1815"}], how_known: "1815 minus 1776 (P30). The certainty follows the year."}
  first_evidence_of_lio_type_views: {value: "The Considérations: necessity governs the world. The essay was published after her death.", certainty: 0.5, cites: [{source: S3, locator: "nécessité"}], how_known: "The composition year is not pinned more closely than the end of her life."}
  lio_views_relative_to_major_work: {value: "during major work", certainty: 0.5, cites: [{source: S1, locator: "Before her death"}], how_known: "MacTutor says she outlined the essay before her death, inside the span."}
  worldview_during_major_work: {value: "The necessity sentence is from the essay she outlined before her death. A stays below the bar.", certainty: 0.5, cites: [{source: S3, locator: "nécessité"}], how_known: "The essay."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is a mathematical theory of elastic surfaces.", certainty: 0.7, cites: [{source: S2, locator: "vibrating plates"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "library"}], how_known: "Lane B only. The early study was in the father's library, outside a school."}
  circle_present: {value: "no", rationale: "She does not identify a God with the world in the sentences read.", certainty: 0.5, cites: [{source: S3, locator: "Dieu"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. A necessity that governs the world, with no scored locus, is not the mid-basin shape."
  notes: "The essay is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The life pages and the essay sentences read do not state an adult religious affiliation."
  conformity_pressure:
    level: unknown
    evidence: "MacTutor documents exclusion from the École and from recognition as a mathematician. It does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions: []
collaborators:
  - {value: "Joseph-Louis Lagrange", relation: "teacher", note: "read her paper and became her counsellor, in MacTutor's account", certainty: 0.7, cites: [{source: S1, locator: "Lagrange"}, {source: S2, locator: "Lagrange"}], how_known: "MacTutor and Britannica. Lagrange is not checked here against the roster."}
  - {value: "Carl Friedrich Gauss", relation: correspondent, note: "letters from 1804, at first under the name Le Blanc", certainty: 0.7, cites: [{source: S2, locator: "Gauss"}], how_known: "Britannica. Gauss is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 393"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "MacTutor dates the prize contest to 1815. Britannica dates the private publication of the memoir to 1821. The Top Questions box on Britannica was not used."
    - "The Considérations were read on Wikisource. The printed Œuvres were not compared."
    - "MacTutor says the essay was published posthumously. The publication year was not on the pages used."
  open_questions:
    - "A sentence of hers that confesses or denies God. That would move A."
    - "The printed text of the Considérations, compared with Wikisource."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "MacTutor History of Mathematics"
    citation: "O'Connor, J. J., and Robertson, E. F. 'Marie-Sophie Germain.' MacTutor History of Mathematics, University of St Andrews. Born 1 April 1776, Paris. Died 27 June 1831, Paris. Prize contest of 1815. Considérations published posthumously. https://mathshistory.st-andrews.ac.uk/Biographies/Germain/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Germain/"
    accessed: 2026-12-26
    reliability_note: "The MacTutor biography."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, collaborators]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "June Barrow-Green"
    citation: "Barrow-Green, June. 'Sophie Germain.' Encyclopaedia Britannica. Born 1 April 1776, Paris. Died 27 June 1831, Paris. Memoir published privately in 1821. Fermat result printed in 1825. https://www.britannica.com/biography/Sophie-Germain"
    url: "https://www.britannica.com/biography/Sophie-Germain"
    accessed: 2026-12-26
    reliability_note: "The signed Britannica article. The Top Questions box was not used."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, collaborators]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Sophie Germain"
    citation: "Germain, Sophie. Considérations sur l'état des sciences et des lettres. Wikisource, from the posthumous philosophical works. 'la nécessité gouverne le monde.' 'la distinction entre les faits contingents et les faits nécessaires.' https://fr.wikisource.org/wiki/Œuvres_philosophiques_de_Sophie_Germain/Considérations_sur_l’état_des_sciences_et_des_lettres"
    url: "https://fr.wikisource.org/wiki/%C5%92uvres_philosophiques_de_Sophie_Germain/Consid%C3%A9rations_sur_l%E2%80%99%C3%A9tat_des_sciences_et_des_lettres"
    accessed: 2026-12-26
    reliability_note: "A web transcription of the posthumous essay. The printed edition was not compared."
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

# Sophie Germain

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Sophie Germain was born on 1 April 1776 in Paris and died there on 27 June 1831 [S1] [S2]. She won the Academy prize for the memoir on vibrating surfaces [S1] [S2]. In the Considérations she says necessity governs the world [S3]. A stays below the bar. B is 4 at 0.7. She would not plot. The chart image was not redrawn.

## Life and work

Paris, the lecture notes, and the prize [S1] [S2].

## Contribution and impact

The span used is 1815 to 1831. The coarse band is 19c.

## Childhood and education

Home study, then the École notes under the name Le Blanc [S1] [S2].

## Adult working worldview

The essay describes how the idea of God was formed [S3]. A stays below the bar. Necessity governs the world [S3]. B is 4 at 0.7. She would not plot.

## Heritage (context only)

Born in Paris [S1]. A birth religion was not stated.

## Timing

She was 39 in 1815 if that prize year is used [S1].

## Lane B notes (labeled belief model)

The work is a mathematical theory [S2]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that confesses or denies God.

## Research log

- 2026-12-31: Re-read the Wikisource Considérations. The Creator sentences still describe how the idea was formed. A stays below the bar. She would not plot.
- 2026-12-26: Read MacTutor, the signed Britannica article, and the Wikisource Considérations. The necessity sentence scores B 4 at 0.7. The God sentences do not settle A. The chart image was not redrawn.
