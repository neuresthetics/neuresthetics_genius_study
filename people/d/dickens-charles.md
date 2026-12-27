---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-08)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-08
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-08, by: "Grok Bot", summary: "Record created. Life from Britannica and the Dickens Project chronology. Three letters in the 1880 Letters, volume 2 (Gutenberg eBook 25853): to Frank Stone, 13 December 1858; to Henry Dickens, 15 October 1868; to Edward Dickens, 1868. primary_system CHRIST at 0.7. A 0 at 0.7. B UNKNOWN. D 1 at 0.7. C BELOW_THRESHOLD. E UNKNOWN. mid_basin UNKNOWN. Would not plot. The novels were not scored. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Checked Household Words, 17 January 1852, New Discoveries in Ghosts. Later notes attribute the piece to Henry Morley. B stays unknown. Would not plot."}

identity:
  id: dickens-charles
  display_name: "Charles Dickens"
  roster:
    canonical_name: "Charles Dickens"
    rank: 264
    F: 2
    models: [DeepSeek, Grok]
    band: "extended (2)"
    status: core
    field: literature
    field_bucket: literature
  full_name: {value: "Charles John Huffam Dickens", certainty: 0.7, cites: [{source: S2, locator: "in full Charles John Huffam Dickens"}], how_known: "Britannica scholars."}
  native_name: {value: UNKNOWN, how_known: "The letters are in English. No other form was in the pages read."}
  aliases: []

basics:
  birth:
    date: {value: "1812-02-07", certainty: 0.7, cites: [{source: S2, locator: "February 7, 1812"}, {source: S3, locator: "February 7"}], how_known: "Britannica and the Dickens Project chronology agree."}
    place: {value: "Portsmouth, Hampshire, England", modern_name: "Portsmouth, England, United Kingdom", certainty: 0.7, cites: [{source: S2, locator: "Portsmouth, Hampshire"}, {source: S3, locator: "Portsmouth"}], how_known: "Both. He calls it his native place in a letter of 5 November 1858."}
  death:
    date: {value: "1870-06-09", certainty: 0.7, cites: [{source: S2, locator: "June 9, 1870"}, {source: S3, locator: "June 9th"}], how_known: "Britannica: Gad's Hill, near Chatham. The chronology: died 9 June at Gad's Hill."}
    place: {value: "Gad's Hill, near Chatham, Kent", modern_name: "Higham, Kent, United Kingdom", certainty: 0.7, cites: [{source: S2, locator: "Gad's Hill, near Chatham"}], how_known: "Britannica. The chronology says Gad's Hill."}
  first_lasting_contribution_year: {value: 1836, certainty: 0.7, cites: [{source: S3, locator: "Sketches by Boz, 8 February 1836"}], how_known: "The Dickens Project chronology: Sketches by Boz, first series, 8 February 1836. Pickwick begins in April 1836. 1836 is the earlier dated book."}
  era_bucket: {value: "1750 to 1849", certainty: 0.7, cites: [{source: S3, locator: "1836"}], how_known: "1836 is in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "England"}], how_known: "The United Kingdom is Northern Europe in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "London; Gad's Hill"}], how_known: "London from 1822, and Gad's Hill from 1860. The letters are dated from London and Gad's Hill."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "the article"}], how_known: "Britannica's grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the letters"}], how_known: "The letters and the books named are English."}
  occupations: {value: ["novelist", "journalist"], certainty: 0.7, cites: [{source: S2, locator: "novelist"}, {source: S3, locator: "reporter"}], how_known: "Britannica calls him a novelist. The chronology says he was a reporter."}

