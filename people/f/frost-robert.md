---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-14)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-14
  last_updated: 2026-12-14
  change_log:
    - {date: 2026-12-14, by: "Grok Bot", summary: "Record created. Life from Thompson's chronology in Selected Letters. A 1 at 0.7 from the 1916 letter and Accidentally on Purpose. B 2 at 0.7 from that poem: rings and a purpose from the first. mid_basin has no branch. Would plot dark and hollow. Draft, not reviewed."}

identity:
  id: frost-robert
  display_name: "Robert Frost"
  roster:
    canonical_name: "Robert Frost"
    rank: 380
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: poetry
    field_bucket: literature
  full_name: {value: "Robert Lee Frost", certainty: 0.7, cites: [{source: S1, locator: "26 March 1874, Robert Lee Frost"}], how_known: "Thompson's chronology in Selected Letters. One scholarly edition."}
  native_name: {value: UNKNOWN, how_known: "The letters and the poem are English."}
  aliases:
    - {name: "Robert Lee Frost", kind: other}

basics:
  birth:
    date: {value: "1874-03-26", certainty: 0.5, cites: [{source: S1, locator: "chronology, birth year"}], how_known: "Thompson gives 26 March 1874 from the father's October 1874 letter, the Harvard class report of 1875, and the 1895 marriage license. Frost later told Who's Who 26 March 1875. The two years cannot both be the birth year, so 0.5 (P25).", alternatives: [{value: "1875-03-26", note: "The year Frost gave Who's Who from 1916 on. Thompson calls it an error.", cites: [{source: S1, locator: "Who's Who, 1916-1917"}]}]}
    place: {value: "San Francisco", modern_name: "San Francisco, California", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "26 March 1874, San Francisco"}], how_known: "The same chronology. The year is disputed. The city is not."}
  death:
    date: {value: "1963-01-29", certainty: 0.7, cites: [{source: S1, locator: "29 Jan. 1963"}], how_known: "Thompson's chronology. One scholarly edition."}
    place: {value: "Peter Bent Brigham Hospital, Boston", modern_name: "Boston, Massachusetts", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Peter Bent Brigham Hospital"}], how_known: "The chronology says he died there. Ashes were interred later at Old Bennington, Vermont. That is not the place of death."}
  first_lasting_contribution_year: {value: 1913, certainty: 0.7, cites: [{source: S1, locator: "April 1913, A Boy's Will"}], how_known: "A Boy's Will, London, about the first of April 1913. North of Boston is 15 May 1914. The privately printed Twilight of 1894 was two copies and he destroyed his own. It is not the lasting book."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1913"}], how_known: "1913 falls in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "San Francisco"}], how_known: "San Francisco is in the United States, which is North America in the region list."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Franconia, Amherst, In the Clearing"}], how_known: "The long base after 1915 is New England. The London years are 1912 to 1915. The region used is the later base."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "chronology, he"}], how_known: "Thompson's chronology. One source."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the letters"}, {source: S2, locator: "the poem"}], how_known: "The letters and Accidentally on Purpose are English."}
  occupations: {value: ["poet", "teacher"], certainty: 0.7, cites: [{source: S1, locator: "Amherst, 1917"}], how_known: "The chronology: the books, and teaching at Amherst from January 1917."}

