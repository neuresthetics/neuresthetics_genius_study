---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-12
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from his NYU curriculum vitae (June 2024) and the Balzan bio-bibliography. God from The Last Word (1997) and Mind and Cosmos (2012), both read as archive PDFs. primary_system ATHE at 0.7. A 4 at 0.7. B 2 at 0.7 (alt 3). D 4 at 0.5. E 3 at 0.5. C UNKNOWN. mid_basin false at 0.7. Would plot, dark and hollow, because B is one book. Draft, not reviewed."}

identity:
  id: nagel-thomas
  display_name: "Thomas Nagel"
  roster:
    canonical_name: "Thomas Nagel"
    rank: 1301
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Thomas Nagel", certainty: 1.0, cites: [{source: S1, locator: "heading"}], how_known: "His curriculum vitae, posted by New York University."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form was given."}
  aliases: []

basics:
  birth:
    date: {value: "1937-07-04", certainty: 1.0, cites: [{source: S1, locator: "Date of Birth July 4, 1937"}, {source: S2, locator: "4 July, 1937"}], how_known: "His own CV and the Balzan bio-bibliography."}
    place: {value: "Belgrade, Yugoslavia", modern_name: "Belgrade, Serbia", polity_then: "Yugoslavia", certainty: 0.7, cites: [{source: S2, locator: "Belgrade, Yugoslavia (now Serbia)"}], how_known: "The Balzan page. The CV gives the date and not the city."}
  death:
    date: {value: UNKNOWN, how_known: "Living as of his CV dated 5 June 2024, which lists him as University Professor Emeritus. No death date was in the pages read."}
    place: {value: UNKNOWN, how_known: "Living as of that CV."}
  first_lasting_contribution_year: {value: 1970, certainty: 0.7, cites: [{source: S1, locator: "The Possibility of Altruism, 1970"}], how_known: "The CV's first book. Later books run through Moral Feelings, Moral Reality, and Moral Progress (2023). 1970 is the earliest."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1970"}], how_known: "1970 is in this bucket (P2)."}
  region_of_birth: {value: "Southern Europe", certainty: 0.7, cites: [{source: S2, locator: "Serbia"}], how_known: "Serbia is Southern Europe in regions.csv. The birth was in Yugoslavia. The modern country is Serbia."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Berkeley; Princeton; New York University"}], how_known: "The appointments from 1963 are Berkeley, Princeton, and New York. Oxford is the 1958-60 degree, not the span of the books."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "He"}], how_known: "The Balzan page."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S3, locator: "the book"}, {source: S4, locator: "the book"}], how_known: "The two books read, and the CV's English titles. Translations are listed as others' work."}
  occupations: {value: ["philosopher", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Professor of Philosophy"}], how_known: "The CV."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["philosophy of mind", "ethics", "political philosophy"], certainty: 0.7, cites: [{source: S1, locator: "1970; 2023"}], how_known: "The window is The Possibility of Altruism (1970) through Moral Feelings, Moral Reality, and Moral Progress (2023). 1970-1999 is 30 years. 2000-2023 is 24 years. 20c_late has more years."}
  lasting_original_contributions:
    - {value: "The Possibility of Altruism", year: 1970, kind: work, lasting: "His first book, on the CV, with later translations. The book was not opened.", certainty: 0.7, cites: [{source: S1, locator: "1970"}], how_known: "The CV. It sets the start of the span (P17)."}
    - {value: "The View from Nowhere", year: 1986, kind: work, lasting: "A book on the CV, widely translated. Not opened.", certainty: 0.7, cites: [{source: S1, locator: "1986"}], how_known: "The CV."}
    - {value: "Mind and Cosmos: why the materialist neo-Darwinian conception of nature is almost certainly false", year: 2012, kind: work, lasting: "The book read for the account of nature. He argues that familiar physical law is not the whole natural order.", certainty: 0.7, cites: [{source: S1, locator: "2012"}, {source: S4, locator: "title"}], how_known: "The CV and the book."}
    - {value: "Moral Feelings, Moral Reality, and Moral Progress", year: 2023, kind: work, lasting: "The latest book on the CV. Not opened. It ends the span.", certainty: 0.7, cites: [{source: S1, locator: "2023"}], how_known: "The CV. P30: the latest listed book is included."}
  evidence_of_impact:
    - {value: "Balzan Prize in Moral Philosophy, 2008", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Balzan Prize 2008"}, {source: S2, locator: "the prize page"}], how_known: "The CV and the Balzan page."}
  major_works:
    - {value: "The Last Word", year: 1997, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1997"}, {source: S3, locator: "the essay"}], how_known: "The CV dates it. The essay 'Naturalism and Religion' in that book was read as an archive PDF. It is the text used for the denial of God."}
    - {value: "Mind and Cosmos", year: 2012, kind: book, certainty: 0.7, cites: [{source: S4, locator: "2012"}], how_known: "Oxford University Press, 2012. Read as an archive PDF. Preface dated New York, October 2011."}
  honours:
    - {value: "Balzan Prize in Moral Philosophy", year: 2008, certainty: 0.7, cites: [{source: S1, locator: "2008"}], how_known: "The CV."}
  definition_fit: {value: "clearly meets", rationale: "The books from 1970 on are lasting original work in philosophy. The Balzan Prize marks the moral philosophy.", certainty: 0.7, cites: [{source: S1, locator: "books"}], how_known: "The CV."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The CV and the Balzan page do not describe the childhood religion. Not guessed."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not in the pages read."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Not in the pages read."}
  schooling:
    - {value: "Cornell University, 1954-1958, B.A. 1958", stage: university, years: "1954-1958", certainty: 1.0, cites: [{source: S1, locator: "Cornell"}], how_known: "His CV. Born 1937, so he was 17 when he entered."}
    - {value: "Corpus Christi College, Oxford, 1958-1960, B.Phil. 1960", stage: university, years: "1958-1960", certainty: 1.0, cites: [{source: S1, locator: "Oxford"}], how_known: "The CV."}
    - {value: "Harvard University, 1960-1963, Ph.D. 1963", stage: university, years: "1960-1963", certainty: 1.0, cites: [{source: S1, locator: "Harvard"}], how_known: "The CV. The Balzan page says the supervisor was John Rawls."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Belgrade and a move are not described in the pages read. The childhood language is not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1970-2023", certainty: 0.7, cites: [{source: S1, locator: "1970; 2023"}], how_known: "From the first book to the latest book on the CV. He is living. The 1997 and 2012 books used for the scores sit inside the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In The Last Word he says he does not believe in God and hopes there is no God. In Mind and Cosmos he says his speculations do not invoke a transcendent being, and that a preference for an immanent natural explanation is congruent with his atheism.", certainty: 0.7, cites: [{source: S3, locator: "I don't believe in God"}, {source: S4, locator: "congruent with my atheism"}], how_known: "Both books, read as archive PDFs, so not 1.0."}
  primary_system: {value: ATHE, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "I don't believe in God"}, {source: S4, locator: "my atheism"}], how_known: "Two published books, both read as archive copies, so the ceiling is 0.7. He says he does not believe in God, wants atheism to be true, and calls the view atheism. Not AGNOS: he does not suspend the question. Not a theism: he will not use a transcendent being.", alternatives: [{value: BELOW_THRESHOLD, note: "The Last Word passage is also about what he hopes. If 'I don't believe' is only the hope and not a claim, the code is below the bar. Mind and Cosmos still says the view is atheism.", cites: [{source: S3, locator: "I hope there is no God"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The rejection of reductive materialism is a claim about nature, not a second religion."}
  candidate_codes_considered:
    - {code: ATHE, reason: "For: 'I don't believe in God', and 'congruent with my atheism'."}
    - {code: AGNOS, reason: "Against: he does not say he does not know. He says he does not believe, and he hopes there is no God."}
    - {code: PANT, reason: "Against: the immanent natural order is not identified with God. He is refusing a transcendent being, not renaming the world God."}
    - {code: CLTHEI, reason: "Against: he says the design alternative is not a real option for him, and he does not invoke a transcendent being."}
  lio_axes:
    A_locus: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "I don't believe in God"}, {source: S4, locator: "transcendent being"}], how_known: "Archive copies of two books, so not 1.0. Both say the same thing: no God, and no transcendent being in the account of nature. Alternative below the bar only if the Last Word sentence is read as a wish. The Mind and Cosmos sentence is not a wish.", alternatives: [{value: BELOW_THRESHOLD, note: "If 'I don't believe' is only the hope that there is no God, and 'my atheism' is a label for that hope, A is below the bar. The sentences state the belief.", cites: [{source: S3, locator: "I hope there is no God"}]}], rationale: "LIO pole: he does not believe in God, does not want the universe to be the kind of place that has a God, and his alternative to a theory of everything in physics does not invoke a transcendent being. Nothing transcendent is in the account."}
    B_cause: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S4, locator: "immanent character of the natural order"}, {source: S4, locator: "physical law"}], how_known: "Scored on his account of nature (P6). He is not a scientist under P30: the lasting works are philosophy, not a result about a physical system. The book is his statement. Archive copy, so not 1.0. Alternative 3 if the immanent order is one lawful order with mind included, rather than a break.", alternatives: [{value: 3, note: "He wants complications to the immanent natural order, not a miracle from outside. If that wider order is still general lawfulness, with familiar physics as the limited part, B is 3.", cites: [{source: S4, locator: "immanent, natural explanation"}]}], rationale: "Mixed, in the sense that lawfulness as familiar physical law covers only part of nature. He says the doctrine that life and its evolution have involved nothing but physical law is not unassailable, and that principles of development of conscious organisms may not be derived from the timeless laws of physics. He also refuses a designer and a transcendent being. Not B 4: he denies that familiar physical law is the whole. Not B 0 or 1: the alternative he wants is still natural and immanent."}
    C_ledger: {value: UNKNOWN, how_known: "The Possibility of Altruism and the 2023 moral book were not opened. The pages read do not state a ledger of reward, punishment, or impersonal consequence."}
    D_authority: {value: 4, basis: written_profession, certainty: 0.5, cites: [{source: S4, locator: "do not invoke a transcendent being"}], how_known: "The book refuses a transcendent explanation and keeps reductive science for concrete control, while saying that kind of science will not explain mind. The second understanding he wants is still natural, not revelation. Certainty is 0.5 because the domain line is indirect. Alternative 2 if the mentalistic understanding is a separate authority.", alternatives: [{value: 2, note: "He says science as presently conceived will not explain some things, which call for a mentalistic or normative understanding. If that is a second domain with its own authority, D is 2.", cites: [{source: S4, locator: "science as presently conceived"}]}], rationale: "D 4, cautiously: he does not give a revelation or a designer the last word about nature. The further understanding he asks for is still an account of the natural order. The indirectness keeps the certainty at 0.5."}
    E_scope: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S4, locator: "timeless laws of physics"}], how_known: "Scored on the world's order (P7). He denies a special creation by a designer. He also says the development of conscious organisms may not follow from the timeless laws of physics. That is a limit on one set of rules for every kind. Certainty 0.5 because he does not state the insect-and-star case. Salvation is not on E.", alternatives: [{value: 4, note: "If the wider immanent order is the same order for matter and for mind, E is 4. He says the physics may not yield the organisms.", cites: [{source: S4, locator: "immanent character"}]}], rationale: "Leans LIO on the world's order: no designer inserting life from outside, and one immanent order. Not the full pole, because conscious organisms may develop by principles that are not the timeless laws of physics."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S3, locator: "I don't believe in God"}, {source: S4, locator: "transcendent being"}], how_known: "A is 4 at 0.7. The false branch uses A only (P10).", rationale: "Not a mid-basin theist. He says he does not believe in God."}
  statements:
    - text: "It isn't just that I don't believe in God and, naturally, hope that I'm right in my belief. It's that I hope there is no God! I don't want there to be a God; I don't want the universe to be like that."
      cites: [{source: S3, locator: "Naturalism and Religion, the page before the header 131"}]
      date: "1997"
      context: "The Last Word, the essay on evolutionary naturalism and the fear of religion. He has said he wants atheism to be true."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
      note: "Archive.org PDF of the Oxford book. Line-break hyphens in the file were joined. Not the print in hand."
    - text: "So my speculations about an alternative to physics as a theory of everything do not invoke a transcendent being but tend toward complications to the immanent character of the natural order."
      cites: [{source: S4, locator: "I confess to an ungrounded assumption"}]
      date: "2012"
      context: "Mind and Cosmos, after he says he cannot regard the design alternative as a real option and that he lacks the sensus divinitatis."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
      note: "Archive.org PDF. The sentence before it, in the same paragraph, says he does not find the design alternative a real option."
    - text: "My preference for an immanent, natural explanation is congruent with my atheism."
      cites: [{source: S4, locator: "section Cognition, before chapter 5"}]
      date: "2012"
      context: "Mind and Cosmos, against a creationist picture in which biological and mental organization are no more part of the natural order than airplanes are."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
  changes_over_life: []
  coder_notes: "Coder's call: B 2 rather than 3, because he says familiar physical law is not the whole of nature. The alternative 3 is the reading on which the wider immanent order is still one lawfulness. Coder's call: he is not a scientist under P30, so B is not the P35 inference. Coder's call: the 2023 book was not opened and does not change the scores. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not in the CV or the Balzan page as read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not in the pages read."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1970-2023", certainty: 0.7, cites: [{source: S1, locator: "1970; 2023"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 33, certainty: 0.7, cites: [{source: S1, locator: "1937; 1970"}], how_known: "1970 minus 1937 (P30)."}
  first_evidence_of_lio_type_views: {value: "1997: The Last Word (age 60)", certainty: 0.5, cites: [{source: S3, locator: "1997"}], how_known: "The denial of God is the earliest such sentence read. Earlier books were not read for this. The year might be earlier."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1997 and 2012 are inside 1970-2023.", certainty: 0.7, cites: [{source: S1, locator: "1970; 2023"}, {source: S3, locator: "1997"}], how_known: "The CV dates and the books."}
  worldview_during_major_work: {value: "In 1997 he says he does not believe in God. In 2012 he says the account he wants is an immanent natural order, congruent with his atheism. Both years are inside the span.", certainty: 0.7, cites: [{source: S3, locator: "1997"}, {source: S4, locator: "2012"}], how_known: "The two books."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The books argue in prose. They are not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S4, locator: "the book"}], how_known: "The pages read. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "He refuses a transcendent being and does not call the natural order God.", certainty: 0.7, cites: [{source: S4, locator: "transcendent being"}, {source: S3, locator: "I don't believe in God"}], how_known: "The books. Lane B only."}
  reading: "Lane B, as belief, not a finding. No God, and a nature he will not reduce to familiar physical law, is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The hope that there is no God is in the quotation. It is not a separate score."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "1997: he does not believe in God and wants atheism to be true. 2012: he calls the view atheism and does not invoke a transcendent being."
    cites: [{source: S3, locator: "I don't believe in God"}]
  conformity_pressure:
    level: unknown
    evidence: "The books and the CV do not document a legal sanction for this stance in the United States in these years."
  practice_gap:
    gap: aligned
    evidence: "The Last Word and Mind and Cosmos state the same denial. No adult text in the pages read adopts a church."
    cites: [{source: S4, locator: "my atheism"}]

