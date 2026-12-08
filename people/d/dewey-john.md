---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-08)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-08
  last_updated: 2026-12-08
  change_log:
    - {date: 2026-12-08, by: "Grok Bot", summary: "Record created. Life from SEP (Hildebrand, rev. 2024). God and the supernatural from A Common Faith (1934), read as reprinted at Harvard Square Library. primary_system PRAG at 0.7. A 4 at 0.7 (alt 3). B 3 at 0.5 (P41, alt 4). D 4 at 0.7. E BELOW_THRESHOLD. C BELOW_THRESHOLD. mid_basin false at 0.7. Would plot, faded and hollow. Death day June 1 with June 2 as the alternative. Draft, not reviewed."}

identity:
  id: dewey-john
  display_name: "John Dewey"
  roster:
    canonical_name: "John Dewey"
    rank: 330
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: education-philosophy
    field_bucket: social science
  full_name: {value: "John Dewey", certainty: 0.7, cites: [{source: S1, locator: "title"}, {source: S2, locator: "byline"}], how_known: "SEP and the reprint of A Common Faith."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form was given."}
  aliases: []

basics:
  birth:
    date: {value: "1859-10-20", certainty: 0.7, cites: [{source: S2, locator: "October 20, 1859"}, {source: S3, locator: "1859-10-20"}], how_known: "SEP and the Library of Congress authority both give 20 October 1859."}
    place: {value: "Burlington, Vermont", modern_name: "Burlington, Vermont, United States of America", certainty: 0.7, cites: [{source: S2, locator: "Burlington, Vermont"}, {source: S3, locator: "Burlington (Vt.)"}], how_known: "SEP and the Library of Congress."}
  death:
    date: {value: "1952-06-01", certainty: 0.5, cites: [{source: S2, locator: "June 1, 1952"}, {source: S3, locator: "1952-06-01"}], how_known: "SEP and the Library of Congress say 1 June 1952. The Internet Encyclopedia of Philosophy says 2 June 1952. Two sources against one. The value is 1 June.", alternatives: [{value: "1952-06-02", note: "IEP: died 2 June 1952.", cites: [{source: S4, locator: "June 2, 1952"}]}]}
    place: {value: "New York City", modern_name: "New York City, United States of America", certainty: 0.7, cites: [{source: S2, locator: "New York City"}, {source: S3, locator: "New York (N.Y.)"}], how_known: "SEP: died at home in New York City. The Library of Congress gives New York."}
  first_lasting_contribution_year: {value: 1887, certainty: 0.7, cites: [{source: S2, locator: "Psychology (1887)"}], how_known: "SEP: the textbook Psychology (1887) introduced psychology's study of the self. The Reflex Arc paper is 1896. 1887 is the earlier dated book in the pages read."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1887"}], how_known: "1887 is in this bucket (P2). The death-day dispute does not move it."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Vermont"}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Chicago; Columbia"}], how_known: "Michigan, Chicago, and Columbia cover the span. Lectures in Japan, China, and elsewhere are visits. North America is the region of the chairs."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "biographical sketch"}], how_known: "SEP's grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the lectures"}, {source: S2, locator: "the books"}], how_known: "The lectures and the titles SEP lists are English."}
  occupations: {value: ["philosopher", "psychologist", "educator"], certainty: 0.7, cites: [{source: S2, locator: "philosophy, psychology, pedagogy"}], how_known: "SEP: chairs that joined those three, and the books."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_early
  fields: {value: ["pragmatism", "education", "psychology"], certainty: 0.7, cites: [{source: S2, locator: "1887; 1946"}], how_known: "The dated window is Psychology (1887) through Knowing and the Known (1946). 1887-1899 is 13 years. 1900-1946 is 47 years. The later band wins."}
  lasting_original_contributions:
    - {value: "Psychology (1887), a textbook that treated the study of the self as the method of philosophy", year: 1887, kind: theory, lasting: "SEP calls it the early statement of psychology as the completed method of philosophy. He later left the idealism in it.", certainty: 0.7, cites: [{source: S2, locator: "Psychology (1887 EW2)"}], how_known: "SEP. The book was not opened. He is a scientist for the later psychology: SEP says he ran laboratory experiments on attention, and the 1896 reflex-arc paper is a theory of conduct."}
    - {value: "The reflex arc concept in psychology", year: 1896, kind: theory, lasting: "SEP calls the 1896 paper seminal and the start of the break from transcendental idealism.", certainty: 0.7, cites: [{source: S2, locator: "1896"}], how_known: "SEP. The paper was not opened."}
    - {value: "Democracy and Education", year: 1916, kind: work, lasting: "SEP lists it among the books of the Columbia years.", certainty: 0.7, cites: [{source: S2, locator: "1916"}], how_known: "SEP chronology. Not read."}
    - {value: "A Common Faith", year: 1934, kind: work, lasting: "The Terry Lectures, published 1934. This file's statements on God are from it.", certainty: 0.7, cites: [{source: S1, locator: "Yale University Press, 1934"}, {source: S2, locator: "1934"}], how_known: "The reprint and SEP's chronology."}
  evidence_of_impact:
    - {value: "SEP: one of American pragmatism's early founders, with Peirce and James, and arguably the most prominent American intellectual of the first half of the twentieth century", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S2, locator: "opening"}], how_known: "SEP's opening judgment."}
  major_works:
    - {value: "Psychology", year: 1887, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1887"}], how_known: "SEP. Not read."}
    - {value: "A Common Faith", year: 1934, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1934"}], how_known: "Terry Lectures, Yale University Press, 1934. Read as the Harvard Square Library reprint."}
    - {value: "Knowing and the Known", year: 1946, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1946"}], how_known: "SEP chronology. Not read. It is the last dated book in that list."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The psychology, the educational books, and A Common Faith are lasting original work. SEP treats him as a founder of pragmatism.", certainty: 0.7, cites: [{source: S2, locator: "opening"}], how_known: "SEP."}

childhood:
  family_religion: {value: "Congregationalist", certainty: 0.7, cites: [{source: S2, locator: "raised in the Congregationalist Church"}], how_known: "SEP. Childhood, not the adult code."}
  family_religious_practice: {value: UNKNOWN, how_known: "SEP says he was raised in that church. The practice is not described."}
  parents_and_household:
    - {value: "Father Archibald Dewey, a merchant in Burlington", name: "Archibald Dewey", role: father, certainty: 0.7, cites: [{source: S2, locator: "Archibald Dewey"}], how_known: "SEP."}
    - {value: "Mother Lucina Rich Dewey", name: "Lucina Rich Dewey", role: mother, certainty: 0.7, cites: [{source: S2, locator: "Lucina Rich Dewey"}], how_known: "SEP."}
  household_circumstances: {value: "Third of four sons. The first son, his namesake, died in infancy. He grew up in Burlington.", certainty: 0.7, cites: [{source: S2, locator: "four sons"}], how_known: "SEP."}
  schooling:
    - {value: "Public schools in Burlington, then Latin and Greek in high school", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S2, locator: "public schools"}], how_known: "SEP. Who ran the schools beyond 'public' is not stated."}
    - {value: "University of Vermont, entered at fifteen, A.B. in 1879", stage: university, ages: "15 to 19", years: "to 1879", certainty: 0.7, cites: [{source: S2, locator: "University of Vermont"}], how_known: "SEP. Born 1859, so fifteen is 1874. The chronology gives the A.B. in 1879."}
    - {value: "Johns Hopkins University, 1882-1884, Ph.D. 1884", stage: university, years: "1882-1884", certainty: 0.7, cites: [{source: S2, locator: "Johns Hopkins"}], how_known: "SEP. This is after 18."}
  early_mathematics: {value: UNKNOWN, how_known: "Latin and Greek are named. Mathematics before 18 is not."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "Burlington"}], how_known: "The childhood SEP describes is in Burlington public schools, with Latin and Greek added. English is the language of that schooling. The others are school subjects, not named as childhood languages of the home."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1887-1946", certainty: 0.7, cites: [{source: S2, locator: "1887; 1946"}], how_known: "From Psychology to Knowing and the Known. He died in 1952, after the span. The 1887 book is an idealist phase he later left. The scored view is the later one. See changes_over_life."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "He separates the religious from the supernatural. The idea of God he offers is the active relation of ideal and actual, tied to forces in nature and society, not a Being outside nature.", certainty: 0.7, cites: [{source: S1, locator: "separates it from the supernatural"}, {source: S1, locator: "active relation"}], how_known: "A Common Faith, as reprinted."}
  primary_system: {value: PRAG, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "the lectures"}, {source: S2, locator: "pragmatism"}], how_known: "SEP calls him a founder of pragmatism. A Common Faith is the mature statement on God, read as a reprint, so not 1.0. Not ATHE: he uses the word God and criticizes militant atheism. Not CHRIST: he separates the religious from the supernatural and from the churches' means of access to it. Not PANT: the relation of ideal and actual is not God identical with the universe."}
  secondary_system: {value: UNKNOWN, how_known: "The early idealism is a phase he left, not a second published system kept alongside the later one."}
  candidate_codes_considered:
    - {code: PRAG, reason: "For: SEP places him with Peirce and James as a founder, and A Common Faith works out the religious side of that naturalism."}
    - {code: IDEAL, reason: "The 1887 textbook, in SEP's account, treated the self as ultimate reality, and the early articles were Hegelian. He broke from that. Not the scored view."}
    - {code: ATHE, reason: "Against: he says aggressive atheism shares a fault with supernaturalism, and he thinks it fitting to use the word God for the union of ideal and actual."}
    - {code: CHRIST, reason: "Against: he describes churches as claiming a supernatural being, and his own account separates the religious from that claim."}
    - {code: PANT, reason: "Against: God, as he uses the word, is the active relation of ideal and actual, not the world identical with God."}
  lio_axes:
    A_locus: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "active relation"}, {source: S1, locator: "outside of nature"}], how_known: "Published lectures, read as a library reprint, so not 1.0. Alternative 3 if the ideal, not yet embodied, is read as something not in the world.", alternatives: [{value: 3, note: "He says we are in the presence neither of ideals completely embodied nor of rootless ideals. If the unrealized ideal is a side outside the world, A is 3. He denies a Being outside nature.", cites: [{source: S1, locator: "neither of ideals completely embodied"}]}], rationale: "LIO pole: he criticizes the identification of the ideal with a Being outside nature. The name God, which he would give and would not insist on, is the active relation between ideal and actual, connected with forces in nature and society. Nothing transcendent is left in the account he accepts."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "discredited the supernatural"}], how_known: "Scored on his account of nature (P6). He is a scientist: SEP reports laboratory experiments on attention, and the reflex-arc paper is a theory of conduct (P30, P35). The lectures are his own statement. P41: he separates religion from the supernatural and does not state that nature is exceptionless. B 3 at 0.5, alternative 4, not 4.", alternatives: [{value: 4, note: "P41: rejecting the supernatural does not by itself state that there are no exceptions.", cites: [{source: S1, locator: "the supernatural"}]}], rationale: "Leans LIO: the conception he develops separates the religious from the supernatural, and he says the advance of knowledge has discredited supernatural claims. He does not say nature has no exceptions. Not B 4. Not B 2: a supernatural break is not part of how events go in the lectures."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He criticizes the drama of sin and redemption as the one thing of ultimate importance. He does not state his own account of reward, punishment, or impersonal consequence. Not guessed."}
    D_authority: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "historical knowledge has discredited"}], how_known: "The lectures. Alternative 3 if ideal ends keep a domain that inquiry does not decide.", alternatives: [{value: 3, note: "Ideal ends have authority over volition in the supposition he tries out. If that is a domain beside inquiry, D is 3.", cites: [{source: S1, locator: "authority over his volition"}]}], rationale: "D 4: historical knowledge has discredited the supernatural character claimed for founders, and the supernatural inspiration claimed for sacred literatures. He does not leave revelation a domain that outranks that evidence."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "The faith he describes is not confined to sect, class, or race. That is a moral community and is not scored on E (P7). He does not state that the same natural rules hold from stars to insects to humans. Working science is not a statement, so E is not scored from it (P19)."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S1, locator: "outside of nature"}], how_known: "A is 4 at 0.7. The false branch uses A only (P10).", rationale: "Not a mid-basin theist. The God he names is not a transcendent person."}
  statements:
    - text: "It is this active relation between ideal and actual to which I would give the name \"God.\" I would not insist that the name must be given."
      cites: [{source: S1, locator: "Faith and Its Object"}]
      date: "1934"
      context: "A Common Faith. He has just tied the idea of the divine to natural forces and conditions, including human associations."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Harvard Square Library reprint of the 1934 Yale book. Not checked against the printing. The quotation marks around God are in the reprint."
    - text: "What I have been criticizing is the identification of the ideal with a particular Being, especially when that identification makes necessary the conclusion that this Being is outside of nature."
      cites: [{source: S1, locator: "outside of nature"}]
      date: "1934"
      context: "The same lecture, before the sentence that names the relation God."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Same reprint. The ebin.pub text of the Yale pagination agrees on this sentence."
    - text: "I develop another conception of the nature of the religious phase of experience, one that separates it from the supernatural and the things that have grown up about it."
      cites: [{source: S1, locator: "opening"}]
      date: "1934"
      context: "Opening of the lectures, after describing those who require a supernatural being and those who think the supernatural has been discredited."
      axes: [B_cause, D_authority]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Harvard Square Library reprint."
  changes_over_life:
    - {value: "SEP: the 1887 Psychology and the early articles were idealist, and he called his view experimental idealism in 1894. Around the 1896 reflex-arc paper he broke from transcendental idealism and from his church. A Common Faith (1934) is the later statement used for the scores.", year: "1887, then 1894-1896, then 1934", certainty: 0.7, cites: [{source: S2, locator: "1887; 1896"}], how_known: "SEP. The 1887 book was not opened. The scored view is the later one (P20)."}
  coder_notes: "Coder's call: philosophy, not education, as primary_domain, because the long part of the window is the philosophy. Education was the other candidate. Coder's call: the 1887 idealist book sets the start of the span and does not set the code. Coder's call: B 3 at 0.5 under P41. Death day is 1 June, with 2 June named. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Burlington and the parents' names are stated. No further ethnic label."}
  religious_heritage_by_birth: {value: "Congregationalist", certainty: 0.7, cites: [{source: S2, locator: "Congregationalist Church"}], how_known: "SEP. Not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1887-1946", certainty: 0.7, cites: [{source: S2, locator: "1887; 1946"}], how_known: "See working_years. Death is 1952."}
  age_at_first_lasting_contribution: {value: 28, certainty: 0.7, cites: [{source: S2, locator: "1859; 1887"}], how_known: "1887 minus 1859, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: "1934: A Common Faith (age 75)", certainty: 0.5, cites: [{source: S1, locator: "1934"}], how_known: "The lectures are the dated evidence read. Earlier works not read. The year might be earlier."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1934 is inside 1887-1946.", certainty: 0.7, cites: [{source: S2, locator: "1934"}], how_known: "SEP chronology and the span."}
  worldview_during_major_work: {value: "By 1934, inside the span, he names God as the active relation of ideal and actual and separates the religious from the supernatural. The 1887 book, in SEP's account, was an earlier idealist phase.", certainty: 0.7, cites: [{source: S1, locator: "1934"}, {source: S2, locator: "1887"}], how_known: "The lectures and SEP."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lectures argue in prose. They are not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "the lectures"}], how_known: "Coder's reading of the reprint."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "partly", rationale: "God as he uses the word is a relation in nature, not a being outside it, and not the whole world identical with God.", certainty: 0.7, cites: [{source: S1, locator: "active relation"}, {source: S1, locator: "outside of nature"}], how_known: "His sentences. Lane B only."}
  reading: "Lane B, as belief, not a finding. An immanent relation and a rejection of the supernatural are not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The early idealism is in the change note, not in the scores."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "1934 lectures: he gives the name God to the active relation of ideal and actual, says he would not insist on the name, and separates that religious phase from the supernatural and from the churches' claim of a supernatural being."
    cites: [{source: S1, locator: "active relation"}]
  conformity_pressure:
    level: unknown
    evidence: "SEP notes the break from his church. It does not document a sanction for that break in Chicago or New York."
  practice_gap:
    gap: aligned
    evidence: "The lectures state the affiliation they describe. No contrary adult text is in the pages read."
    cites: [{source: S1, locator: "the lectures"}]