contribution:
  primary_domain: literature
  era_bucket: 19c
  fields: {value: ["fiction", "journalism"], certainty: 0.7, cites: [{source: S3, locator: "1836; 1870"}], how_known: "The dated window is Sketches by Boz (1836) through Edwin Drood (1870). All of those years are inside 1800-1899."}
  lasting_original_contributions:
    - {value: "Sketches by Boz", year: 1836, kind: work, lasting: "The chronology: first series, 8 February 1836, his first book.", certainty: 0.7, cites: [{source: S3, locator: "8 February 1836"}], how_known: "The Dickens Project chronology. Not read."}
    - {value: "The Pickwick Papers", year: 1836, kind: work, lasting: "Serialization from April 1836. The chronology calls the circulation phenomenal by the end of the run.", certainty: 0.7, cites: [{source: S3, locator: "April 1836"}], how_known: "The chronology. Not read. Fiction was not scored (P42)."}
    - {value: "The Mystery of Edwin Drood", year: 1870, kind: work, lasting: "The chronology: serialization begins April 1870. He died in June, with the book unfinished.", certainty: 0.7, cites: [{source: S3, locator: "April 1870"}], how_known: "The chronology. Not read."}
  evidence_of_impact:
    - {value: "Britannica: generally considered the greatest novelist of the Victorian era", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S2, locator: "greatest of the Victorian era"}], how_known: "Britannica scholars."}
  major_works:
    - {value: "Sketches by Boz", year: 1836, kind: book, certainty: 0.7, cites: [{source: S3, locator: "1836"}], how_known: "First series, February 1836."}
    - {value: "The Pickwick Papers", year: 1836, kind: book, certainty: 0.7, cites: [{source: S3, locator: "April 1836"}], how_known: "Monthly serial from April 1836."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The novels are lasting original work. Britannica treats him as the great Victorian novelist.", certainty: 0.7, cites: [{source: S2, locator: "novelist"}], how_known: "Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not in the pages read. The adult letters are not read back onto the household."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not described."}
  parents_and_household:
    - {value: "Father John Dickens, a clerk in the navy pay office", name: "John Dickens", role: father, certainty: 0.7, cites: [{source: S3, locator: "John Dickens"}], how_known: "The Dickens Project chronology."}
    - {value: "Mother Elizabeth Dickens, born Barrow", name: "Elizabeth Dickens", role: mother, certainty: 0.7, cites: [{source: S3, locator: "Elizabeth"}], how_known: "The chronology: Elizabeth, née Barrow."}
  household_circumstances: {value: "Born in Portsmouth. The happiest childhood years Britannica names are Chatham, 1817-1822. From 1822 the family lived in London.", certainty: 0.7, cites: [{source: S2, locator: "Chatham; London"}], how_known: "Britannica scholars."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "Portsmouth; London"}], how_known: "The childhood Britannica describes is in England."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1836-1870", certainty: 0.7, cites: [{source: S3, locator: "1836; 1870"}], how_known: "From Sketches by Boz to the year of Edwin Drood and of his death. The letters of 1858 and 1868 are inside the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The letters set the New Testament against men's interpretations and against the Church's quarrels. They do not mention a science."}
  primary_system: {value: CHRIST, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S1, locator: "15 October 1868"}, {source: S1, locator: "13 December 1858"}], how_known: "Three private letters, later printed. He names our Saviour, the Christian religion as it came from Christ, and the New Testament as the guide. He is sick of the Church's quarrels and still calls it our Christian religion. Not the Church as an office. Not DEISM: he does not reject the New Testament.", alternatives: [{value: BELOW_THRESHOLD, note: "If the letters to his sons are only advice and not his own creed, the code is not scored. He says these things have stood by him all through his life.", cites: [{source: S1, locator: "stood by me"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The dislike of church quarrels is not a second code."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "For: our Saviour, the Christian religion as it came from Christ, the New Testament as the one unfailing guide, and Christian prayer night and morning, which he says he has not abandoned."}
    - {code: DEISM, reason: "Against: he does not reject revelation. The New Testament is the guide."}
    - {code: ATHE, reason: "Against: he bows before the character of our Saviour and writes of the divine goodness of the New Testament."}
    - {code: CLTHEI, reason: "Against as the code: a personal Saviour is in the letters. He does not say God breaks the course of nature. The confession he names is the Christian religion from Christ."}
  lio_axes:
    A_locus: {value: 0, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S1, locator: "our Saviour"}, {source: S1, locator: "from Christ Himself"}], how_known: "The 1868 letters to Henry and to Edward, and the 1858 letter to Stone. Private letters, so not 1.0.", alternatives: [{value: 1, note: "Nothing in the letters places God inside the world. If prayer is read as God at work in events, the letters do not say that.", cites: [{source: S1, locator: "private prayers"}]}], rationale: "Transcendent pole: he bows before the character of our Saviour, and he impresses the Christian religion as it came from Christ. The world is not said to be that Christ."}
    B_cause: {value: UNKNOWN, how_known: "The letters of 13 December 1858, 25 October 1864, 15 October 1868, and the 1868 letter to Edward were read for this point. They speak of the New Testament, the Saviour, the Church's quarrels, and prayer. They do not say how nature runs, and they do not mention a miracle in events. The Household Words piece of 17 January 1852, New Discoveries in Ghosts, says spectres are not supernatural. Two later scholarly notes attribute that piece to Henry Morley, so it is not scored as Dickens's sentence (P42). He is not a scientist (P30). Not guessed."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "The 25 October 1864 letter mocks the churches' many forms of consignment to eternal damnation. That is an attack on their articles, not his own ledger. Not guessed."}
    D_authority: {value: 1, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S1, locator: "one unfailing guide"}, {source: S1, locator: "13 December 1858"}], how_known: "The letters. Alternative 2 if men's private judgment is a second domain beside the book.", alternatives: [{value: 2, note: "He wants the Church to allow discussion and private judgment, and he sets aside the interpretations of men. If that judgment is a domain the book does not rule, D is 2.", cites: [{source: S1, locator: "private judgment"}]}], rationale: "The New Testament is the one unfailing guide, and the sufficient guide in itself. He sets aside the interpretations and inventions of men, and he refuses to force the Old Testament into alliance with it. The book leads. He does not say observation outranks it."}
    E_scope: {value: UNKNOWN, how_known: "The letters do not say whether the same natural rules hold for every kind of thing. Salvation and the churches' damnation articles are not scored on E (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is UNKNOWN. The sources read say nothing on how nature runs, so the test is UNKNOWN (P19). A is 0 and is not enough by itself."}
  statements:
    - text: "But I most strongly and affectionately impress upon you the priceless value of the New Testament, and the study of that book as the one unfailing guide in life. Deeply respecting it, and bowing down before the character of our Saviour, as separated from the vain constructions and inventions of men, you cannot go very wrong"
      cites: [{source: S1, locator: "Adelphi Hotel, Liverpool, 15 October 1868"}]
      date: "1868-10-15"
      context: "Letter to his son Henry Fielding Dickens. He says he has written the same to each son as the brothers went away, and that these things have stood by him all through his life."
      axes: [A_locus, D_authority]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 25853, the 1880 Chapman and Hall Letters, volume 2. A private letter, printed after his death."
    - text: "I now most solemnly impress upon you the truth and beauty of the Christian religion, as it came from Christ Himself, and the impossibility of your going far wrong if you humbly but heartily respect it."
      cites: [{source: S1, locator: "letter to Edward Dickens, 1868"}]
      date: "1868"
      context: "Letter to his youngest son Edward, called Plorn, on his departure for Australia. The heading in the volume dates the departure 1868."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Same Gutenberg volume. He also says he has never abandoned private prayers, night and morning."
    - text: "Half the misery and hypocrisy of the Christian world arises (as I take it) from a stubborn determination to refuse the New Testament as a sufficient guide in itself, and to force the Old Testament into alliance with it"
      cites: [{source: S1, locator: "Tavistock House, 13 December 1858"}]
      date: "1858-12-13"
      context: "Letter to Frank Stone, on some discourses Stone had sent."
      axes: [D_authority]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Same volume. He adds that to class Jesus Christ with Mahomet is audacity and folly."
  changes_over_life: []
  coder_notes: "Coder's call: CHRIST, from the letters, not from the Church he says he is sick of. Coder's call: three private letters are enough for 0.7 and not for 1.0. B is unknown because the letters do not speak of nature. The novels were not scored. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Portsmouth, Chatham, and London are stated. No further ethnic label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1836-1870", certainty: 0.7, cites: [{source: S3, locator: "1836; 1870"}], how_known: "See working_years. Death is 9 June 1870."}
  age_at_first_lasting_contribution: {value: 24, certainty: 0.7, cites: [{source: S2, locator: "1812"}, {source: S3, locator: "1836"}], how_known: "1836 minus 1812, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 0. No axis is scored at 3 or 4 as an LIO-type view of the world's order. B is unknown."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The letters state a Christian guide. They do not state an exceptionless order of nature.", certainty: 0.7, cites: [{source: S1, locator: "the letters"}], how_known: "The letters read. The novels were not opened for this point."}
  worldview_during_major_work: {value: "In 1858 and 1868, inside the span, he tells correspondents that the New Testament is the guide and that he bows before the Saviour.", certainty: 0.7, cites: [{source: S1, locator: "1858; 1868"}], how_known: "The letters."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The letters are advice and argument, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "the letters"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "He bows before a Saviour. He does not identify God with the world.", certainty: 0.7, cites: [{source: S1, locator: "our Saviour"}], how_known: "The letters. Lane B only."}
  reading: "Lane B, as belief, not a finding. A Christian guide, and no statement on nature, is not the circle and is not a scored mid-basin. The fear hypothesis is not applied. He says he is sick of the Church and still states the religion. That is the Lane A record."
  notes: "The novels were not used."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_other
    detail: "1858 and 1868 letters: the New Testament is the guide, he bows before our Saviour, and he impresses the Christian religion as it came from Christ. He says he is sick of the Church's quarrels and has no sympathy with unmeaning forms. No denomination is named as his."
    cites: [{source: S1, locator: "15 October 1868"}, {source: S1, locator: "25 October 1864"}]
  conformity_pressure:
    level: unknown
    evidence: "The letters do not document a legal sanction for religious dissent in his London or Kent years."
  practice_gap:
    gap: aligned
    evidence: "He says Christian prayer night and morning has stood by him all his life, and he impresses the religion the letters state. Dislike of priests' quarrels is not a rejection of that religion."
    cites: [{source: S1, locator: "private prayers"}, {source: S1, locator: "sick of it"}]

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 264"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The letters were private and were printed in 1880, after his death. The ceiling is 0.7."
    - "B is unknown. The novels were not opened, and fiction would not score the axes (P42)."
    - "The 25 October 1864 letter is angry at the Church. It still calls the religion ours."
  open_questions:
    - "A sentence of his on law or miracle in nature would score B."
    - "The easy account of the New Testament he wrote for his children was not opened. The 1880 volume says the manuscript was not published."

sources:
  - id: S1
    type: primary
    kind: letter
    author: "Charles Dickens"
    citation: "Dickens, Charles. The Letters of Charles Dickens, vol. 2, 1857-1870. Ed. Mamie Dickens and Georgina Hogarth. London: Chapman and Hall, 1880. Project Gutenberg eBook 25853. https://www.gutenberg.org/files/25853/25853-h/25853-h.htm Letters of 13 December 1858 to Frank Stone, 25 October 1864 to M. de Cerjat, 15 October 1868 to Henry Fielding Dickens, and 1868 to Edward Dickens."
    url: "https://www.gutenberg.org/files/25853/25853-h/25853-h.htm"
    accessed: 2026-12-08
    reliability_note: "His letters, printed by his sister-in-law and his daughter after his death. Read as an unofficial web copy of the 1880 volume. Not checked against the printing."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity, timing, lane_b]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Charles Dickens.' Britannica Scholars. https://kids.britannica.com/scholars/article/Charles-Dickens/108359 Born 7 February 1812, Portsmouth. Died 9 June 1870, Gad's Hill, near Chatham."
    url: "https://kids.britannica.com/scholars/article/Charles-Dickens/108359"
    accessed: 2026-12-08
    reliability_note: "The scholars article. Used for the name, the dates, and the places."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S3
    type: secondary
    kind: "institutional page"
    author: "The Dickens Project, University of California, Santa Cruz"
    citation: "The Dickens Project. 'Dickens Chronology.' https://dickens.ucsc.edu/resources/dickens-chronology/ Born 7 February 1812, Portsmouth, to John and Elizabeth Dickens. Sketches by Boz, 8 February 1836. Pickwick from April 1836. Died 9 June 1870 at Gad's Hill."
    url: "https://dickens.ucsc.edu/resources/dickens-chronology/"
    accessed: 2026-12-08
    reliability_note: "A university chronology. Used for the parents, the 1836 books, and the death."
    source_quality: other
    used_for: [basics, childhood, contribution, timing]
  - id: S4
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-08
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Charles Dickens

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Charles John Huffam Dickens was born in Portsmouth on 7 February 1812 and died at Gad's Hill on 9 June 1870 [S2, S3]. In letters of 1858 and 1868 he says the New Testament is the guide and that he bows before our Saviour [S1]. primary_system CHRIST at 0.7. A 0 at 0.7. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Britannica gives the birth in Portsmouth and the death at Gad's Hill [S2]. The chronology dates Sketches by Boz to 8 February 1836 and the start of Pickwick to April 1836 [S3]. Edwin Drood begins in April 1870, and he dies on 9 June [S3].