institutions:
  - {value: "University of California, Berkeley", role: "assistant professor of philosophy", kind: university, years: "1963-1966", certainty: 1.0, cites: [{source: S1, locator: "Berkeley 1963-6"}], how_known: "The CV."}
  - {value: "Princeton University", role: "professor of philosophy", kind: university, years: "1966-1980", certainty: 1.0, cites: [{source: S1, locator: "Princeton 1966-80"}], how_known: "The CV. He began as assistant professor."}
  - {value: "New York University", role: "professor of philosophy and of law, later university professor emeritus", kind: university, years: "1980-2013", certainty: 1.0, cites: [{source: S1, locator: "New York University 1980"}], how_known: "The CV. Emeritus from 2013."}
collaborators:
  - {value: "John Rawls", roster_id: rawls-john, relation: teacher, years: "Harvard, to 1963", certainty: 0.7, cites: [{source: S2, locator: "John Rawls"}], how_known: "The Balzan page: the doctorate was under Rawls. The CV dates the doctorate and does not name him."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 1301"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Last Word and Mind and Cosmos were read as archive.org PDFs, not as the Oxford printings."
    - "The 1970 book and the 2023 book were not opened. They set the span and do not supply the scores."
    - "Birth city is the Balzan page. The CV has the date only."
  open_questions:
    - "The Oxford printings, if an archive line has joined or dropped a word."
    - "An earlier denial, in a book before 1997, would move the first year of the view."
    - "If the 2023 book states a different account of nature, B would have to be read again."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Thomas Nagel"
    citation: "Nagel, Thomas. Curriculum vitae, dated 5 June 2024. New York University, Department of Philosophy. https://as.nyu.edu/content/dam/nyu-as/philosophy/documents/cvs/Thomas%20Nagel%20CV%20-%20July%202024.pdf"
    url: "https://as.nyu.edu/content/dam/nyu-as/philosophy/documents/cvs/Thomas%20Nagel%20CV%20-%20July%202024.pdf"
    accessed: 2026-12-12
    reliability_note: "His own CV, on the university site. Used for dates, posts, and the list of books. Not for the worldview sentences."
    source_quality: "primary / own words"
    used_for: [identity, basics, contribution, childhood, institutions, timing]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "International Balzan Prize Foundation"
    citation: "International Balzan Prize Foundation. 'Thomas Nagel: Bio-bibliography.' https://www.balzan.org/en/prizewinners/thomas-nagel/bio-bibliografia-inglese"
    url: "https://www.balzan.org/en/prizewinners/thomas-nagel/bio-bibliografia-inglese"
    accessed: 2026-12-12
    reliability_note: "The prize foundation's bio. Used for Belgrade, the citizenship year is not used, and for Rawls as supervisor. The birth date is also on the CV."
    source_quality: other
    used_for: [basics, childhood, collaborators]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Thomas Nagel"
    citation: "Nagel, Thomas. The Last Word. New York: Oxford University Press, 1997. Essay 'Naturalism and Religion' (the evolutionary-naturalism and fear-of-religion pages). Read as the archive.org PDF https://ia600405.us.archive.org/21/items/thomas-nagel-the-last-word-philosophical-essays/Thomas%20Nagel%20-%20The%20Last%20Word%20Philosophical%20Essays.pdf"
    url: "https://ia600405.us.archive.org/21/items/thomas-nagel-the-last-word-philosophical-essays/Thomas%20Nagel%20-%20The%20Last%20Word%20Philosophical%20Essays.pdf"
    accessed: 2026-12-12
    reliability_note: "An archive PDF of the book, not the Oxford printing. The quotation is the one ending 'I don't want the universe to be like that.' Capped as a web copy."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity, timing]
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "Thomas Nagel"
    citation: "Nagel, Thomas. Mind and Cosmos: Why the Materialist Neo-Darwinian Conception of Nature Is Almost Certainly False. New York: Oxford University Press, 2012. Preface dated New York, October 2011. Read as the archive.org PDF https://ia800501.us.archive.org/26/items/thomas-nagel-mind-and-cosmos_202309/Thomas%20Nagel%20%20Mind%20and%20Cosmos.pdf"
    url: "https://ia800501.us.archive.org/26/items/thomas-nagel-mind-and-cosmos_202309/Thomas%20Nagel%20%20Mind%20and%20Cosmos.pdf"
    accessed: 2026-12-12
    reliability_note: "An archive PDF, not the Oxford printing. Used for the immanent-order sentences and the atheism sentence. Capped as a web copy."
    source_quality: "unofficial web copy"
    used_for: [contribution, worldview, religion_conformity, timing, lane_b]
  - id: S5
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Thomas Nagel

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Thomas Nagel was born in Belgrade on 4 July 1937 [S1, S2]. His first book on the CV is The Possibility of Altruism (1970). The latest is Moral Feelings, Moral Reality, and Moral Progress (2023) [S1]. In The Last Word (1997) he says he does not believe in God [S3]. In Mind and Cosmos (2012) he says an immanent natural explanation fits his atheism, and that familiar physical law is not the whole of nature [S4]. primary_system ATHE at 0.7. A 4 at 0.7. B 2 at 0.7. mid_basin false. He would plot, dark and hollow. The chart image was not redrawn.