institutions:
  - {value: "University of Michigan", role: "instructor, later chair of philosophy", kind: university, years: "1884; 1889-1894", certainty: 0.7, cites: [{source: S2, locator: "Michigan"}], how_known: "SEP. A Minnesota year, 1888-89, sits in the gap."}
  - {value: "University of Chicago", role: "professor and chair of philosophy, psychology, and pedagogy", kind: university, years: "1894-1904", certainty: 0.7, cites: [{source: S2, locator: "Chicago"}], how_known: "SEP. He resigned in 1904."}
  - {value: "Columbia University", role: "professor of philosophy, then emeritus", kind: university, years: "1904-1930", certainty: 0.7, cites: [{source: S2, locator: "Columbia"}], how_known: "SEP. Retired 1930 and was appointed emeritus. He kept writing."}
collaborators:
  - {value: "George Herbert Mead", relation: collaborator, certainty: 0.7, cites: [{source: S2, locator: "Mead"}], how_known: "SEP: hired from Michigan to Chicago. No roster id was checked into this file."}
  - {value: "Jane Addams", relation: collaborator, certainty: 0.7, cites: [{source: S2, locator: "Addams"}], how_known: "SEP: Hull House, and a debt on democracy and education. Not a roster id in this file."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 330"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Death day: SEP and the Library of Congress say 1 June 1952. IEP says 2 June 1952."
    - "A Common Faith was read as a reprint, not in the 1934 Yale printing."
    - "The 1887 Psychology was not opened. SEP's account of it is the early phase, not a quotation."
  open_questions:
    - "The Yale printing of A Common Faith, if the reprint has dropped a sentence."
    - "A statement that nature has no exceptions would move B from 3 at 0.5."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "John Dewey"
    citation: "Dewey, John. A Common Faith. New Haven: Yale University Press, 1934. Read as reprinted at Harvard Square Library, https://www.harvardsquarelibrary.org/theology-philosophy/john-dewey-a-common-faith/ The site says the text is from that book. A second web text of the same pages was compared for the sentence on a Being outside nature: https://ebin.pub/a-common-faith-9780300173468.html"
    url: "https://www.harvardsquarelibrary.org/theology-philosophy/john-dewey-a-common-faith/"
    accessed: 2026-12-08
    reliability_note: "A library reprint of the 1934 book, not the Yale printing. The sentences used were checked against a second web text of the same lecture. Capped as a web copy."
    source_quality: "unofficial web copy"
    used_for: [worldview, lane_b, religion_conformity, timing]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "David Hildebrand"
    citation: "Hildebrand, David. 'John Dewey.' Stanford Encyclopedia of Philosophy, first published 1 November 2018, substantive revision 31 March 2024. https://plato.stanford.edu/entries/dewey/"
    url: "https://plato.stanford.edu/entries/dewey/"
    accessed: 2026-12-08
    reliability_note: "SEP. Used for the life, the chronology, the early idealism, and the break. Not a substitute for the 1887 book."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, institutions, collaborators, timing]
  - id: S3
    type: secondary
    kind: database
    author: "Library of Congress"
    citation: "Library of Congress Linked Data. Dewey, John, 1859-1952. Authority n79060532. Birth 1859-10-20, Burlington (Vt.). Death 1952-06-01, New York (N.Y.). https://id.loc.gov/authorities/names/n79060532"
    url: "https://id.loc.gov/authorities/names/n79060532"
    accessed: 2026-12-08
    reliability_note: "An authority file. Used for the dates and places beside SEP."
    source_quality: other
    used_for: [basics]
  - id: S4
    type: secondary
    kind: encyclopedia
    author: "Internet Encyclopedia of Philosophy"
    citation: "Internet Encyclopedia of Philosophy. 'John Dewey (1859-1952).' Says he died on 2 June 1952. https://iep.utm.edu/john-dewey/"
    url: "https://iep.utm.edu/john-dewey/"
    accessed: 2026-12-08
    reliability_note: "A signed reference article. Used only as the disagreeing death day."
    source_quality: "reference entry"
    used_for: [basics]
  - id: S5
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

