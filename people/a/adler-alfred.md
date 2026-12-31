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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read a transcription of the 19 January 1929 New York Times interview. He says he is not an atheist, and that he is not a follower of any particular creed. Any religion that fosters the social sense is good. He does not place God and he does not deny God. A stays below the bar. Scores unchanged. Would not plot. The Times page image was not opened."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica scholars and Encyclopedia.com. In Social Interest he says the best conception hitherto gained for the elevation of humanity is the idea of God, and that every one conceives of God in a different way. That praises the idea. It does not place a God or deny one. A stays below the bar. B stays unknown. Would not plot. Draft, not reviewed."}

identity:
  id: adler-alfred
  display_name: "Alfred Adler"
  roster:
    canonical_name: "Alfred Adler"
    rank: 236
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: psychology
    field_bucket: psychology / neuroscience
  full_name: {value: "Alfred Adler", certainty: 1.0, cites: [{source: S1, locator: "Alfred Adler"}, {source: S2, locator: "Alfred Adler"}], how_known: "Britannica and Encyclopedia.com."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1870-02-07", certainty: 1.0, cites: [{source: S1, locator: "February 7, 1870"}, {source: S2, locator: "February 7, 1870"}], how_known: "Britannica and the Encyclopedia.com biography page."}
    place: {value: "Penzing, Austria", modern_name: "Vienna, Austria", polity_then: "Austria-Hungary", certainty: 0.7, cites: [{source: S1, locator: "Penzing, Austria"}, {source: S2, locator: "Vienna"}], how_known: "Britannica gives Penzing. Encyclopedia.com says Vienna. Penzing is the more specific place, at 0.7."}
  death:
    date: {value: "1937-05-28", certainty: 1.0, cites: [{source: S1, locator: "May 28, 1937"}, {source: S2, locator: "May 28, 1937"}], how_known: "Two sources."}
    place: {value: "Aberdeen, Scotland", certainty: 1.0, cites: [{source: S1, locator: "Aberdeen"}, {source: S2, locator: "Aberdeen, Scotland"}], how_known: "Two sources."}
  first_lasting_contribution_year: {value: 1907, certainty: 1.0, cites: [{source: S1, locator: "1907"}, {source: S2, locator: "1907"}], how_known: "Both pages date the study of organ inferiority to 1907."}
  era_bucket: {value: "1850 to 1949", certainty: 1.0, cites: [{source: S1, locator: "1907"}], how_known: "1907 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Austria"}], how_known: "Austria is Western Europe."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Vienna"}, {source: S2, locator: "Vienna"}], how_known: "The books named were written from Vienna. Later teaching was in New York. The earlier work is the span used."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "He"}], how_known: "Britannica uses he."}
  languages_of_work: {value: [German, English], certainty: 0.7, cites: [{source: S2, locator: "English as in his native German"}], how_known: "Encyclopedia.com."}
  occupations: {value: ["psychiatrist", "physician"], certainty: 1.0, cites: [{source: S1, locator: "psychiatrist"}, {source: S2, locator: "physician"}], how_known: "Britannica and Encyclopedia.com."}

