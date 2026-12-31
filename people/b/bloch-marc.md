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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the funeral credo printed with the UQAM text of Strange Defeat, dated there 18 March 1943. He refuses Hebrew prayers at his grave, says he does not recognize the credo of an orthodoxy, and affirms that he was born Jewish. He asks whether the tradition of the Hebrew prophets remains a reason to live, believe, and fight. He does not deny God and does not place God. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. In Strange Defeat he says he is Jewish by birth and practices no religion. A BELOW_THRESHOLD: that sentence is about practice, and it does not say there is no God. B UNKNOWN: he is a historian, and no sentence on whether events have exceptions was read. Would not plot. Draft, not reviewed."}

identity:
  id: bloch-marc
  display_name: "Marc Bloch"
  roster:
    canonical_name: "Marc Bloch"
    rank: 997
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Marc Léopold Benjamin Bloch", certainty: 0.7, cites: [{source: S1, locator: "Marc Léopold Benjamin Bloch"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the French name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1886-07-06", certainty: 0.7, cites: [{source: S1, locator: "born July 6, 1886"}], how_known: "The Britannica article. One source."}
    place: {value: "Lyon, France", modern_name: "Lyon, France", polity_then: "French Third Republic", certainty: 0.7, cites: [{source: S1, locator: "Lyon, France"}], how_known: "The Britannica article. One source."}
  death:
    date: {value: "1944-06-16", certainty: 0.7, cites: [{source: S1, locator: "died June 16, 1944"}], how_known: "The Britannica article. One source."}
    place: {value: "near Lyon", modern_name: "near Lyon, France", certainty: 0.7, cites: [{source: S1, locator: "near Lyon"}], how_known: "The Britannica article. One source."}
  first_lasting_contribution_year: {value: 1924, certainty: 0.7, cites: [{source: S1, locator: "1924"}], how_known: "Les Rois thaumaturges, 1924. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1924"}], how_known: "1924 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "France"}], how_known: "France is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Strasbourg"}], how_known: "Strasbourg and Paris. France is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "Je suis juif"}], how_known: "The Strange Defeat extract is in his voice."}
  languages_of_work: {value: [French], certainty: 0.7, cites: [{source: S1, locator: "Les Rois Thaumaturges"}], how_known: "The books named are in French."}
  occupations: {value: ["historian"], certainty: 0.7, cites: [{source: S1, locator: "medieval historian"}], how_known: "The Britannica article."}