contribution:
  primary_domain: literature
  era_bucket: 20c_early
  fields: {value: ["poetry"], certainty: 0.7, cites: [{source: S1, locator: "A Boy's Will"}, {source: S2, locator: "In the Clearing"}], how_known: "The lasting work is the poetry, from A Boy's Will (1913) through In the Clearing (26 March 1962). Most of that span is before 1950, so the coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "A Boy's Will", year: 1913, kind: work, lasting: "His first published book of poems, London, David Nutt, about the first of April 1913.", certainty: 0.7, cites: [{source: S1, locator: "April 1913"}], how_known: "Thompson's chronology."}
    - {value: "North of Boston", year: 1914, kind: work, lasting: "The second book, London, 15 May 1914.", certainty: 0.7, cites: [{source: S1, locator: "15 May 1914"}], how_known: "Thompson's chronology."}
    - {value: "In the Clearing", year: 1962, kind: work, lasting: "The late book, published 26 March 1962. Accidentally on Purpose is in it.", certainty: 0.7, cites: [{source: S1, locator: "26 Mar. 1962"}, {source: S2, locator: "title page and the poem"}], how_known: "The chronology dates the book. The poem was read in the Internet Archive text of that book."}
  evidence_of_impact:
    - {value: "Pulitzer Prize for Collected Poems, 1924; for A Further Range; and for A Witness Tree.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Pulitzer entries"}], how_known: "Thompson's chronology names these three. A fourth Pulitzer was not in the lines read."}
    - {value: "Congressional Gold Medal, presented by President Kennedy, 26 March 1962.", kind: other, certainty: 0.7, cites: [{source: S1, locator: "26 Mar. 1962, White House"}], how_known: "Thompson's chronology."}
  major_works:
    - {value: "A Boy's Will", year: 1913, kind: book, certainty: 0.7, cites: [{source: S1, locator: "April 1913"}], how_known: "Thompson's chronology. The book was not opened for a God sentence."}
    - {value: "North of Boston", year: 1914, kind: book, certainty: 0.7, cites: [{source: S1, locator: "15 May 1914"}], how_known: "Thompson's chronology. Not opened for a God sentence."}
    - {value: "Accidentally on Purpose", year: 1960, kind: other, certainty: 0.7, cites: [{source: S2, locator: "Cluster of Faith"}], how_known: "In In the Clearing. The Atlantic printed it in March 1961. A 1960 Christmas card printing was not opened."}
    - {value: "In the Clearing", year: 1962, kind: book, certainty: 0.7, cites: [{source: S1, locator: "26 Mar. 1962"}, {source: S2, locator: "title page"}], how_known: "Holt, Rinehart and Winston, 1962. Read as an Internet Archive OCR."}
  honours:
    - {value: "Pulitzer Prizes named in the chronology", year: 1924, certainty: 0.7, cites: [{source: S1, locator: "Pulitzer entries"}], how_known: "See evidence of impact. The years of the later two were not copied cleanly from the OCR."}
  definition_fit: {value: "clearly meets", rationale: "A Boy's Will, North of Boston, and In the Clearing are lasting books of poems.", certainty: 0.7, cites: [{source: S1, locator: "1913, 1914, 1962"}], how_known: "Thompson's chronology."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Thompson's introduction says the mother nurtured a religious faith. That sentence was not used. No denomination was read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated in the pages used."}
  parents_and_household:
    - {value: "Father, William Prescott Frost, Jr., a journalist in San Francisco. Died of tuberculosis there on 5 May 1885.", name: "William Prescott Frost, Jr.", role: father, certainty: 0.7, cites: [{source: S1, locator: "father, 5 May 1885"}], how_known: "Thompson's chronology."}
    - {value: "Mother, Isabelle Moodie Frost, a teacher. Born at Leith, Scotland. Reached San Francisco in November 1873.", name: "Isabelle Moodie Frost", role: mother, certainty: 0.7, cites: [{source: S1, locator: "Isabelle Moodie"}], how_known: "Thompson's chronology."}
  household_circumstances: {value: "After the father's death in 1885 the mother took the children to Lawrence, Massachusetts, and then taught in Salem, New Hampshire.", certainty: 0.7, cites: [{source: S1, locator: "1885, Salem"}], how_known: "Thompson's chronology."}
  schooling:
    - {value: "Lawrence High School, Massachusetts, a four-year course from September 1888. Graduated June 1892, sharing valedictorian honors. Class poet.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "1888-1892, Lawrence High School"}], how_known: "Thompson's chronology."}
    - {value: "Dartmouth College, from September 1892, for less than one semester.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "September 1892, Dartmouth"}], how_known: "Thompson's chronology."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading:
    - {value: "W. H. Prescott, The Conquest of Mexico, read by spring 1890, when he wrote La Noche Triste from it.", certainty: 0.7, cites: [{source: S1, locator: "spring 1890, Prescott"}], how_known: "Thompson's chronology. He was about 16."}
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Lawrence High School"}], how_known: "The school poems are English. No other childhood language was named."}
  notable_events:
    - {value: "His father died on 5 May 1885, when Robert was 11 if the birth year is 1874.", certainty: 0.5, cites: [{source: S1, locator: "5 May 1885"}], how_known: "The death date is in the chronology. The age uses the disputed birth year."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1913-1962", certainty: 0.7, cites: [{source: S1, locator: "1913 and 26 Mar. 1962"}], how_known: "From A Boy's Will to In the Clearing. He died on 29 January 1963, so the span does not pass his death."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In Accidentally on Purpose the universe is things going round in rings, and it had a purpose from the first. Whose purpose, he leaves to the scientific wits. Intention, purpose, and design are near enough for him to the Divine.", certainty: 0.7, cites: [{source: S2, locator: "rings; scientific wits; the Divine"}], how_known: "The poem in In the Clearing. The Atlantic of March 1961 prints the same design lines, with Don't you believe it where the book has Never believe it."}
  primary_system: {value: CHRIST, basis: consistent_private_letters, certainty: 0.5, cites: [{source: S1, locator: "27 October 1917"}, {source: S3, locator: "Selected Letters, pp. 525-526"}], how_known: "The 1917 letter says he cannot be other than orthodox in religion. A 22 April 1947 letter to G. R. Elliott, quoted by later writers from Selected Letters pages 525-526, says he is an orthodox Old Testament, original Christian. That page was not opened. Primary check pending, so not above 0.5.", alternatives: [{value: BELOW_THRESHOLD, note: "If the Elliott sentence is not his, orthodox in religion and one God do not name a church.", cites: [{source: S1, locator: "27 October 1917"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The design lines are the same Christian picture, not a second published system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Orthodox in religion in the 1917 letter, and the quoted Elliott sentence names an original Christian. The Elliott page was not opened, so the code stays at 0.5."}
    - {code: CLASS_THEISM, reason: "The poem argues from the world's design. He also speaks as orthodox in religion, and the Christian sentence, if his, is the confession. Not used as the primary."}
    - {code: DEISM, reason: "Against: nothing read rejects revelation. The 1917 letter keeps religion and salvation."}
    - {code: CLTHEI, reason: "Against: no sentence read says that petition or miracles are how events go."}
    - {code: ATHE, reason: "Against: the 1916 letter says there is one God."}
  lio_axes:
    A_locus: {value: 1, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S1, locator: "11 January 1916"}, {source: S2, locator: "the Divine"}], how_known: "Two documents. The 11 January 1916 letter to Louis Untermeyer says there is one God and that he is still One. The poem says design is near enough to the Divine, and it does not identify that Divine with the rings. Certainty stays 0.7. The creed sentence that names Christ was not opened.", alternatives: [{value: 0, note: "If one God, still One, is the full transcendent pole, A is 0. The poem still leaves whose purpose open.", cites: [{source: S1, locator: "there is one"}]}, {value: 2, note: "If His or Hers or Its is a real suspension, A is 2. The 1916 letter answers with he and One.", cites: [{source: S2, locator: "His or Hers or Its"}]}], rationale: "Leans to a transcendent person. There is one God, still One, and a Divine of design. He does not say God is the world. He does not spell a full outside-the-world creed in the lines used, so not 0."}
    B_cause: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "rings and purpose"}], how_known: "Scored on the account of nature (P6). One poem. The Atlantic printing agrees on these lines. Certainty is 0.7, not 1.0, because a poem can be a pose and because purpose-from-the-first can be read as one origin beside the rings (B 3).", alternatives: [{value: 3, note: "If the purpose is only a first design, and the rings are the later law, B is 3. The poem puts the purpose through the breeding, not in one stated exception.", cites: [{source: S2, locator: "from the first"}]}], rationale: "The universe is balls going round in rings, and it was not rolling blind. It had a purpose from the first, to produce purpose. He does not say ordinary events are miraculous, and he does not say there is no exception. Regularity and a purpose through the process are both in the one picture. That is B 2."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "The 27 October 1917 letter says he cannot escape salvation. The paragraph is playful about gloom and not writing glad stuff. It does not settle reward and punishment.", note: "The sentence is in the letter to Untermeyer. It was not scored."}
    D_authority: {value: UNKNOWN, how_known: "He leaves whose purpose it was to the scientific wits, and he still takes design as near enough to the Divine. That does not say which one outranks the other on facts about nature."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being, or on a hidden exception for a group (P7). Salvation in the 1917 letter is C, and it stays below the bar."}
  mid_basin: {value: TODO, how_known: "A is 1 at 0.7 and B is 2 at 0.7. The test has no branch for A at most 1 with B at 2 (P4, P6). Not scored true or false.", note: "The alternative B 3 would meet the true branch if it were the value. It is not the value. Not decided here."}
  statements:
    - text: "If there were no God —but there is one, that’s just the point [...] He is still One."
      cites: [{source: S1, locator: "letter 143, to Louis Untermeyer, about 11 January 1916"}]
      date: "1916-01-11"
      context: "A private letter to Louis Untermeyer, Franconia. The archive OCR of Selected Letters misreads three words in the same sentence (altars, back, still). Those words are not quoted."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-14
      note: "Read in the Internet Archive OCR of Thompson's Selected Letters. The clear clauses are quoted."
    - text: "I can’t be other than orthodox in politics love and religion: I can't escape salvation."
      cites: [{source: S1, locator: "letter 170, to Louis Untermeyer, 27 October 1917"}]
      date: "1917-10-27"
      context: "A private letter to Louis Untermeyer, Amherst. The archive OCR prints pohtics and dambdest. Politics is the word. The damnedest clause is not quoted."
      axes: [C_ledger]
      kind: "private letter"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-14
      note: "The salvation clause is playful in the paragraph. It was not scored on C."
    - text: "The things but balls all going round in rings. [...] Never believe it. At the very worst / It must have had the purpose from the first / To produce purpose as the fitter bred: / We were just purpose coming to a head. / Whose purpose was it? His or Hers or Its? / Let’s leave that to the scientific wits. / Grant me intention, purpose, and design — / That’s near enough for me to the Divine."
      cites: [{source: S2, locator: "Accidentally on Purpose"}]
      date: "1962"
      context: "Accidentally on Purpose, in In the Clearing (1962), in the cluster headed Cluster of Faith. The Atlantic, March 1961, prints Don't you believe it where this book prints Never believe it."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-14
      note: "The book text. Word spaces in the OCR were closed. The Atlantic text was not opened past the search extract, which agrees on the design lines."
  changes_over_life: []
  coder_notes: "Coder's call: A is 1 at 0.7. B is 2 at 0.7, not 3. The purpose runs through the breeding, so it is not one limited exception. mid_basin stays TODO. The test has no branch. CHRIST stays at 0.5 because the Elliott page was not opened. He would plot dark and hollow. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Mother born at Leith, Scotland, of Scottish parentage. Father born at Kingston, New Hampshire.", certainty: 0.7, cites: [{source: S1, locator: "Isabelle Moodie; William Prescott Frost, Jr."}], how_known: "Thompson's chronology. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "No baptism or childhood church was read."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1913-1962", certainty: 0.7, cites: [{source: S1, locator: "1913 and 1962"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 39, certainty: 0.5, cites: [{source: S1, locator: "1874 and 1913"}], how_known: "1913 minus 1874, no month adjustment (P30). The birth year is disputed, so the age is 0.5. If the year is 1875, the age is 38."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 1 and B is 2. Neither is 3 or 4. No LIO-type view was found."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored axes are 1 and 2.", certainty: 0.7, cites: [{source: S2, locator: "the poem"}, {source: S1, locator: "11 January 1916"}], how_known: "Neither axis is at 3 or 4."}
  worldview_during_major_work: {value: "The 1916 and 1917 letters and the 1962 poem are inside 1913-1962. A Boy's Will and North of Boston were not opened for an earlier sentence.", certainty: 0.5, cites: [{source: S1, locator: "1913"}], how_known: "Earlier works not read for a God sentence."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is poetry, not a formal system of definition and consequence.", certainty: 0.7, cites: [{source: S1, locator: "A Boy's Will"}], how_known: "The chronology. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S1, locator: "Lawrence High School"}], how_known: "Schooling is recorded. A geometric form is not."}
  circle_present: {value: "no", rationale: "He keeps one God, still One, and a Divine of design. He does not identify God with the world.", certainty: 0.7, cites: [{source: S1, locator: "there is one"}, {source: S2, locator: "the Divine"}], how_known: "The letter and the poem. Lane B only."}
  reading: "Lane B, as belief, not a finding. A God who is one, and a nature of rings plus purpose, is not the labeled circle. The fear hypothesis is not applied."
  notes: "The letters and the poem are Lane A. This block does not change them."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The 1917 letter says he is orthodox in religion. A 1947 letter that calls him an original Christian is quoted at Selected Letters pages 525-526 and was not opened. No church label was set from the unchecked sentence."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: unknown
    evidence: "No church label was set, so there is nothing to compare."

institutions:
  - {value: "Lawrence High School", role: "student, 1888-1892", kind: other, years: "1888-1892", certainty: 0.7, cites: [{source: S1, locator: "Lawrence High School"}], how_known: "Thompson's chronology."}
  - {value: "Dartmouth College", role: "student, less than one semester, from September 1892", kind: university, years: "1892", certainty: 0.7, cites: [{source: S1, locator: "Dartmouth"}], how_known: "Thompson's chronology."}
  - {value: "Amherst College", role: "teacher from January 1917 until May 1920; later ties are in the chronology", kind: university, years: "1917-1920", certainty: 0.7, cites: [{source: S1, locator: "January 1917, Amherst"}], how_known: "Thompson's chronology. Later returns were not copied."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 380"}], how_known: "The study roster."}
  controversies:
    - {value: "The birth year. Documents Thompson cites say 1874. Frost later used 1875.", certainty: 0.5, cites: [{source: S1, locator: "chronology, birth year"}], how_known: "Named on the birth date."}
  data_quality_flags:
    - "Birth year 1874 against the 1875 Frost gave Who's Who. Certainty 0.5."
    - "The 11 January 1916 and 27 October 1917 letters were read in an Internet Archive OCR. Misread words were not quoted."
    - "Accidentally on Purpose was read in an Internet Archive OCR of In the Clearing. The Atlantic, March 1961, was not opened past a search extract. It has Don't you believe it where the book has Never believe it."
    - "The 22 April 1947 letter to G. R. Elliott, Selected Letters pages 525-526, was not opened. CHRIST stays at 0.5."
    - "A Boy's Will and North of Boston were not opened for a God sentence."
  open_questions:
    - "mid_basin has no branch (A 1 at 0.7, B 2 at 0.7). Not decided here. Same shape as MacIntyre."
    - "Open Selected Letters pages 525-526. If the Elliott sentence is his, CHRIST can be reconsidered. A and B do not depend on it."
    - "A Boy's Will and North of Boston, if opened, might carry an earlier sentence on God or on how events go."

sources:
  - id: S1
    type: secondary
    kind: "scholarly book"
    author: "Lawrance Thompson, ed."
    year: 1964
    citation: "Thompson, Lawrance, ed. Selected Letters of Robert Frost. New York: Holt, Rinehart and Winston, 1964. Chronology, and letters to Louis Untermeyer of about 11 January 1916 and 27 October 1917. Read as the Internet Archive OCR of that book. https://archive.org/stream/in.ernet.dli.2015.111084/2015.111084.Selected-Letters-Of-Robert-Frost_djvu.txt"
    url: "https://archive.org/stream/in.ernet.dli.2015.111084/2015.111084.Selected-Letters-Of-Robert-Frost_djvu.txt"
    accessed: 2026-12-14
    reliability_note: "A scholarly edition of the letters, with the editor's chronology. Read as an archive OCR. Words the OCR breaks were not quoted. The Elliott letter on pages 525-526 was not found in the OCR and was not used as a verified sentence."
    source_quality: "scholarly edition or monograph"
    used_for: [identity, basics, childhood, contribution, worldview, heritage, timing, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Robert Frost"
    year: 1962
    citation: "Frost, Robert. Accidentally on Purpose. In In the Clearing. New York: Holt, Rinehart and Winston, 1962. Read as the Internet Archive OCR. The Atlantic printed the poem in March 1961. https://archive.org/stream/in.ernet.dli.2015.185708/2015.185708.In-The-Clearing-By-Robert-Frost_djvu.txt"
    url: "https://archive.org/stream/in.ernet.dli.2015.185708/2015.185708.In-The-Clearing-By-Robert-Frost_djvu.txt"
    accessed: 2026-12-14
    reliability_note: "His book. Archive OCR. The Atlantic text was seen only in a search extract. The design lines agree. The book has Never believe it. The Atlantic extract has Don't you believe it."
    source_quality: "archive scan (OCR only)"
    used_for: [contribution, worldview]
  - id: S3
    type: secondary
    kind: other
    author: "Myah Gebhard"
    year: 2024
    citation: "Gebhard, Myah. God's Own Descent. The Imaginative Conservative, 6 February 2024. Quotes Frost to G. R. Elliott, Selected Letters, ed. Thompson (1964), pp. 525-526: an orthodox Old Testament, original Christian. https://theimaginativeconservative.org/2024/02/gods-own-descent-dante-incarnation-robert-frost-trial-by-existence-myah-gebhard.html"
    url: "https://theimaginativeconservative.org/2024/02/gods-own-descent-dante-incarnation-robert-frost-trial-by-existence-myah-gebhard.html"
    accessed: 2026-12-14
    reliability_note: "A secondary quotation of the letter. Primary check pending. It is not used for A or B. It holds CHRIST at 0.5."
    source_quality: "scholarly reconstruction"
    used_for: [worldview]
  - id: S4
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-14
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Robert Frost

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Robert Lee Frost was born in San Francisco. The documents in Thompson's chronology give 26 March 1874. Frost later used 1875 [S1]. He died on 29 January 1963 in Boston [S1]. *A Boy's Will* is 1913. *In the Clearing* is 1962 [S1]. In a 1916 letter he says there is one God, and that he is still One [S1]. In *Accidentally on Purpose* the universe is rings, and it had a purpose from the first. Design is near enough for him to the Divine [S2]. A is 1 at 0.7. B is 2 at 0.7. mid_basin has no branch. He would plot dark and hollow. The chart image was not redrawn.

## Life and work

Lawrence High School, then less than a semester at Dartmouth [S1]. The London books are 1913 and 1914. He taught at Amherst from 1917 [S1].

## Contribution and impact

The span used is 1913 to 1962. The coarse band is 20c_early. The chronology names Pulitzer prizes and the Congressional medal of 1962 [S1].

## Childhood and education

His father died in 1885. His mother, born in Scotland, taught school [S1]. No childhood church was read.

## Adult working worldview

There is one God, still One [S1]. The poem refuses a universe that was rolling blind. It had a purpose from the first. Whose purpose, he leaves to the scientific wits. Intention, purpose, and design are near enough to the Divine [S2]. A is 1. B is 2, because the rings and the purpose are one picture, and the purpose is not a single stated exception. A 1947 letter that would name him an original Christian was not opened. CHRIST stays at 0.5 [S3]. mid_basin stays TODO. The test has no branch.

## Heritage (context only)

Scottish mother, New Hampshire father [S1]. No baptism was read.

## Timing

He was 39 in 1913 if the year is 1874 [S1]. No axis is at 3 or 4.

## Lane B notes (labeled belief model)

The work is poetry [S1]. He does not identify God with the world [S1] [S2]. Belief, not a finding.

## Open questions

mid_basin has no branch. That is for Jason, as with MacIntyre. Open *Selected Letters*, pages 525-526, before raising CHRIST. *A Boy's Will* and *North of Boston* were not opened for a God sentence.

## Research log

- 2026-12-14: Thompson's *Selected Letters* chronology and the Untermeyer letters of 11 January 1916 and 27 October 1917 were read in an Internet Archive OCR. *Accidentally on Purpose* was read in an Internet Archive OCR of *In the Clearing*. The Atlantic printing was seen in a search extract only. The Elliott letter on pages 525-526 was not in the OCR pass and was left as a secondary quotation. Verdi's "un po' ateo" letter, Toynbee's Gifford lectures, Pareto's *Treatise*, and Feyerabend's late interview were looked at and not filed. Verdi's phrase is about Rossini's sacred music. Toynbee says the lectures are not his personal religion. Pareto does not state his own God. Feyerabend's "I'm not sure" does not settle a locus.