contribution:
  primary_domain: psychology
  era_bucket: 20c_early
  fields: {value: ["individual psychology", "psychotherapy"], certainty: 0.7, cites: [{source: S1, locator: "individual psychology"}, {source: S2, locator: "Individualpsychologie"}], how_known: "The dated window used is 1907 to 1912. The coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "Study of Organ Inferiority and Its Psychical Compensation", year: 1907, kind: work, lasting: "Britannica says he suggested that persons try to compensate psychologically for a physical disability and its attendant feeling of inferiority.", certainty: 1.0, cites: [{source: S1, locator: "1907"}, {source: S2, locator: "1907"}], how_known: "Two sources."}
    - {value: "The Neurotic Constitution, outlining individual psychology", year: 1912, kind: work, lasting: "Britannica says individual psychology was first outlined in this book. Encyclopedia.com says he named the system Individualpsychologie in 1912.", certainty: 1.0, cites: [{source: S1, locator: "1912"}, {source: S2, locator: "1912"}], how_known: "Two sources. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Britannica: the term inferiority feeling, later widely called inferiority complex, though often inaccurately", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "inferiority feeling"}], how_known: "Britannica."}
  major_works:
    - {value: "The Neurotic Constitution", year: 1912, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1912"}], how_known: "Britannica."}
    - {value: "What Life Should Mean to You", year: 1931, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1931"}], how_known: "Britannica."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Individual psychology is lasting original work. Britannica treats the inferiority feeling as his introduction.", certainty: 0.7, cites: [{source: S1, locator: "individual psychology"}], how_known: "Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages read do not state the family religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Second of six children. Father Leopold Adler, a grain merchant. Mother from Moravia.", certainty: 0.7, cites: [{source: S2, locator: "Leopold Adler"}], how_known: "Encyclopedia.com."}
  household_circumstances: {value: UNKNOWN, how_known: "The father's trade is named. The household means are not described."}
  schooling:
    - {value: "University of Vienna Medical School, M.D., 1895.", stage: university, years: "to 1895", certainty: 1.0, cites: [{source: S1, locator: "1895"}, {source: S2, locator: "1895"}], how_known: "Two sources."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Encyclopedia.com calls German his native language. The childhood languages are not separately stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1907-1912", certainty: 1.0, cites: [{source: S1, locator: "1907"}, {source: S2, locator: "1912"}], how_known: "From the organ-inferiority study to The Neurotic Constitution. Both pages date those years."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In What Life Should Mean to You he says Individual Psychology arrives at the concern for fellow human beings in a scientific way, and that religion is one of the great strivings in that direction. He does not rank the two on a question of fact.", certainty: 0.7, cites: [{source: S3, locator: "scientific way"}], how_known: "What Life Should Mean to You, web text."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Social Interest says the idea of God is the best conception hitherto gained for the elevation of humanity, and that every one conceives of God in a different way. That treats the idea as a goal of perfection. It does not say that God exists, and it does not deny God. What Life Should Mean says he is not discussing whether ideas of God and godlikeness are right or wrong. CHRIST, ATHE, and AGNOS were considered and not coded.", note: "The idea-of-God sentence is quoted. It does not settle a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Against: he praises the idea of God and does not confess Christ."}
    - {code: ATHE, reason: "Against: he does not deny God in the pages read."}
    - {code: AGNOS, reason: "He says he is not discussing whether the ideas are right or wrong. That is a limit on the chapter, not a suspension of judgment on God."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The idea of God is praised as a conception of perfection. He says every one conceives of God in a different way. In 1929 he says he is not an atheist and not a follower of any particular creed. He does not say where God is, or that there is no God. A stays below the bar.", note: "Not an atheist is not a locus."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist under the P35 addendum: individual psychology, as Britannica describes it, is an interpretive theory of the psyche, not a listed laboratory result. The pages read do not say whether events have exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on divine reward or punishment was scored."}
    D_authority: {value: UNKNOWN, how_known: "The religion sentences rank social usefulness. They do not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "No sentence on whether one order covers every kind of being was scored (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "A is below the bar, and B is unknown. UNKNOWN takes precedence (P19).", note: "He would not plot."}
  statements:
    - text: "The best conception hitherto gained for the elevation of humanity is the idea of God. There can be no question that the idea of God really includes within it as a goal the movement towards perfection."
      cites: [{source: S4, locator: "idea of God"}]
      date: "1933"
      context: "Social Interest, the chapter on the meaning of life. The English translation read is the archive text. The German original was not compared."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The sentence praises the idea. It does not place a God. A stays below the bar. The book is after the 1907-1912 span. No change of view is documented."
    - text: "I am not here discussing whether these ideas are right or wrong: they are interpretations of life, they are meanings."
      cites: [{source: S3, locator: "right or wrong"}]
      date: "1931"
      context: "What Life Should Mean to You, the paragraph on godlikeness."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "He declines to say whether the ideas are right or wrong. That does not settle A."
    - text: "I am not an atheist, nor am I a follower of any particular creed. I believe that any religion that helps foster the social sense, the sense of social solidarity in the individual, that teaches him that all men are brothers, is good."
      cites: [{source: S6, locator: "I am not an atheist"}]
      date: "1929-01-19"
      context: "Interview at the Gramercy Park Hotel, printed in The New York Times. He has just spoken of criminals who want to play with the power of life and death, to be God."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "(interview) Read in a transcription that says it was checked against the Times page image. The page image was not opened here. Not used to score A."
  changes_over_life: []
  coder_notes: "Coder's call: A stays below the bar. The idea of God is treated as a conception. The 1929 interview says he is not an atheist and not a follower of any creed. B stays unknown. He would not plot."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born near Vienna. Father from the Burgenland. Mother from Moravia.", certainty: 0.7, cites: [{source: S2, locator: "Burgenland"}], how_known: "Encyclopedia.com. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the pages read."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1907-1912", certainty: 1.0, cites: [{source: S1, locator: "1907"}, {source: S2, locator: "1912"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 37, certainty: 1.0, cites: [{source: S1, locator: "1870"}, {source: S1, locator: "1907"}], how_known: "1907 minus 1870 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No statement was scored at 3 or 4.", certainty: 0.7, cites: [{source: S4, locator: "idea of God"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The God sentences read are from 1931 and 1933, after the span. No change of view is documented. They did not settle A.", certainty: 0.5, cites: [{source: S4, locator: "idea of God"}], how_known: "Social Interest."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is a psychology of goals and compensation, not a formal system.", certainty: 0.7, cites: [{source: S1, locator: "style of life"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "University of Vienna"}], how_known: "Lane B only."}
  circle_present: {value: "no", rationale: "He does not identify God with the world.", certainty: 0.5, cites: [{source: S4, locator: "idea of God"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. An idea of God praised as a goal, with no scored locus, is not the mid-basin shape."
  notes: "The books are Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The pages read do not state an adult religious affiliation. The idea of God is discussed as a conception."
  conformity_pressure:
    level: unknown
    evidence: "Encyclopedia.com says the Austrian government closed his clinics in 1934. That is a political closing. It is not documented here as a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions:
  - {value: "University of Vienna", role: "medical student, then physician", years: "to 1895", kind: university, certainty: 1.0, cites: [{source: S1, locator: "University of Vienna"}, {source: S2, locator: "University of Vienna"}], how_known: "Two sources."}
collaborators:
  - {value: "Sigmund Freud", relation: "rival or critic", note: "associated from 1902; the break is dated 1911", certainty: 1.0, cites: [{source: S1, locator: "1902"}, {source: S2, locator: "1911"}], how_known: "Britannica and Encyclopedia.com. Freud is not checked here against the roster."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 236"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Britannica gives the birth place as Penzing. Encyclopedia.com says Vienna."
    - "Social Interest was read in an Internet Archive text of the English translation."
  open_questions:
    - "A sentence of his that says God exists, or that there is no God. That would move A."
    - "The 1929 New York interview, if the newspaper page can be opened."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Editors"
    citation: "Alfred Adler. Britannica Kids, Scholars. Born 7 February 1870, Penzing. Died 28 May 1937, Aberdeen. Organ inferiority, 1907. The Neurotic Constitution, 1912. https://kids.britannica.com/scholars/article/Alfred-Adler/3744"
    url: "https://kids.britannica.com/scholars/article/Alfred-Adler/3744"
    accessed: 2026-12-26
    reliability_note: "The Britannica scholars article."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Adler, Alfred. Encyclopedia.com. Born 7 February 1870. Died 28 May 1937, Aberdeen. Organ inferiority, 1907. Individual psychology named in 1912. https://www.encyclopedia.com/people/medicine/psychology-and-psychiatry-biographies/alfred-adler"
    url: "https://www.encyclopedia.com/people/medicine/psychology-and-psychiatry-biographies/alfred-adler"
    accessed: 2026-12-26
    reliability_note: "The Encyclopedia.com biography."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, collaborators, religion_conformity]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Alfred Adler"
    year: 1931
    citation: "Adler, Alfred. What Life Should Mean to You. Web text. 'I am not here discussing whether these ideas are right or wrong.' https://adler.school/archivo/adler/original/1931%20What%20Life%20Should%20Mean%20to%20You"
    url: "https://adler.school/archivo/adler/original/1931%20What%20Life%20Should%20Mean%20to%20You"
    accessed: 2026-12-26
    reliability_note: "A web text of the 1931 book. The printed page was not compared."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "Alfred Adler"
    year: 1933
    citation: "Adler, Alfred. Social Interest: A Challenge to Mankind. Internet Archive text of the English translation. 'The best conception hitherto gained for the elevation of humanity is the idea of God.' https://archive.org/stream/in.ernet.dli.2015.172648/2015.172648.Social-Interest-A-Challenge-To-Mankind_djvu.txt"
    url: "https://archive.org/stream/in.ernet.dli.2015.172648/2015.172648.Social-Interest-A-Challenge-To-Mankind_djvu.txt"
    accessed: 2026-12-26
    reliability_note: "An OCR text of the English translation. The German original was not compared."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
  - id: S5
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S6
    type: primary
    kind: other
    author: "Alfred Adler"
    year: 1929
    citation: "Adler, Alfred. Interview. 'Adler Lays Crime to Inferiority Idea.' The New York Times, 19 January 1929, p. 22. Transcription at https://adler.school/archivo/adler/entrevistas/original/1929-01-19%20Adler%20Lays%20Crime%20to%20Inferiority%20Idea"
    url: "https://adler.school/archivo/adler/entrevistas/original/1929-01-19%20Adler%20Lays%20Crime%20to%20Inferiority%20Idea"
    accessed: 2026-12-31
    reliability_note: "A transcription that says it was checked against the Times page image. The page image was not opened here. Used as a check. Not used to score an axis."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Alfred Adler

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alfred Adler was born on 7 February 1870 and died on 28 May 1937 in Aberdeen [S1] [S2]. He published the organ-inferiority study in 1907 and The Neurotic Constitution in 1912 [S1] [S2]. In Social Interest he calls the idea of God the best conception hitherto gained for the elevation of humanity [S4]. In 1929 he says he is not an atheist and not a follower of any particular creed [S6]. A stays below the bar. B stays unknown. He would not plot. The chart image was not redrawn.

## Life and work

Vienna, the break with Freud, and the later teaching [S1] [S2].

## Contribution and impact

The span used is 1907 to 1912. The coarse band is 20c_early.

## Childhood and education

Vienna medical school, 1895 [S1] [S2].

## Adult working worldview

The idea of God is praised as a conception [S4]. A stays below the bar. B stays unknown. He would not plot.

## Heritage (context only)

The family places are context only [S2].

## Timing

He was 37 in 1907 [S1].

## Lane B notes (labeled belief model)

The work is a psychology of goals [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that places God or denies God.

## Research log

- 2026-12-26: Read Britannica scholars, Encyclopedia.com, What Life Should Mean to You, and Social Interest. The idea-of-God sentence did not settle A. B stays unknown. The chart image was not redrawn.
- 2026-12-31: Read a transcription of the 1929 Times interview. Not an atheist, and not a follower of any creed. A stays below the bar.