## Life and work

The CV gives Cornell, Oxford, Harvard, Berkeley, Princeton, and New York University [S1]. The Balzan page gives Belgrade and says the Harvard doctorate was under John Rawls [S2]. The CV of June 2024 still lists him as emeritus [S1].

## Contribution and impact

The span used is 1970 to 2023 [S1]. Mind and Cosmos (2012) is the book read for nature [S4]. The coarse band is 20c_late, because more of those years fall before 2000 than after.

## Childhood and education

The pages read do not describe the childhood household. He entered Cornell in 1954, at 17 [S1].

## Adult working worldview

He writes that it is not just that he does not believe in God. He hopes there is no God, and he does not want the universe to be like that [S3]. In Mind and Cosmos he will not treat design as a real option. The alternative he wants complicates the immanent natural order and does not invoke a transcendent being. A preference for that explanation, he says, is congruent with his atheism [S4]. He also says the doctrine that life has involved nothing but physical law is not unassailable [S4]. That is no God, and a nature he will not hand entirely to familiar physical law. B is 2.

## Heritage (context only)

The CV and the Balzan page, as read, do not give a childhood religion [S1, S2].

## Timing

The span is 1970 to 2023. He was 33 in 1970 [S1]. The 1997 and 2012 books are inside the span.

## Lane B notes (labeled belief model)

He does not call the natural order God [S3, S4]. The books are prose. Belief, not a finding.

## Open questions

The Oxford printings. An earlier denial would move the first year. The 2023 book, if it states a different account of nature.

## Research log

- 2026-12-12: Read his NYU CV of 5 June 2024, the Balzan bio-bibliography, the archive PDF of The Last Word at the fear-of-religion pages, and the archive PDF of Mind and Cosmos at the design paragraph and the cognition section before chapter 5. Did not open The Possibility of Altruism, The View from Nowhere, or the 2023 book.
---