# John Dewey

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

John Dewey was born in Burlington, Vermont, on 20 October 1859 and died in New York City in 1952 [S2, S3]. SEP dates the death 1 June. The Internet Encyclopedia of Philosophy dates it 2 June [S4]. In A Common Faith (1934) he gives the name God to the active relation of ideal and actual and separates the religious from the supernatural [S1]. primary_system PRAG at 0.7. A 4 at 0.7 (alternative 3). B 3 at 0.5 (alternative 4). mid_basin false. He would plot, faded and hollow. The chart image was not redrawn.

## Life and work

SEP gives the parents, the Congregationalist upbringing, Vermont, Johns Hopkins, and the chairs at Michigan, Chicago, and Columbia [S2]. Psychology appeared in 1887. The reflex-arc paper is 1896. Knowing and the Known is 1946 [S2]. He died at home in New York [S2].

## Contribution and impact

The first dated book in the pages read is Psychology (1887) [S2]. The long part of the window, through 1946, is philosophy, so the coarse band is 20c_early. A Common Faith is the 1934 Terry Lectures [S1, S2].

## Childhood and education

He grew up in Burlington, the third of four sons, and entered the University of Vermont at fifteen [S2]. The childhood church is Congregationalist [S2]. That is not the adult code.

## Adult working worldview

