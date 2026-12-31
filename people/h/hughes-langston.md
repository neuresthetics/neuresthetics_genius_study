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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the NPR transcript of the 24 March 1953 testimony. He says he has written religious poems, poems about Christ, and prayers, and that his own feeling is not what the poem is taken to mean. He does not place God and he does not deny God. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article. A stays below the bar: the childhood revival in The Big Sea is off the adult score, and the 1953 testimony calls Goodbye, Christ a satire on racketeering in religion. B UNKNOWN. Would not plot. Draft, not reviewed."}

identity:
  id: hughes-langston
  display_name: "Langston Hughes"
  roster:
    canonical_name: "Langston Hughes"
    rank: 340
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: poetry
    field_bucket: literature
  full_name: {value: "James Mercer Langston Hughes", certainty: 0.7, cites: [{source: S1, locator: "James Mercer Langston Hughes"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Lang-Hu", kind: "pen or art name", cites: [{source: S1, locator: "Lang-Hu"}]}

basics:
  birth:
    date: {value: "1901-02-01", certainty: 0.5, cites: [{source: S1, locator: "February 1, 1901?"}], how_known: "Britannica Kids prints 1901 with a question mark, and says research released in 2018 indicated he might have been born that year rather than 1902. Held at 0.5.", alternatives: [{value: "1902-02-01", note: "The older date, which the article says was long believed.", cites: [{source: S1, locator: "1902"}]}]}
    place: {value: "Joplin, Missouri", modern_name: "Joplin, Missouri, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Joplin, Missouri"}], how_known: "The article. One source."}
  death:
    date: {value: "1967-05-22", certainty: 0.7, cites: [{source: S1, locator: "May 22, 1967"}], how_known: "The article. One source."}
    place: {value: "Manhattan, New York", modern_name: "New York, New York, United States", certainty: 0.7, cites: [{source: S1, locator: "Manhattan, New York"}], how_known: "The article. One source."}
  first_lasting_contribution_year: {value: 1921, certainty: 0.7, cites: [{source: S1, locator: "June 1921"}], how_known: "The article says The Negro Speaks of Rivers was published in the June 1921 issue of The Crisis and brought him considerable attention."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1921"}], how_known: "1921 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Missouri"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Harlem"}], how_known: "Harlem and New York. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "poetry"}], how_known: "The poems and books named are English. The article also says he translated Lorca and Mistral."}
  occupations: {value: ["poet", "novelist", "playwright", "journalist"], certainty: 0.7, cites: [{source: S1, locator: "poetry and plays"}], how_known: "The article."}