contribution:
  primary_domain: history
  era_bucket: 20c_early
  fields: {value: ["medieval history", "rural history", "Annales"], certainty: 0.7, cites: [{source: S1, locator: "1924"}, {source: S1, locator: "1939, 1940"}], how_known: "From The Royal Touch to Feudal Society. The window 1924-1940 sits in 20c_early."}
  lasting_original_contributions:
    - {value: "Les Rois thaumaturges, a study of the royal touch as a political myth", year: 1924, kind: work, lasting: "Britannica calls it a densely documented study of a long-lived political myth of monarchical healing power.", certainty: 0.7, cites: [{source: S1, locator: "1924"}], how_known: "The Britannica article. The book was not opened."}
    - {value: "Les Caracteres originaux de l'histoire rurale francaise", year: 1931, kind: work, lasting: "Britannica calls it a study of France's field patterns and agrarian civilization from the Middle Ages to the Revolution.", certainty: 0.7, cites: [{source: S1, locator: "1931"}], how_known: "The Britannica article. The book was not opened."}
    - {value: "La Societe feodale, a two-volume synthesis of medieval ideas and institutions", year: 1939, kind: work, lasting: "Britannica calls it a masterful synthesis that laid groundwork for modern conceptions of freedom and political responsibility.", certainty: 0.7, cites: [{source: S1, locator: "1939, 1940"}], how_known: "The Britannica article. The start year of the range is the one used (P12)."}
  evidence_of_impact:
    - {value: "Britannica says the Annales journal gave its name to an influential international school of historical research.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "Annales"}], how_known: "The Britannica article."}
  major_works:
    - {value: "Les Rois thaumaturges", year: 1924, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1924"}], how_known: "The Britannica article."}
    - {value: "Les Caracteres originaux de l'histoire rurale francaise", year: 1931, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1931"}], how_known: "The Britannica article."}
    - {value: "La Societe feodale", year: 1939, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1939"}], how_known: "The Britannica article."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The rural history, the royal-touch study, and Feudal Society are lasting original work. The Annales journal marks the later school.", certainty: 0.7, cites: [{source: S1, locator: "pathbreaking"}], how_known: "The Britannica article."}

childhood:
  family_religion: {value: "Britannica says he descended from a family of patriotic French Jews.", certainty: 0.7, cites: [{source: S1, locator: "patriotic French Jews"}], how_known: "The Britannica article. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "The son of a professor of ancient history.", certainty: 0.7, cites: [{source: S1, locator: "professor of ancient history"}], how_known: "The Britannica article."}
  household_circumstances: {value: UNKNOWN, how_known: "The article does not describe the household beyond the family line."}
  schooling:
    - {value: "Lycee Louis-le-Grand, Paris.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "Louis-le-Grand"}], how_known: "The Britannica article."}
    - {value: "Ecole Normale Superieure, 1904-1908.", stage: university, years: "1904-1908", certainty: 0.7, cites: [{source: S1, locator: "1904–08"}], how_known: "The Britannica article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [French], certainty: 0.5, cites: [{source: S1, locator: "Paris"}], how_known: "Inferred. Not named."}
  notable_events:
    - {value: "Britannica says the Dreyfus Affair gave him a lifelong fascination with the political repercussions of mass delusions.", certainty: 0.7, cites: [{source: S1, locator: "Dreyfus Affair"}], how_known: "The Britannica article."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1924-1940", certainty: 0.7, cites: [{source: S1, locator: "1924"}, {source: S1, locator: "1940"}], how_known: "From The Royal Touch to the second volume of Feudal Society."}
  nominal_affiliations:
    - {value: "In Strange Defeat he says he is Jewish by birth, and not by religion, which he does not practice, nor any other.", certainty: 0.7, cites: [{source: S2, locator: "que je ne pratique point"}], how_known: "The 1940 testimony, read in a web extract."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of his on how history stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He says he practices no religion. He does not say there is no God. The code stays below the bar.", note: "The Strange Defeat sentence is about practice."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "Jewish by birth. He says he does not practice that religion. Not scored as the adult code."}
    - {code: ATHE, reason: "Not practicing a religion is not a stated denial of God. Not scored."}
    - {code: SECHUM, reason: "Not stated."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "He says he practices no religion, Jewish or any other. That is a statement about practice. The funeral credo refuses Hebrew prayers and says he does not recognize the credo of an orthodoxy (S4). Neither text says where God is, or that there is no God. The evidence stays below the bar.", note: "The Strange Defeat sentence and the funeral credo were the passages checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is a historian, not a scientist under P30. No sentence of his on whether events have exceptions was read. The royal-touch book is a study of a myth, and it was not opened."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. He would not plot."}
  statements:
    - text: "Je suis juif, sinon par la religion, que je ne pratique point, non plus que nulle autre, du moins par la naissance."
      cites: [{source: S2, locator: "que je ne pratique point"}]
      date: "1940"
      context: "L'Etrange defaite, the opening statement of the witness. He is saying with what eyes he saw the defeat."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read in the UQAM extract of the 1946 printing. A scholarly edition was not compared. The book was written in 1940 and published after his death."
    - text: "aucun appel fût fait en mon nom, aux effusions d'une orthodoxie, dont je ne reconnais point le credo."
      cites: [{source: S4, locator: "ne reconnais point le credo"}]
      date: "1943-03-18"
      context: "Funeral credo printed with the UQAM PDF. The printing dates the text 18 March 1943. After the 1924-1940 span. No change of view is documented."
      axes: [A_locus]
      kind: "unpublished manuscript"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Refusing an orthodoxy's credo is not a denial of God and not a place for God."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. Not practicing a religion is not a locus. Coder's call: B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Britannica says he descended from a family of patriotic French Jews.", certainty: 0.7, cites: [{source: S1, locator: "French Jews"}], how_known: "The Britannica article. Context only."}
  religious_heritage_by_birth: {value: "A French Jewish family, according to Britannica.", certainty: 0.7, cites: [{source: S1, locator: "French Jews"}], how_known: "The Britannica article. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1924-1940", certainty: 0.7, cites: [{source: S1, locator: "1924"}, {source: S1, locator: "1940"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 38, certainty: 0.7, cites: [{source: S1, locator: "1886"}, {source: S1, locator: "1924"}], how_known: "1924 minus 1886."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar. B is unknown.", certainty: 0.7, cites: [{source: S2, locator: "the extract"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The Strange Defeat sentence is from 1940, at the end of the working years.", certainty: 0.7, cites: [{source: S2, locator: "1940"}], how_known: "The extract."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is medieval and rural history.", certainty: 0.7, cites: [{source: S1, locator: "rural history"}], how_known: "The Britannica article. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "the article"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of his was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "the extract"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A historian with A below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "Strange Defeat is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "In Strange Defeat he says he practices no religion, Jewish or any other."
    cites: [{source: S2, locator: "non plus que nulle autre"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read document his arrest and execution. They do not document a sanction for religious dissent as such."
  practice_gap:
    gap: unknown
    evidence: "The no-practice sentence is recorded. No second document of practice was compared."

institutions:
  - {value: "Ecole Normale Superieure", role: "student", kind: university, years: "1904-1908", certainty: 0.7, cites: [{source: S1, locator: "École Normale"}], how_known: "The Britannica article."}
  - {value: "University of Strasbourg", role: "professor", kind: university, years: "1919-1936", certainty: 0.7, cites: [{source: S1, locator: "1919 to 1936"}], how_known: "The Britannica article."}
  - {value: "Sorbonne", role: "professor", kind: university, years: "from 1936", certainty: 0.7, cites: [{source: S1, locator: "1936"}], how_known: "The Britannica article."}
collaborators:
  - {value: "Lucien Febvre, cofounder of the Annales", relation: collaborator, roster_id: febvre-lucien, certainty: 0.7, cites: [{source: S1, locator: "Lucien Febvre"}], how_known: "The Britannica article. The roster id is in person_ids.csv."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 997"}], how_known: "The study roster."}
  controversies:
    - {value: "Britannica says he was captured by the Vichy police in March 1944, tortured, and killed by a German firing squad.", certainty: 0.7, cites: [{source: S1, locator: "firing squad"}], how_known: "The Britannica article."}
  data_quality_flags:
    - "Life facts rest on the Britannica Kids scholars article."
    - "The Strange Defeat sentence was read in a web extract, not in a scholarly edition."
    - "The royal-touch book and Feudal Society were not opened."
  open_questions:
    - "A sentence of his that says there is no God. That could score A."
    - "The 1941 funeral credo, opened in a scholarly printing."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Carole K. Fink"
    citation: "Fink, Carole K. 'Marc Bloch.' Britannica Kids, Scholars. Born 6 July 1886, Lyon. Died 16 June 1944, near Lyon. Les Rois thaumaturges, 1924. https://kids.britannica.com/scholars/article/Marc-Bloch/15674"
    url: "https://kids.britannica.com/scholars/article/Marc-Bloch/15674"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. Used for the life and the work."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, collaborators, review]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Marc Bloch"
    citation: "Bloch, Marc. L'Etrange defaite. Temoignage ecrit en 1940. Extract, Les Classiques des sciences sociales, UQAM. 'Je suis juif, sinon par la religion, que je ne pratique point.' https://classiques.uqam.ca/classiques/bloch_marc/etrange_defaite/etrange_defaite_extraits.html"
    url: "https://classiques.uqam.ca/classiques/bloch_marc/etrange_defaite/etrange_defaite_extraits.html"
    accessed: 2026-12-26
    reliability_note: "A web extract of the posthumous printing. Used for the religion sentence. A scholarly edition was not compared."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity, basics]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "Marc Bloch"
    citation: "Bloch, Marc. Funeral credo, printed as 'Le testament de Marc Bloch' with the UQAM PDF of L'Etrange defaite. The printing dates the text Clermont-Ferrand, 18 March 1943. https://classiques.uqam.ca/classiques/bloch_marc/etrange_defaite/bloch_defaite.pdf"
    url: "https://classiques.uqam.ca/classiques/bloch_marc/etrange_defaite/bloch_defaite.pdf"
    accessed: 2026-12-31
    reliability_note: "Web PDF of a posthumous printing. Other notices date the credo 1941. The date difference was not settled. Used for the refusal of Hebrew prayers and the sentence that he does not recognize the credo of an orthodoxy."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Marc Bloch

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Marc Bloch was born on 6 July 1886 in Lyon and died on 16 June 1944 near Lyon [S1]. Les Rois thaumaturges appeared in 1924 [S1]. In Strange Defeat he says he practices no religion [S2]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Lyon, Paris, Strasbourg, the Sorbonne, and the Resistance [S1].

## Contribution and impact

The span used is 1924-1940. The coarse band is 20c_early.

## Childhood and education

A French Jewish family, Louis-le-Grand, and the Ecole Normale [S1].

## Adult working worldview

He says he practices no religion [S2]. The funeral credo refuses an orthodoxy's credo and does not deny God [S4]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

Britannica places him in a French Jewish family [S1]. Context only.

## Timing

The age at the first lasting work is 38. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is history [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that says there is no God. The date of the funeral credo, 1941 or 1943.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article and the UQAM extract of Strange Defeat.
- 2026-12-31: Read the funeral credo in the UQAM PDF. No denial of God and no locus. A stays below the bar.