## Contribution and impact

The first year used here is 1836 [S3]. The coarse band of 1836 through 1870 is 19c. The novels were not opened, and fiction was not scored.

## Childhood and education

His father was John Dickens, a navy pay clerk, and his mother was Elizabeth, born Barrow [S3]. Britannica says the Chatham years 1817-1822 were the happy ones, and that London begins in 1822 [S2]. The childhood religion is not in the pages read.

## Adult working worldview

On 13 December 1858 he tells Frank Stone that the New Testament is a sufficient guide in itself, and that classing Jesus Christ with Mahomet is folly [S1]. On 15 October 1868 he tells his son Henry that the New Testament is the one unfailing guide, that he bows before our Saviour, and that Christian prayer has stood by him all his life [S1]. The 1868 letter to Edward says the same of the Christian religion as it came from Christ [S1]. On 25 October 1864 he says he is sick of the Church's quarrels and still calls the religion ours [S1]. No letter that was read says how nature runs, so B is unknown [S1].

## Heritage (context only)

No birth religion is named in the pages read.

## Timing

The span used is 1836 to 1870. He was 24 in 1836 [S2, S3]. The letters fall inside the span.

## Lane B notes (labeled belief model)

A Saviour and a book, and no sentence on nature [S1]. Not the circle. Belief, not a finding.

## Open questions

A sentence on law or miracle. The unpublished account of the New Testament he wrote for his children.

## Research log

- 2026-12-08: Read the 1858 letter to Stone, the 1864 letter to Cerjat, and the 1868 letters to Henry and Edward in Gutenberg eBook 25853. Read the Britannica scholars article and the Dickens Project chronology. Did not open the novels or the will.
- 2026-12-26: Read Household Words, 17 January 1852, New Discoveries in Ghosts. Later notes attribute the piece to Henry Morley. Not scored as Dickens. B stays unknown.
---
