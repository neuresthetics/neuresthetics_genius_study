---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 5
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-14)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-14
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the Azande chapter in the web PDF. 'I believe in natural causation' is a sentence he says a Zande would not say. He explains the granary by termites and by people sitting under it, and he says we have no explanation of why the two chains coincided. He does not adopt that European account as his own rule for events. B stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Theories of Primitive Religion was opened in a web PDF. The natural-law sentence is about what the word supernatural conveys to us, contrasted with primitive usage. The believer and atheist sentences say a social study can proceed either way. B stays below the bar. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Nuer Religion was opened in an archive text. The sentences that God is the final explanation, and that rain and death are instruments of God, are his report of Nuer belief. They are not his account of how events go. B stays below the bar. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "The 1937 Azande book was opened in a web PDF. He says witches, as the Azande conceive them, cannot exist, and he describes an ordered world conforming to natural laws as a notion of educated Europeans, contrasted with Azande thought. He does not say that this is his account of how events go. B stays below the bar. Would not plot."}
    - {date: 2026-12-14, by: "Grok Bot", summary: "Record created. Life from Britannica Kids and Encyclopedia.com. A 1 at 0.7 from the 1973 New Blackfriars essay as quoted by Lee. B stays below the bar: divine support in his dangers is not an account of nature. Would not plot. Draft, not reviewed."}