SEP says the 1887 book and the early articles were idealist, and that he broke from transcendental idealism and from his church around 1896 [S2]. In 1934 he says he is criticizing the identification of the ideal with a Being outside nature, and that the name God, which he would not insist on, belongs to the active relation of ideal and actual [S1]. He separates the religious from the supernatural [S1]. That is pragmatism, an immanent use of the word God, and a rejection of supernatural breaks that does not say nature has no exceptions. B stays at 0.5 [S1].

## Heritage (context only)

The Congregationalist upbringing is SEP's report [S2]. It does not set the code.

## Timing

The span used is 1887 to 1946. He was 28 in 1887 and 75 in 1934 [S2]. The lectures fall inside the span. The idealist textbook is the start of the span and is not the scored view.

## Lane B notes (labeled belief model)

The relation he calls God is in nature, and it is not the whole world [S1]. Not the mid-basin shape. Belief, not a finding.

## Open questions

The Yale printing of the lectures. A sentence that nature has no exceptions would move B.

## Research log

- 2026-12-08: Read SEP (Hildebrand, revision of 31 March 2024), the Library of Congress authority, the IEP life section for the disagreeing death day, and the Harvard Square Library reprint of A Common Faith. Compared the "outside of nature" sentence with a second web text of the same lecture. Did not open the 1934 Yale printing, Psychology (1887), or the reflex-arc paper.
---
