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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read her 1963 preface to the Freud-Pfister letters. She calls the Freud household totally non-religious, and she says Pfister in clerical dress was like a visitor from another planet. That is a description of the household. It does not place God and does not deny God. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica and the Jewish Women's Archive. A BELOW_THRESHOLD: a reported interview explains her father's view of religion and does not state her own locus. B UNKNOWN: the listed work is psychoanalysis. Would not plot. Draft, not reviewed."}

identity:
  id: freud-anna
  display_name: "Anna Freud"
  roster:
    canonical_name: "Anna Freud"
    rank: 464
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: psychology
    field_bucket: psychology / neuroscience
  full_name: {value: "Anna Freud", certainty: 1.0, cites: [{source: S1, locator: "Anna Freud"}, {source: S2, locator: "Anna Freud"}], how_known: "Britannica and the Jewish Women's Archive agree."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1895-12-03", certainty: 1.0, cites: [{source: S1, locator: "Dec. 3, 1895"}, {source: S2, locator: "December 3, 1895"}], how_known: "Britannica and the Jewish Women's Archive agree. A photo caption on the Archive page says 1896. The body of that page says 1895."}
    place: {value: "Vienna", modern_name: "Vienna, Austria", polity_then: "Austria-Hungary", certainty: 1.0, cites: [{source: S1, locator: "Vienna"}, {source: S2, locator: "Vienna"}], how_known: "Britannica and the Jewish Women's Archive agree."}
  death:
    date: {value: "1982-10-09", certainty: 0.7, cites: [{source: S1, locator: "Oct. 9, 1982"}], how_known: "Britannica. One source. The Archive gives the year only."}
    place: {value: "London", modern_name: "London, United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "London"}], how_known: "Britannica. One source."}
  first_lasting_contribution_year: {value: 1927, certainty: 0.7, cites: [{source: S2, locator: "1927"}], how_known: "Introduction to the Technique of Child Analysis, 1927. The Jewish Women's Archive. Britannica names a 1927 paper on child psychoanalysis."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1927"}], how_known: "1927 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "Vienna"}, {source: S2, locator: "Vienna"}], how_known: "Austria is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "London"}], how_known: "The later clinic is in London. The United Kingdom is Western Europe. The earlier work was in Vienna."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "She"}], how_known: "Britannica uses she."}
  languages_of_work: {value: [German, English], certainty: 0.5, cites: [{source: S1, locator: "Das Ich und die Abwehrmechanismen"}, {source: S2, locator: "lecturing on child psychology in English"}], how_known: "The 1936 book is named in German. The Archive says she lectured in English after 1939. Held at 0.5."}
  occupations: {value: ["psychoanalyst"], certainty: 0.7, cites: [{source: S1, locator: "psychoanalyst"}], how_known: "Britannica."}

contribution:
  primary_domain: psychology
  era_bucket: 20c_early
  fields: {value: ["child psychoanalysis", "ego psychology", "defense mechanisms"], certainty: 0.7, cites: [{source: S1, locator: "1936"}, {source: S2, locator: "1927"}], how_known: "From the 1927 lectures to The Ego and the Mechanisms of Defense. The main work landed before 1945, so the coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "Introduction to the Technique of Child Analysis", year: 1927, kind: work, lasting: "The Archive calls it a seminal study that launched her career in child psychoanalysis.", certainty: 0.7, cites: [{source: S2, locator: "1927"}], how_known: "The Jewish Women's Archive. The book was not opened."}
    - {value: "The Ego and the Mechanisms of Defense", year: 1936, kind: work, lasting: "Britannica says the book gave a new impetus to ego psychology.", certainty: 0.7, cites: [{source: S1, locator: "1936"}], how_known: "Britannica. The book was not opened."}
    - {value: "Normality and Pathology in Childhood", year: 1968, kind: work, lasting: "Britannica calls it a summation of her thought. The Archive dates the book 1965.", certainty: 0.5, cites: [{source: S1, locator: "1968"}, {source: S2, locator: "1965"}], how_known: "The two pages disagree on the year. Held at 0.5."}
  evidence_of_impact: []
  major_works:
    - {value: "The Ego and the Mechanisms of Defense", year: 1936, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1936"}], how_known: "Britannica."}
    - {value: "Normality and Pathology in Childhood", year: 1968, kind: book, certainty: 0.5, cites: [{source: S1, locator: "1968"}], how_known: "Britannica. The Archive says 1965."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The child-analysis lectures and the defense-mechanism book are lasting original work in psychoanalysis.", certainty: 0.7, cites: [{source: S1, locator: "founder of child psychoanalysis"}], how_known: "Britannica."}

childhood:
  family_religion: {value: "The Jewish Women's Archive says she was born to a Jewish family.", certainty: 0.7, cites: [{source: S2, locator: "Jewish family"}], how_known: "The Archive. One source."}
  family_religious_practice: {value: UNKNOWN, how_known: "The pages used do not describe household practice."}
  parents_and_household:
    - {value: "Youngest of Sigmund and Martha Freud's six children.", certainty: 0.7, cites: [{source: S2, locator: "six children"}], how_known: "The Jewish Women's Archive."}
  household_circumstances: {value: UNKNOWN, how_known: "The pages do not describe the household beyond the family."}
  schooling:
    - {value: "Cottage Lyceum, Vienna, completed 1912.", stage: grammar or secondary school, years: "to 1912", certainty: 0.7, cites: [{source: S2, locator: "Cottage Lyceum"}], how_known: "The Jewish Women's Archive."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [German], certainty: 0.5, cites: [{source: S2, locator: "German education"}], how_known: "A later article was not used. The Archive says she was given a German education only in a page not opened here. Held at 0.5 from the Vienna birth."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1927-1968", certainty: 0.5, cites: [{source: S2, locator: "1927"}, {source: S1, locator: "1968"}], how_known: "From the 1927 lectures to Normality and Pathology. The end year is held at 0.5 because the Archive dates that book 1965."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages used do not give a sentence of hers on how psychoanalysis stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Nicholi reports that she explained her father's view of religion as childishness, and that she called Einstein childlike after being told he believed in God. That is reported speech about her father, plus a remark about Einstein. It does not confess or deny a God of her own. The code stays below the bar.", note: "ATHE was considered. The reported interview is why it was not scored."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: JUDA, reason: "The Jewish family. Not stated as an adult confession on the pages used."}
    - {code: ATHE, reason: "The reported remark about Einstein and the explanation of her father's view. Not scored from reported speech."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The Nicholi report says she asked what the difference was between atheism and agnosticism, explained that her father thought religion was childishness, and said Einstein was childlike. Her 1963 preface calls the Freud household totally non-religious (S5). That is a description of the household. She does not say where God is, or that there is no God. The evidence stays below the bar.", note: "The Hampstead conversation, as Nicholi reports it, and the 1963 preface were the passages checked."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). The listed lasting contributions are works of psychoanalysis. No sentence of hers on whether events have exceptions was read."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN, so the test cannot be applied (P19).", note: "A stays below the bar. She would not plot."}
  statements:
    - text: "Yes, he did. But Einstein was also really very childlike."
      cites: [{source: S3, locator: "childlike"}]
      context: "Reported by Armand Nicholi from a visit to Hampstead. He had asked about Einstein's belief in God, after asking why her father professed atheism."
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "secondary quotation"
      verified_on: 2026-12-26
      note: "Reported speech. Not scored as her own locus."
    - text: "In the totally non-religious Freud household Pfister, in his clerical garb and with the manners and behaviour of a pastor, was like a visitor from another planet."
      cites: [{source: S5, locator: "totally non-religious Freud household"}]
      date: "1963"
      context: "Preface to Psychoanalysis and Faith. She is describing the household of her childhood and the pastor who visited it."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "A non-religious household is not a denial of God and not a place for God."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The Nicholi report is reported speech, and it is mostly about her father. Coder's call: B stays unknown. She would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The pages used do not settle a heritage label beyond the Jewish family."}
  religious_heritage_by_birth: {value: "Jewish family", certainty: 0.7, cites: [{source: S2, locator: "Jewish family"}], how_known: "The Archive. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1927-1968", certainty: 0.5, cites: [{source: S2, locator: "1927"}, {source: S1, locator: "1968"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.7, cites: [{source: S1, locator: "1895"}, {source: S2, locator: "1927"}], how_known: "1927 minus 1895."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A stays below the bar and B is unknown.", certainty: 0.7, cites: [{source: S3, locator: "childlike"}], how_known: "The pages read."}
  worldview_during_major_work: {value: BELOW_THRESHOLD, how_known: "The reported interview does not place or deny God in her own scored words."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is psychoanalysis.", certainty: 0.7, cites: [{source: S1, locator: "psychoanalyst"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S2, locator: "Cottage Lyceum"}], how_known: "Not stated. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence of hers was read that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S3, locator: "childlike"}], how_known: "The pages read. Lane B only."}
  reading: "Lane B, as belief, not a finding. A psychoanalyst whose locus stays below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The reported interview is Lane A, as a check."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages used do not state an adult affiliation."
  conformity_pressure:
    level: unknown
    evidence: "The Archive says the family fled Austria as Jewish refugees in 1938. That is persecution by descent. The pages do not document a sanction for her own religious dissent."
  practice_gap:
    gap: unknown
    evidence: "The stated affiliation is unknown, so there is nothing to compare."

institutions:
  - {value: "Cottage Lyceum, Vienna", role: "pupil, later teacher", kind: other, certainty: 0.7, cites: [{source: S2, locator: "Cottage Lyceum"}], how_known: "The Jewish Women's Archive."}
  - {value: "Vienna Psycho-Analytic Society", role: "chairman, 1925-28", kind: academy or learned society, years: "1925-1928", certainty: 0.7, cites: [{source: S1, locator: "1925"}], how_known: "Britannica."}
  - {value: "Hampstead Child Therapy Course and Clinic", role: "founder and director", kind: other, years: "1947-1982", certainty: 0.7, cites: [{source: S1, locator: "1947"}], how_known: "Britannica."}
collaborators:
  - {value: "Dorothy Burlingham", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Dorothy Burlingham"}], how_known: "Britannica."}
  - {value: "Sigmund Freud", relation: family, roster_id: freud-sigmund, certainty: 0.7, cites: [{source: S1, locator: "Sigmund Freud"}], how_known: "Britannica."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 464"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "A photo caption on the Archive page gives the birth year as 1896. The body of that page and Britannica give 1895."
    - "Britannica dates Normality and Pathology in Childhood 1968. The Archive dates it 1965."
  open_questions:
    - "A sentence of hers, in her own words, that places or denies God. That could score A."
    - "The year of Normality and Pathology in Childhood."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Editors"
    citation: "Encyclopaedia Britannica. 'Anna Freud.' Born Dec. 3, 1895, Vienna. Died Oct. 9, 1982, London. Das Ich und die Abwehrmechanismen, 1936. Normality and Pathology in Childhood, 1968. https://www.britannica.com/biography/Anna-Freud"
    url: "https://www.britannica.com/biography/Anna-Freud"
    accessed: 2026-12-26
    reliability_note: "An encyclopedia article. Used for the life dates, the books, and the London clinic."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, institutions]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Jewish Women's Archive"
    citation: "Jewish Women's Archive. 'Anna Freud.' Born December 3, 1895, Vienna, to a Jewish family. Cottage Lyceum, 1912. Introduction to the Technique of Child Analysis, 1927. Normality and Pathology in Childhood, 1965. https://jwa.org/encyclopedia/article/freud-anna"
    url: "https://jwa.org/encyclopedia/article/freud-anna"
    accessed: 2026-12-26
    reliability_note: "A signed encyclopedia article. Used for the family, the school, and the 1927 book."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage]
  - id: S3
    type: secondary
    kind: book chapter
    author: "Armand M. Nicholi, Jr."
    citation: "Armand M. Nicholi, Jr. 'Introduction: Definition and Significance of a Worldview.' Psychiatry Online. Reports a Hampstead conversation: Anna Freud said Einstein believed in God and was childlike. https://psychiatryonline.org/doi/full/10.1176/appi.books.9781615377220.lg01"
    url: "https://psychiatryonline.org/doi/full/10.1176/appi.books.9781615377220.lg01"
    accessed: 2026-12-26
    reliability_note: "A chapter that reports a conversation. Used only as reported speech. A stays below the bar."
    source_quality: "scholarly reconstruction"
    used_for: [worldview]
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
    type: primary
    kind: "published work by the subject"
    author: "Anna Freud"
    year: 1963
    citation: "Freud, Anna. Preface to Psychoanalysis and Faith: The Letters of Sigmund Freud and Oskar Pfister. PEP Web, IPL 59:11 (1963). https://pep-web.org/content/IPL.059.0011A"
    url: "https://pep-web.org/content/IPL.059.0011A"
    accessed: 2026-12-31
    reliability_note: "Her preface, read on PEP Web. Used for the sentence that the Freud household was totally non-religious. Not a locus and not a denial of God."
    source_quality: "unofficial web copy"
    used_for: [worldview, childhood]
---

# Anna Freud

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Anna Freud was born on 3 December 1895 in Vienna and died on 9 October 1982 in London [S1][S2]. The child-analysis lectures appeared in 1927 [S2]. A stays below the bar. B is unknown. She would not plot. The chart image was not redrawn.

## Life and work

Vienna, then London after 1938 [S1][S2].

## Contribution and impact

The span used is 1927-1968. The coarse band is 20c_early.

## Childhood and education

The Cottage Lyceum [S2]. The Archive says she was born to a Jewish family [S2].

## Adult working worldview

A reported conversation calls Einstein childlike [S3]. Her 1963 preface calls the Freud household totally non-religious [S5]. A stays below the bar. B is unknown. She would not plot.

## Heritage (context only)

The Jewish family is the heritage line [S2]. Context only.

## Timing

The age at the first lasting work is 32. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is psychoanalysis [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of hers that places or denies God. The year of Normality and Pathology in Childhood.

## Research log

- 2026-12-26: Read Britannica, the Jewish Women's Archive, and Nicholi's chapter.
- 2026-12-31: Read the 1963 preface. A non-religious household is not a locus. A stays below the bar.