contribution:
  primary_domain: literature
  era_bucket: 20c_early
  fields: {value: ["poetry", "fiction", "drama"], certainty: 0.7, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1961"}], how_known: "From The Negro Speaks of Rivers in 1921 to Black Nativity in 1961. Most years of 1921-1961 fall before 1950, so the coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "The Negro Speaks of Rivers", year: 1921, kind: work, lasting: "The article says the poem, published in The Crisis in June 1921, brought him considerable attention.", certainty: 0.7, cites: [{source: S1, locator: "June 1921"}], how_known: "The article. He is not a scientist under P30."}
    - {value: "The Weary Blues", year: 1926, kind: work, lasting: "The article says Knopf published the collection in 1926 after Carl Van Vechten introduced the poems.", certainty: 0.7, cites: [{source: S1, locator: "1926"}], how_known: "The article. The book was not opened."}
    - {value: "Montage of a Dream Deferred, including Harlem", year: 1951, kind: work, lasting: "The article says the 1951 cycle introduced Harlem, his most famous poem.", certainty: 0.7, cites: [{source: S1, locator: "1951"}], how_known: "The article."}
    - {value: "Black Nativity", year: 1961, kind: work, lasting: "The article says the gospel play was an international success and became a Christmas tradition in many Black churches.", certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "The article. A play that retells the birth of Jesus is not a confession of his own locus."}
  evidence_of_impact:
    - {value: "The article calls him an important figure in the Harlem Renaissance.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "Harlem Renaissance"}], how_known: "The Britannica article."}
  major_works:
    - {value: "The Weary Blues", year: 1926, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1926"}], how_known: "The article. Not opened."}
    - {value: "The Big Sea", year: 1940, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1940"}], how_known: "The article. The Salvation chapter was read in a web copy."}
    - {value: "Montage of a Dream Deferred", year: 1951, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1951"}], how_known: "The article."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The poems and the Harlem Renaissance standing are lasting original work in literature.", certainty: 0.7, cites: [{source: S1, locator: "Harlem Renaissance"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Britannica article does not name the household religion. The Big Sea places a revival at Auntie Reed's church. That is the aunt's church, not a stated family creed."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated on the Britannica page."}
  parents_and_household:
    - {value: "Parents Carrie Hughes, née Langston, and James Nathaniel Hughes, who separated soon after his birth. He was raised by his mother and grandmother.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "Carrie Hughes"}], how_known: "The article."}
  household_circumstances: {value: "After his grandmother's death he and his mother moved through half a dozen cities before settling in Cleveland.", certainty: 0.7, cites: [{source: S1, locator: "Cleveland"}], how_known: "The article."}
  schooling:
    - {value: "High school in Cleveland, Ohio.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "high school in Cleveland"}], how_known: "The article."}
    - {value: "Columbia University from 1921, left after a year. Later Lincoln University in Pennsylvania, degree in 1929.", stage: university, years: "1921-1929", certainty: 0.7, cites: [{source: S1, locator: "Columbia"}, {source: S1, locator: "1929"}], how_known: "The article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Cleveland"}], how_known: "Inferred. Not named."}
  notable_events:
    - {value: "The Big Sea says that when he was going on thirteen he sat through a revival at his aunt's church, did not see Jesus, and later wrote that he did not believe there was a Jesus any more. That is childhood, and it is off the adult score (P29).", certainty: 0.7, cites: [{source: S2, locator: "going on thirteen"}], how_known: "The Salvation chapter, read in a web copy of The Big Sea."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1921-1961", certainty: 0.7, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1961"}], how_known: "From The Negro Speaks of Rivers to Black Nativity. He died in 1967. The Panther and the Lash is posthumous and was not used to extend the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not say how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "Checked The Big Sea chapter Salvation, the 1953 Senate testimony, and the Britannica article. The childhood sentence is off the adult score. In 1953 he calls Goodbye, Christ a satirical poem about racketeering in religion, and he says he has written religious poems and prayers. He does not confess a God, and he does not deny one.", note: "The testimony is the adult evidence, and it does not settle a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Black Nativity and the religious poems. Writing a gospel play is not a confession. Not scored."}
    - {code: ATHE, reason: "The 1932 poem says goodbye to Christ. In 1953 he says the poem is satire and that he does not believe in the villain he writes. Not scored as atheism."}
    - {code: AGNOS, reason: "Not stated. He does not say he suspends judgment."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The childhood sentence in The Big Sea is off the adult score (P29). The 1953 testimony explains Goodbye, Christ as satire on the misuse of religion, and he says he has written prayers. He does not say where God is, or that there is no God.", note: "The testimony is under the bar for a locus."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). No sentence on whether physical events have exceptions was read in the pages used."}
    C_ledger: {value: UNKNOWN, how_known: "The revival sermon in the childhood chapter pictures hell. That is the preacher's sermon in a childhood scene, not an adult ledger."}
    D_authority: {value: UNKNOWN, how_known: "No sentence ranking revelation against observation was read."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar, and B is unknown. The test cannot come out true or false (P4).", note: "He would not plot."}
  statements:
    - text: "But I was really crying because I couldn't bear to tell her that I had lied, that I had deceived everybody in the church, that I hadn't seen Jesus, and that now I didn't believe there was a Jesus any more, since he didn't come to help me."
      cites: [{source: S2, locator: "didn't believe there was a Jesus"}]
      date: "1940"
      context: "The Big Sea, chapter Salvation. He is writing about the night he was going on thirteen, at his aunt's church."
      axes: [A_locus]
      kind: autobiography
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Childhood. Not the adult score (P29). Read on the Toronto Metropolitan University Pressbooks copy."
    - text: "That poem is merely the story of racketeering in religion"
      cites: [{source: S3, locator: "racketeering in religion"}]
      date: "1953-03-24"
      context: "Testimony before the Senate Permanent Subcommittee on Investigations, answering Senator Dirksen on Goodbye, Christ."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-12-26
      note: "(interview) Read on the NPR transcript page. The hearing record itself was not opened. He also says he has written many religious poems and prayers. The sentence does not place God or deny God."
  changes_over_life:
    - {value: "The 1940 autobiography records a childhood loss of belief that Jesus existed, after the revival. That change is before the working years.", certainty: 0.7, cites: [{source: S2, locator: "going on thirteen"}], how_known: "The Big Sea. Childhood, not the adult code."}
  coder_notes: "Coder's call: A and the code stay below the bar. The childhood disbelief is off-point. The 1953 testimony treats the poem as satire and does not state a locus. B stays unknown. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The article describes his writing on African American experience. A heritage label of his own was not taken from that."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated on the Britannica page."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "The revival in The Big Sea is a childhood scene. A baptism was not stated on the pages used."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1921-1961", certainty: 0.7, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1961"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 20, certainty: 0.5, cites: [{source: S1, locator: "1901?"}, {source: S1, locator: "1921"}], how_known: "1921 minus 1901, no month adjustment (P30). The birth year is held at 0.5, so the age is 0.5. If the birth year is 1902, the age is 19."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is below the bar. B is unknown.", certainty: 0.7, cites: [{source: S3, locator: "racketeering in religion"}], how_known: "The testimony."}
  worldview_during_major_work: {value: "The 1953 testimony, inside the span, does not settle a locus.", certainty: 0.7, cites: [{source: S3, locator: "1953"}], how_known: "The testimony."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is poetry and prose. No geometric form was scored.", certainty: 0.7, cites: [{source: S1, locator: "poetry"}], how_known: "The article. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was scored. Lane B only."}
  circle_present: {value: "unclear", rationale: "No adult sentence was scored that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S3, locator: "racketeering in religion"}], how_known: "The testimony. Lane B only."}
  reading: "Lane B, as belief, not a finding. A locus below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The childhood revival is Lane A context. It is not a Lane B finding."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "The 1953 testimony discusses religion and the poem. It does not state an adult church membership of his own. The Britannica article does not name one."
    cites: [{source: S3, locator: "religious poems"}, {source: S1, locator: "the article"}]
  conformity_pressure:
    level: unknown
    evidence: "The 1953 hearing pressed him on the poem. That is a political hearing about communism and about a poem. It was not coded as a sanction for religious dissent as such."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare with practice."

institutions:
  - {value: "Columbia University", role: "student, 1921, left after a year", kind: university, years: "1921", certainty: 0.7, cites: [{source: S1, locator: "Columbia"}], how_known: "The article."}
  - {value: "Lincoln University", role: "student, degree 1929", kind: university, years: "to 1929", certainty: 0.7, cites: [{source: S1, locator: "Lincoln University"}], how_known: "The article."}
collaborators:
  - {value: "Carl Van Vechten, who introduced the poems to Knopf", relation: "mentor or employer", certainty: 0.7, cites: [{source: S1, locator: "Carl Van Vechten"}], how_known: "The article. No roster id was checked for this name in this run."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 340"}], how_known: "The study roster."}
  controversies:
    - {value: "The article records criticism of the 1927 collection's title and of the frank depictions. That is not a worldview score.", certainty: 0.7, cites: [{source: S1, locator: "Fine Clothes to the Jew"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one Britannica article."
    - "The birth year is printed with a question mark."
    - "The Big Sea chapter was read in a web copy. The 1953 text was read on an NPR transcript page, not in the hearing record."
  open_questions:
    - "An adult sentence of his, outside a poem and outside the hearing, that places God or denies God."
    - "A sentence on whether events have exceptions. That could score B."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Langston Hughes.' Britannica Kids, Scholars. Born 1 February 1901?, Joplin. Died 22 May 1967, Manhattan. The Negro Speaks of Rivers, 1921. The Weary Blues, 1926. The Big Sea, 1940. Montage of a Dream Deferred, 1951. Black Nativity, 1961. https://kids.britannica.com/scholars/article/Langston-Hughes/41428"
    url: "https://kids.britannica.com/scholars/article/Langston-Hughes/41428"
    accessed: 2026-12-26
    reliability_note: "A Britannica article. One source for the life facts, so those stay at 0.7, and the birth year stays at 0.5 because the page questions it."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Langston Hughes"
    year: 1940
    citation: "Hughes, Langston. 'Salvation.' The Big Sea, 1940. Web copy, Toronto Metropolitan University Pressbooks. https://pressbooks.library.torontomu.ca/thebigsea/chapter/salvation/"
    url: "https://pressbooks.library.torontomu.ca/thebigsea/chapter/salvation/"
    accessed: 2026-12-26
    reliability_note: "His autobiography, read in a web copy. Used for the childhood scene. Not used as the adult score."
    source_quality: "unofficial web copy"
    used_for: [childhood, worldview]
  - id: S3
    type: primary
    kind: other
    author: "Langston Hughes"
    year: 1953
    citation: "Hughes, Langston. Testimony before the Senate Permanent Subcommittee on Investigations, 24 March 1953. Transcript page, NPR. https://legacy.npr.org/programs/atc/features/2003/may/mccarthy/hughes.html"
    url: "https://legacy.npr.org/programs/atc/features/2003/may/mccarthy/hughes.html"
    accessed: 2026-12-26
    reliability_note: "A transcript page of his testimony. The hearing record was not opened. Used for the adult reading of the poem."
    source_quality: "primary / own words"
    used_for: [worldview, religion_conformity, timing]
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

# Langston Hughes

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Langston Hughes was born on 1 February 1901 or 1902 in Joplin and died on 22 May 1967 in Manhattan [S1]. The Negro Speaks of Rivers was published in 1921 [S1]. The Big Sea records a childhood night when he did not see Jesus [S2]. In 1953 he called Goodbye, Christ a poem about racketeering in religion [S3]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Joplin, Cleveland, Columbia, Harlem, and Lincoln University [S1].

## Contribution and impact

The span used is 1921 to 1961. The coarse band is 20c_early.

## Childhood and education

Raised by his mother and grandmother after the parents separated [S1]. The revival at his aunt's church is in The Big Sea [S2]. That scene is childhood.

## Adult working worldview

The 1953 testimony does not place God and does not deny God [S3]. A stays below the bar. B is unknown. He would not plot.

## Heritage (context only)

No heritage line was taken from the pages used.

## Timing

He was about 20 in 1921, depending on the birth year [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is poetry [S1]. No circle was scored. Belief, not a finding.

## Open questions

An adult sentence that places God or denies God. A sentence on physical events.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article, the Salvation chapter, and the NPR transcript of the 1953 testimony. Goodbye, Christ was read in secondary quotations and was not used as a confession, because the 1953 testimony gives his own account of the poem.
- 2026-12-31: Re-read the 1953 testimony. Religious poems and prayers. A stays below the bar.