identity:
  id: evans-pritchard-e-e
  display_name: "E. E. Evans-Pritchard"
  roster:
    canonical_name: "E. E. Evans-Pritchard"
    rank: 615
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: anthropology
    field_bucket: "social science"
  full_name: {value: "Edward Evan Evans-Pritchard", certainty: 0.7, cites: [{source: S1, locator: "Edward Evan Evans-Pritchard"}], how_known: "Britannica Kids gives the three names. One source for the middle name."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Edward Evan Evans-Pritchard", kind: other}
    - {name: "Sir Edward Evans-Pritchard", kind: other}

basics:
  birth:
    date: {value: "1902-09-21", certainty: 0.7, cites: [{source: S1, locator: "September 21, 1902"}], how_known: "Britannica Kids. Encyclopedia.com gives 1902 and not the day. One source for the day."}
    place: {value: "Crowborough, Sussex, England", modern_name: "Crowborough, East Sussex, England", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Crowborough, Sussex"}], how_known: "Britannica Kids. One source for the town."}
  death:
    date: {value: "1973-09", certainty: 0.7, cites: [{source: S2, locator: "September 1973"}], how_known: "Encyclopedia.com says he died in Oxford in September 1973. The day was not in the pages read."}
    place: {value: "Oxford", modern_name: "Oxford, England", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S2, locator: "Oxford"}], how_known: "Encyclopedia.com. One source."}
  first_lasting_contribution_year: {value: 1937, certainty: 0.7, cites: [{source: S1, locator: "1937"}, {source: S2, locator: "1937"}], how_known: "Witchcraft, Oracles, and Magic among the Azande is 1937 in both reference pages. Earlier articles were not used to start the year."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1937"}], how_known: "1937 falls in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "England"}], how_known: "England is in the United Kingdom, which is Northern Europe in the region list."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "Oxford"}], how_known: "The long post is Oxford. Fieldwork in the Sudan is also in the record. The region used is the later base."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "son of a clergyman"}], how_known: "Encyclopedia.com. One source."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the books"}, {source: S3, locator: "1973"}], how_known: "The books named and the New Blackfriars essay are English."}
  occupations: {value: ["anthropologist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "professor of social anthropology"}, {source: S2, locator: "anthropologist"}], how_known: "Britannica Kids and Encyclopedia.com."}

contribution:
  primary_domain: anthropology
  era_bucket: 20c_early
  fields: {value: ["social anthropology"], certainty: 0.7, cites: [{source: S1, locator: "Witchcraft, Oracles, and Magic Among the Azande"}, {source: S2, locator: "The Nuer"}], how_known: "The books of 1937 and 1940. Both years are before 1950, so the coarse band is 20c_early. Later books were not dated in the pages read, and the end of the span may be early."}
  lasting_original_contributions:
    - {value: "Witchcraft, Oracles, and Magic among the Azande", year: 1937, kind: work, lasting: "The book on Zande witchcraft, oracles, and magic, named by both reference pages.", certainty: 0.7, cites: [{source: S1, locator: "1937"}, {source: S2, locator: "1937"}], how_known: "Britannica Kids and Encyclopedia.com. The book was not opened for a God sentence."}
    - {value: "The Nuer", year: 1940, kind: work, lasting: "The book on the Nuer, named by both reference pages.", certainty: 0.7, cites: [{source: S1, locator: "1940"}, {source: S2, locator: "The Nuer (1940)"}], how_known: "Britannica Kids and Encyclopedia.com. Not opened."}
  evidence_of_impact:
    - {value: "Professor of social anthropology at Oxford. Retired in 1970. Knighted in 1971.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "professor of social anthropology at Oxford"}, {source: S2, locator: "retired in 1970, knighted in 1971"}], how_known: "Britannica Kids names the chair. Encyclopedia.com gives the retirement and the knighthood. The start year of the chair was not in the pages read."}
  major_works:
    - {value: "Witchcraft, Oracles, and Magic among the Azande", year: 1937, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1937"}], how_known: "Encyclopedia.com. Not opened for the axes."}
    - {value: "The Nuer", year: 1940, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1940"}], how_known: "Encyclopedia.com. Not opened."}
    - {value: "Fragment of an Autobiography", year: 1973, kind: other, certainty: 0.7, cites: [{source: S3, locator: "New Blackfriars 54 (1973): 35-37"}], how_known: "His essay in New Blackfriars, January 1973. Read through Lee's quotations, not in the journal itself."}
  honours:
    - {value: "Knighted", year: 1971, certainty: 0.7, cites: [{source: S2, locator: "knighted in 1971"}], how_known: "Encyclopedia.com. One source."}
  definition_fit: {value: "clearly meets", rationale: "Witchcraft, Oracles, and Magic among the Azande is a lasting book in social anthropology.", certainty: 0.7, cites: [{source: S2, locator: "1937"}], how_known: "Encyclopedia.com calls it perhaps the outstanding work of anthropology published in its century. That praise is the reference page's. The book is the lasting work either way."}

childhood:
  family_religion: {value: "Church of England. His father was a clergyman of that church.", certainty: 0.7, cites: [{source: S2, locator: "son of a clergyman of the Church of England"}], how_known: "Encyclopedia.com. One source."}
  family_religious_practice: {value: UNKNOWN, how_known: "The father's office is stated. Household practice beyond that was not."}
  parents_and_household:
    - {value: "Father, a clergyman of the Church of England.", role: father, certainty: 0.7, cites: [{source: S2, locator: "son of a clergyman"}], how_known: "Encyclopedia.com. The father's name was not in the pages read."}
  household_circumstances: {value: UNKNOWN, how_known: "Not stated."}
  schooling:
    - {value: "Modern history at the University of Oxford, then anthropology at the London School of Economics.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Oxford; London School of Economics"}], how_known: "Britannica Kids. Years were not given."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "England"}], how_known: "Inferred from the birth place and the English schooling. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1937-1940", certainty: 0.5, cites: [{source: S1, locator: "1937 and 1940"}], how_known: "From the Azande book to The Nuer, the latest book the reference pages date. He retired in 1970. Later books were not dated here, so the end year may be early."}
  nominal_affiliations:
    - {value: "Received into the Catholic Church in 1944, at the cathedral in Benghazi.", certainty: 0.7, cites: [{source: S3, locator: "1944, Benghazi"}], how_known: "Lee's introduction, citing his 1973 essay. The essay page was not opened."}
  self_described_science_religion_relation: {value: "He says people asked why a man supposed to be some sort of scientist became a Catholic, as if it were a lapse from rational behaviour. He answers by telling how he became one. He does not state a law of physical events.", certainty: 0.7, cites: [{source: S3, locator: "New Blackfriars 54 (1973): 35"}], how_known: "The opening is on the journal's own abstract page. The later sentences were read in Lee."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "1973: 37"}], how_known: "The 1973 essay is a published account of becoming a Catholic. The sentences were read in Lee's introduction, with page numbers, not in New Blackfriars. Primary check pending, so not 1.0.", alternatives: [{value: BELOW_THRESHOLD, note: "If the quotations are not his sentences, the code stays below the bar. Lee gives page 37 of the essay.", cites: [{source: S3, locator: "1973: 37"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The 1970 lecture on mysticism describes other people's mysticism. It was not used as his code."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "He says he is a Catholic, a bad one rather than not one, and that the step took thirty years. Catholic is the Christian confession he states."}
    - {code: CLTHEI, reason: "Against: divine support in his own dangers is not a general claim that petition or miracles are how events go."}
    - {code: CLASS_THEISM, reason: "Against: he does not argue to God from the world by reason in the sentences read. He narrates becoming a Catholic."}
    - {code: ATHE, reason: "Against: he says he would rather be a bad Catholic than not one."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "1973: 37"}], how_known: "A published essay. Read in Lee, so not 1.0. He is a Catholic and speaks of divine support. He does not say God is the world, and he does not spell 'outside the world', so not 0.", alternatives: [{value: 0, note: "If the Catholic confession is the full transcendent pole, A is 0. The sentences read do not say outside the world.", cites: [{source: S3, locator: "Catholic at heart"}]}], rationale: "Leans to a transcendent person. A Catholic God, and divine support, and not a God identified with the world. The sentences do not place God outside in so many words, so A is 1."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the lasting books are anthropology, not a theory of physical systems. The essay says he knew he had divine support in the dangers of Africa and the war. That is one life's dangers, not an account of whether physical events have exceptions. Same bar as a prayer for protection. The 1937 book says witches, as the Azande conceive them, cannot exist, and it describes 'a notion of an ordered world conforming to what we call natural laws' as what educated Europeans hold, against Azande thought. The sentence 'I believe in natural causation' is one he says a Zande would not say. Nuer Religion was opened in an archive text. The sentences that God is the final Nuer explanation, and that rain and death are instruments of God, are his report of Nuer belief (P42). Theories of Primitive Religion says we have the concept of natural law, and that supernatural may not mean, for primitive man, something outside cause and effect [S7]. That is a point about their usage. The same lectures say a social study of religion can be done by a theist or an atheist [S7]. None of these is his own account of whether events have exceptions.", note: "If the divine-support sentence were read as God acting in physical events, the reading would be B 1. If the natural-laws sentence were read as his own account, the reading would be B 3 at 0.5. Neither was scored."}
    C_ledger: {value: UNKNOWN, how_known: "Nothing read on reward or punishment of persons."}
    D_authority: {value: UNKNOWN, how_known: "He rejects the suggestion that becoming a Catholic was a lapse from rational behaviour. He does not say whether revelation or observation outranks the other on facts about nature."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being, or on a hidden exception for a group (P7). Divine support in his own dangers is the B note, not an in-group rule."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 1 at 0.7. B is below the bar. The test needs B (P4).", note: "He would not plot."}
  statements:
    - text: "I have always been a Catholic at heart (most of my friends have been Catholics or Jews) and [...] it took me thirty years to take that final dive; so \"conversion\" can be a very confusing term. I have no regrets."
      cites: [{source: S3, locator: "New Blackfriars 54 (1973): 37"}]
      date: "1973"
      context: "Fragment of an Autobiography, New Blackfriars, January 1973. Lee's introduction quotes the page. The journal page was not opened. Ellipsis is Lee's."
      axes: [A_locus]
      kind: autobiography
      verified_against: "secondary quotation"
      verified_on: 2026-12-14
      note: "Primary check pending. A published essay, so the basis is written profession, capped because the wording was not read in the journal."
    - text: "bad Catholic though I be, I would rather be a bad one than not one at all"
      cites: [{source: S3, locator: "New Blackfriars 54 (1973): 37"}]
      date: "1973"
      context: "The same essay, as quoted by Lee."
      axes: [A_locus]
      kind: autobiography
      verified_against: "secondary quotation"
      verified_on: 2026-12-14
      note: "Primary check pending."
    - text: "I could not have faced the dangers I had to face in Africa and during the Second World War had I not known that I had divine support."
      cites: [{source: S3, locator: "New Blackfriars 54 (1973): 37"}]
      date: "1973"
      context: "The same essay. Lee prints the pronouns in brackets as he. The brackets mark Lee's change from I. The journal page was not opened."
      axes: [B_cause]
      kind: autobiography
      verified_against: "secondary quotation"
      verified_on: 2026-12-14
      note: "Primary check pending. Used only to show why B stays below the bar."
  changes_over_life:
    - {value: "Formal reception into the Catholic Church in 1944, at Benghazi. He says it was a slow maturing, not a sudden change, and that he had always been a Catholic at heart.", year: 1944, certainty: 0.7, cites: [{source: S3, locator: "1944 and 1973: 37"}], how_known: "Lee, citing the essay. The 1937 and 1940 books are before the reception. He says the leaning was already there. No split of the span: the essay is the account of one maturing, and it does not say the 1937 book held a different God."}
  coder_notes: "Coder's call: A is 1 at 0.7, not 0, because the sentences do not say outside the world. B stays below the bar. The 1970 mysticism lecture describes other mystics, including a world of inflexible cause and effect as their paradox. That sentence was not scored as his. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: "Son of a Church of England clergyman.", certainty: 0.7, cites: [{source: S2, locator: "Church of England"}], how_known: "Encyclopedia.com. Context only. It does not set the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Infant baptism was not stated. The 1944 reception is adult and is under nominal affiliations."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1937-1940", certainty: 0.5, cites: [{source: S1, locator: "1937 and 1940"}], how_known: "See working_years. The end may be early."}
  age_at_first_lasting_contribution: {value: 35, certainty: 0.7, cites: [{source: S1, locator: "1902 and 1937"}], how_known: "1937 minus 1902, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 1. B is below the bar. No LIO-type view was found."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored axis is 1. B is not scored.", certainty: 0.7, cites: [{source: S3, locator: "1973: 37"}], how_known: "No axis at 3 or 4."}
  worldview_during_major_work: {value: "The 1973 essay says the Catholic step was a thirty-year maturing and that he had always been a Catholic at heart. The Azande book and The Nuer were not opened for a sentence of his own.", certainty: 0.5, cites: [{source: S3, locator: "thirty years"}], how_known: "Earlier works not read. The essay is after 1940. No change of view is documented between the books and the essay, so it counts for the span (P31), at the retrospective cap, which is already the 0.7 used."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is ethnography, not a formal system.", certainty: 0.7, cites: [{source: S2, locator: "1937"}], how_known: "Encyclopedia.com. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.7, cites: [{source: S1, locator: "Oxford"}], how_known: "The degree is adulthood. A geometric form is not dated."}
  circle_present: {value: "no", rationale: "He confesses a Catholic God and divine support. He does not identify God with the world.", certainty: 0.7, cites: [{source: S3, locator: "Catholic"}], how_known: "The essay as quoted. Lane B only."}
  reading: "Lane B, as belief, not a finding. A Catholic confession is not the labeled circle. The fear hypothesis is not applied."
  notes: "The essay is Lane A. This block does not change it."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "In the 1973 essay he says he is a Catholic, and that he was received in 1944."
    cites: [{source: S3, locator: "1973: 37"}]
  conformity_pressure:
    level: unknown
    evidence: "He says incredulous people treated the step as a lapse from rational behaviour. No loss of post, prosecution, or other sanction was read."
  practice_gap:
    gap: aligned
    evidence: "The essay endorses being a Catholic. He calls himself a bad Catholic and does not say which practice that names. No document read contradicts a core public claim of the affiliation."
    cites: [{source: S3, locator: "bad Catholic"}]

institutions:
  - {value: "University of Oxford", role: "modern history; later professor of social anthropology", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Oxford"}], how_known: "Britannica Kids. The chair's start year was not given."}
  - {value: "London School of Economics", role: "postgraduate anthropology", kind: university, certainty: 0.7, cites: [{source: S1, locator: "London School of Economics"}], how_known: "Britannica Kids."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 615"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The 1973 sentences were read in Lee's introduction, not in New Blackfriars. Primary check pending. A and CHRIST stay at 0.7, not 1.0."
    - "The death day was not in the pages read. The month is September 1973."
    - "The Azande book and Nuer Religion were opened on 2026-12-26. Neither scored B. The Nuer text is an archive OCR."
    - "The working span ends at 1940 because later books were not dated in the pages read. The end may be early."
  open_questions:
    - "Open New Blackfriars 54 (1973), pages 35-37, and confirm the three sentences."
    - "Theories of Primitive Religion was opened on 2026-12-26. The natural-law sentence is about primitive usage. It did not score B."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Kids"
    citation: "Britannica Kids. Edward Evan Evans-Pritchard. Birth 21 September 1902, Crowborough, Sussex. Witchcraft, Oracles, and Magic Among the Azande (1937) and The Nuer (1940). Oxford, then the London School of Economics. Professor of social anthropology at Oxford. https://kids.britannica.com/students/article/Edward-Evan-Evans-Pritchard/311198"
    url: "https://kids.britannica.com/students/article/Edward-Evan-Evans-Pritchard/311198"
    accessed: 2026-12-14
    reliability_note: "A Britannica student article. Used for the life and the two book years."
    source_quality: "reference entry"
    used_for: [identity, basics, childhood, contribution, institutions]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Encyclopedia.com. Evans-Pritchard, E. E. Son of a Church of England clergyman. Witchcraft, Oracles, and Magic among the Azande (1937) and The Nuer (1940). Retired 1970, knighted 1971, died in Oxford in September 1973. https://www.encyclopedia.com/environment/encyclopedias-almanacs-transcripts-and-maps/evans-pritchard-e-e"
    url: "https://www.encyclopedia.com/environment/encyclopedias-almanacs-transcripts-and-maps/evans-pritchard-e-e"
    accessed: 2026-12-14
    reliability_note: "A signed-style reference reprint. The page does not give the day of birth or of death. The books were not opened."
    source_quality: "reference entry"
    used_for: [basics, childhood, contribution, heritage]
  - id: S3
    type: secondary
    kind: "journal article"
    author: "Kit Lee"
    year: 2024
    citation: "Lee, Kit. Introduction to E. E. Evans-Pritchard, Some Reflections on Mysticism. JASO, 2024. Quotes Fragment of an Autobiography, New Blackfriars 54, no. 632 (1973): 35-37, including page 37 on being a Catholic at heart, a bad Catholic, and divine support. The journal's abstract page gives the opening. https://ora.ox.ac.uk/objects/uuid:baed43cb-abf5-4e85-ac1c-8b24d22dacee/files/r0g354j005"
    url: "https://ora.ox.ac.uk/objects/uuid:baed43cb-abf5-4e85-ac1c-8b24d22dacee/files/r0g354j005"
    accessed: 2026-12-14
    reliability_note: "Lee quotes the 1973 essay with page numbers. The New Blackfriars pages were not opened. Primary check pending. The mysticism lecture in the same file describes other mystics and was not scored as his view of nature."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview, religion_conformity, timing]
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "E. E. Evans-Pritchard"
    year: 1937
    citation: "Evans-Pritchard, E. E. Witchcraft, Oracles, and Magic among the Azande. 1937. Web PDF of the book, including the sentence that witches, as the Azande conceive them, cannot exist, and the contrast between natural laws and Azande thought. https://dougbafford.com/wp-content/uploads/2025/08/Evans-Pritchard-1937-1976.pdf"
    url: "https://dougbafford.com/wp-content/uploads/2025/08/Evans-Pritchard-1937-1976.pdf"
    accessed: 2026-12-26
    reliability_note: "An unofficial web PDF of the book. Used only to record what was checked for B. The printed edition was not compared."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S6
    type: primary
    kind: "published work by the subject"
    author: "E. E. Evans-Pritchard"
    year: 1956
    citation: "Evans-Pritchard, E. E. Nuer Religion. Oxford: Clarendon Press, 1956. Archive text: God is the final Nuer explanation of everything. Rain, lightning, and death are spoken of as instruments of God. https://archive.org/stream/nuerreligion00evan/nuerreligion00evan_djvu.txt"
    url: "https://archive.org/stream/nuerreligion00evan/nuerreligion00evan_djvu.txt"
    accessed: 2026-12-26
    reliability_note: "An archive OCR of the book. Used only to record that the God sentences are his report of Nuer belief. The printed page was not compared."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S7
    type: primary
    kind: "published work by the subject"
    author: "E. E. Evans-Pritchard"
    year: 1965
    citation: "Evans-Pritchard, E. E. Theories of Primitive Religion. Oxford: Clarendon Press, 1965. Conclusion: we have the concept of natural law, and the word supernatural may not have that sense for primitive man. A social study may be done by a theist or an atheist. Web PDF: https://monoskop.org/images/e/e1/Evans_Pritchard_E_E_Theories_of_Primitive_Religion_1965.pdf"
    url: "https://monoskop.org/images/e/e1/Evans_Pritchard_E_E_Theories_of_Primitive_Religion_1965.pdf"
    accessed: 2026-12-26
    reliability_note: "A web PDF of the 1965 lectures. The OCR is uneven. Used only to record that the natural-law sentence is about primitive usage, and that the theist and atheist sentences are about method. Not used to score B."
    source_quality: "unofficial web copy"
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

# E. E. Evans-Pritchard

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Edward Evan Evans-Pritchard was born on 21 September 1902 in Crowborough, Sussex [S1]. He died in Oxford in September 1973 [S2]. *Witchcraft, Oracles, and Magic among the Azande* is 1937. *The Nuer* is 1940 [S1] [S2]. In a 1973 essay he says he has always been a Catholic at heart, and that he would rather be a bad Catholic than not one [S3]. A is 1 at 0.7. B stays below the bar. He would not plot. The chart image was not redrawn.

## Life and work

Oxford, then the London School of Economics, then the Oxford chair [S1]. His father was a Church of England clergyman [S2]. He was received into the Catholic Church in 1944 at Benghazi [S3].

## Contribution and impact

The span used is 1937 to 1940. The coarse band is 20c_early. Later books were not dated in the pages read. He retired in 1970 and was knighted in 1971 [S2].

## Childhood and education

The father's church is the family religion [S2]. Schooling read is Oxford and the London School of Economics [S1].

## Adult working worldview

He says the Catholic step took thirty years, and that he has no regrets [S3]. He says he knew he had divine support in the dangers of Africa and the war [S3]. That is not an account of whether physical events have exceptions. A is 1. B stays below the bar. The 1970 lecture on mysticism describes other people's claims. It was not scored as his.

## Heritage (context only)

Son of a Church of England clergyman [S2]. That does not set the adult code.

## Timing

He was 35 in 1937 [S1]. No axis is at 3 or 4.

## Lane B notes (labeled belief model)

The work is ethnography [S2]. He does not identify God with the world [S3]. Belief, not a finding.

## Open questions

Open *New Blackfriars*, 1973, pages 35-37. *Nuer Religion* was opened: the God sentences report Nuer belief. *Theories of Primitive Religion* was opened: the natural-law sentence is about primitive usage, and B stays below the bar.

## Research log

- 2026-12-14: Britannica Kids and Encyclopedia.com were read for the life and the 1937 and 1940 books. Lee's introduction was read for the 1973 quotations. The journal pages were not opened. The mysticism lecture in the same file was read far enough to see that the cause-and-effect sentence is about monist mystics, not his own claim. The Azande book and *The Nuer* were not opened.
- 2026-12-26: The Azande book was read in a web PDF [S5]. Witches cannot exist, and the natural-laws sentence is framed as the European contrast. B stays below the bar. *The Nuer* was not opened.
- 2026-12-26: *Nuer Religion* was read in an archive text [S6]. God as the final explanation is the Nuer account he reports. B stays below the bar. The chart image was not redrawn.
- 2026-12-31: Re-read the Azande chapter. The natural-causation sentence is what a Zande would not say. He does not adopt it as his own rule. B stays below the bar.
- 2026-12-26: *Theories of Primitive Religion* was read in a web PDF [S7]. The natural-law sentence contrasts our usage with primitive usage. The theist and atheist sentences are about method. B stays below the bar. The chart image was not redrawn.
