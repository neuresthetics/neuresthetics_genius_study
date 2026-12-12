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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from Mark C. Murphy's Britannica article and the Notre Dame obituary. God and nature from the 9 November 2012 lecture Catholic Instead of What?, read as an unofficial transcript. primary_system CHRIST at 0.7. A 1 at 0.7 (alt 0). B 2 at 0.7 (alt 3). D 2 at 0.7. C 1 at 0.7. E 2 at 0.5. mid_basin TODO: A 1 and B 2, no branch. Would plot, dark and hollow. Draft, not reviewed."}

identity:
  id: macintyre-alasdair
  display_name: "Alasdair MacIntyre"
  roster:
    canonical_name: "Alasdair MacIntyre"
    rank: 436
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: philosophy-ethics
    field_bucket: philosophy
  full_name: {value: "Alasdair MacIntyre", certainty: 0.7, cites: [{source: S1, locator: "title"}, {source: S2, locator: "title"}], how_known: "Britannica and the Notre Dame notice. No fuller form was given."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form was given."}
  aliases: []

basics:
  birth:
    date: {value: "1929-01-12", certainty: 0.7, cites: [{source: S1, locator: "Jan. 12, 1929"}], how_known: "Murphy's Britannica article gives 12 January 1929. Notre Dame gives 1929 and says he was 96 at his death in 2025, which matches that year. The day is in Britannica only."}
    place: {value: "Glasgow, Scotland", modern_name: "Glasgow, United Kingdom", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Glasgow, Scot."}, {source: S2, locator: "native of Glasgow"}], how_known: "Britannica and Notre Dame."}
  death:
    date: {value: "2025-05-21", certainty: 1.0, cites: [{source: S1, locator: "May 21, 2025"}, {source: S2, locator: "May 21, 2025"}], how_known: "Britannica and the Notre Dame notice agree on the day."}
    place: {value: UNKNOWN, how_known: "Neither page names the place of death."}
  first_lasting_contribution_year: {value: 1958, certainty: 0.5, cites: [{source: S1, locator: "Notes from the Moral Wilderness (1958-59)"}], how_known: "Britannica dates that essay 1958-59 and says the rest of the career worked out its idea. A range counts from its start (P12). Marxism: An Interpretation (1953) is the allegiance he left, so it is not listed as lasting. The year might be earlier if another lasting piece is earlier than this essay."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "1958 is in this bucket (P2). A start in 1953 would be in it too."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Glasgow"}], how_known: "The United Kingdom is Northern Europe in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "immigrated in 1970"}, {source: S2, locator: "Notre Dame in 1985"}], how_known: "He moved to the United States in 1970. The books from After Virtue through 2016, and the Notre Dame years from 1985, are the long part of the span. Oxford and the other British posts are earlier or visits."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}, {source: S2, locator: "He"}], how_known: "Britannica and Notre Dame."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the books"}, {source: S3, locator: "the lecture"}], how_known: "The titles and the lecture are English."}
  occupations: {value: ["philosopher", "professor"], certainty: 0.7, cites: [{source: S1, locator: "philosopher"}, {source: S2, locator: "professor of philosophy"}], how_known: "Britannica and Notre Dame."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_late
  fields: {value: ["moral philosophy", "virtue ethics", "political philosophy"], certainty: 0.7, cites: [{source: S1, locator: "1958; 1999"}], how_known: "The window is the 1958-59 essay through Dependent Rational Animals (1999) and Ethics in the Conflicts of Modernity (2016). 1958 through 1999 is 42 years. 2000 through 2016 is 17 years. 20c_late has more years."}
  lasting_original_contributions:
    - {value: "Notes from the Moral Wilderness, the essay that asked for a teleological ethics in which moral norms are part of the human good in community", year: 1958, kind: work, lasting: "Britannica says the rest of the career was given to making that idea precise. The essay was not opened.", certainty: 0.7, cites: [{source: S1, locator: "1958-59"}], how_known: "Britannica. The range is 1958-59. The start year is 1958 (P12)."}
    - {value: "After Virtue", year: 1981, kind: work, lasting: "Britannica and Notre Dame treat it as the book that set out the Aristotelian ethics the later work develops.", certainty: 0.7, cites: [{source: S1, locator: "After Virtue (1981)"}, {source: S2, locator: "After Virtue (1981)"}], how_known: "Both pages. The book was not opened."}
    - {value: "Whose Justice? Which Rationality? and Three Rival Versions of Moral Enquiry", year: 1988, kind: work, lasting: "Britannica says these defend a historicist, non-relativist account of how one tradition can show itself superior to another.", certainty: 0.7, cites: [{source: S1, locator: "1988; 1990"}], how_known: "Britannica. Three Rival Versions is the 1988 Gifford Lectures, published 1990 (Notre Dame). Not opened."}
    - {value: "Dependent Rational Animals", year: 1999, kind: work, lasting: "Britannica: an Aristotelian politics of local community, against the nation-state as the frame of justice.", certainty: 0.7, cites: [{source: S1, locator: "1999"}], how_known: "Britannica. Not opened."}
    - {value: "Ethics in the Conflicts of Modernity", year: 2016, kind: work, lasting: "Notre Dame lists it among the books after After Virtue. Not opened. It is the latest book those pages name.", certainty: 0.7, cites: [{source: S2, locator: "2016"}], how_known: "The Notre Dame notice."}
  evidence_of_impact:
    - {value: "Notre Dame calls him the most important figure in modern virtue ethics, and Britannica calls After Virtue the work that set out the ideas of the rest of the career", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S2, locator: "virtue ethics"}, {source: S1, locator: "After Virtue"}], how_known: "The two pages."}
  major_works:
    - {value: "After Virtue", year: 1981, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1981"}], how_known: "Britannica. Not read."}
    - {value: "Catholic Instead of What?", year: 2012, kind: "lecture series", certainty: 0.7, cites: [{source: S4, locator: "2012 conference"}, {source: S3, locator: "title"}], how_known: "Notre Dame lists the lecture at the 2012 fall conference. The words were read in an unofficial transcript."}
  honours:
    - {value: "President of the American Philosophical Association", certainty: 0.7, cites: [{source: S2, locator: "former president"}], how_known: "Notre Dame. The year is not given."}
  definition_fit: {value: "clearly meets", rationale: "After Virtue and the books that follow it are lasting original work in moral philosophy.", certainty: 0.7, cites: [{source: S1, locator: "After Virtue"}], how_known: "Britannica and Notre Dame."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not in the pages read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not in the pages read."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Not in the pages read."}
  schooling:
    - {value: "University of London, bachelor's degree in classics, 1949", stage: university, years: "to 1949", certainty: 0.7, cites: [{source: S1, locator: "1949"}], how_known: "Britannica. Queen Mary College is the Notre Dame wording for that degree."}
    - {value: "University of Manchester, master's degree in philosophy, 1951", stage: university, years: "1951", certainty: 0.7, cites: [{source: S1, locator: "1951"}], how_known: "Britannica."}
    - {value: "University of Oxford, master's degree in philosophy, 1961", stage: university, years: "1961", certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "Classics and philosophy are named. Mathematics before 18 is not."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Glasgow is named. The childhood language is not."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1958-2016", certainty: 0.7, cites: [{source: S1, locator: "1958-59"}, {source: S2, locator: "2016"}], how_known: "From the essay Britannica treats as the start of the lasting project to the latest book Notre Dame names. He died in 2025. Lectures after 2016 are not listed as lasting books."}
  nominal_affiliations:
    - {value: "The 2012 lecture speaks as a Catholic: creeds, the Eucharist, the bishops, and prayer.", certainty: 0.7, cites: [{source: S3, locator: "Catholic Christians believe"}], how_known: "The lecture. The date he entered the church is not in the pages read."}
  self_described_science_religion_relation: {value: "He says that to study nature as physicists, chemists, and biologists do is already to have excluded God from the objects of that enquiry, and that Catholics can agree with that. He also says God ordains laws of nature and works miracles, and that if God did not exist, nature would not exist.", certainty: 0.7, cites: [{source: S3, locator: "excluded God"}, {source: S3, locator: "laws of nature"}], how_known: "The 2012 lecture, read as an unofficial transcript, so not 1.0."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "Catholic Christians believe"}], how_known: "A public lecture he describes as a paper. The text used is an unofficial transcript, so not 1.0. The working frame is Catholic faith: incarnation, Eucharist, bishops, scripture, and prayer. The Aristotelian argument sits inside that. Not CLASS_THEISM alone: the church and the sacraments are not a side note. Not CLTHEI alone: the first-cause argument is part of the same account.", alternatives: [{value: CLASS_THEISM, note: "He restates an argument from the actualization of possibilities to an agent prior to nature. If that argument is the metaphysics and the church is only the setting, the code is CLASS_THEISM. The lecture keeps the creeds and the bishops in the same account.", cites: [{source: S3, locator: "if God didn't exist"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "The early Marxism is a phase he left, not a second system kept beside the later one."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "For: he speaks as a Catholic, of the Word made flesh, the Eucharist, the bishops, and prayer, and he states the God of that faith."}
    - {code: CLASS_THEISM, reason: "He gives an a posteriori argument: a set of possibilities is actualized only by an agent outside that set. That argument is inside the Catholic account, not instead of it."}
    - {code: CLTHEI, reason: "He says God works miracles and intervenes here and not there, and he speaks of prayer. Those are features of the Catholic account, not a separate popular theism."}
    - {code: ATHE, reason: "Against: he says belief in God now includes the denial of scientific naturalism, and that if God did not exist, nature would not."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "Creator and first cause"}], how_known: "The lecture, unofficial transcript, so not 1.0. Alternative 0 if 'prior to and independent of nature' is the whole locus and omnipresence is not a presence in the world.", alternatives: [{value: 0, note: "God is prior to and independent of nature, and is the agent who actualizes it. If omnipresence and providence do not place God in the world, A is 0.", cites: [{source: S3, locator: "prior to and independent of nature"}]}], rationale: "Leans to a transcendent person: creator and first cause, prior to and independent of nature, who addresses persons and works miracles. The outside pole is limited because the same sentence calls God omnipresent and the providential sustainer of the natural order."}
    B_cause: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "ordains laws of nature and works miracles"}], how_known: "Scored on his account of nature (P6). He is not a scientist: the lasting works are moral and political philosophy (P30, P33). The lecture is his statement. Alternative 3 if the miracles are one limited exception beside ordained laws.", alternatives: [{value: 3, note: "He says God ordains laws of nature. If the miracles are one stated, limited exception, B is 3. He also says God intervenes here and not there, which is not one limited case.", cites: [{source: S3, locator: "intervenes here and not there"}]}], rationale: "Mixed: laws of nature are ordained, and miracles and selective intervention are part of how events go. Not B 4: he states miracles. Not B 3 as the value: 'here and not there' is not one limited exception. Not B 0 or 1: the laws are part of the account."}
    C_ledger: {value: 1, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "estranged from God"}], how_known: "The lecture. Personal estrangement and redemption, not an impersonal ledger. Alternative 0 if rebellion and redemption are the full reward-and-punishment pole.", alternatives: [{value: 0, note: "Estrangement by rebellious wills and reconciliation only through the incarnate God is a personal ledger at the pole, if nothing impersonal remains.", cites: [{source: S3, locator: "redemptive work"}]}], rationale: "Leans interventionist: we are estranged from God by rebellious wills and not fully human until reconciled through God incarnate. That is a ledger of persons. The Moses-and-Socrates difference in address is revelation and is scored here, not on E (P7)."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "excluded God"}, {source: S3, locator: "authorized the apostles"}], how_known: "The lecture. Two domains. Alternative 1 if the bishops' teaching outranks the historical enquiry he also treats as mattering.", alternatives: [{value: 1, note: "Faith in the Jesus of the church is primarily because God authorized the apostles and the bishops, not only because of historical scholarship. If that authorization outranks enquiry, D is 1.", cites: [{source: S3, locator: "authorized the apostles"}]}], rationale: "D 2: physics, chemistry, and biology, as he describes those enquiries, exclude God from their objects, and he accepts that limit. Scripture, the bishops, and the creeds decide the Catholic account of God, miracles, and redemption. Neither side is described as cancelling the other inside the other's work. Historical scholarship still matters, and it does not by itself settle which Jesus is the object of faith."}
    E_scope: {value: 2, basis: written_profession, certainty: 0.5, cites: [{source: S3, locator: "intervenes here and not there"}], how_known: "Scored on the world's order (P7). Laws are ordained, and intervention is selective. Certainty is 0.5 because the same sentence mixes miracles with the address to Moses rather than Socrates, and that address is scored on C. Alternative 3 if the miracles are one limited exception in an otherwise common order.", alternatives: [{value: 3, note: "Ordained laws of nature are the common order. If 'here and not there' is one limited class of miracles, E is 3.", cites: [{source: S3, locator: "laws of nature"}]}], rationale: "Mixed on the world's order: God ordains laws of nature and also intervenes here and not there and works miracles. The favored address to Moses is not counted again on E."}
  mid_basin: {value: TODO, how_known: "A is 1 at 0.7 and B is 2 at 0.7. The test has no branch for A at most 1 with B at 2 (P4, P6). Not scored true or false.", note: "The alternative B 3 would meet the true branch if it were the value. It is not the value."}
  statements:
    - text: "If we are to think of God as he is, then we have to think of him as both Creator and first cause, omnipresent and providential sustainer of the natural order, and as one who intervenes here and not there; who addresses Moses but not Socrates; who spoke his definitive words to us in Hebrew, Aramaic, and Greek, not in Irish or German; who both ordains laws of nature and works miracles."
      cites: [{source: S3, locator: "Creator and first cause"}]
      date: "2012-11-09"
      context: "Catholic Instead of What?, the Notre Dame lecture. He is saying what a reflective Catholic account of God and of ourselves has to include. He has already said this is his paper."
      axes: [A_locus, B_cause, C_ledger, E_scope]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
      note: "Unofficial transcript. Notre Dame confirms that he gave a lecture of this title at the 2012 conference. Not his manuscript."
    - text: "Catholics and many other theists should find it difficult to treat this argument as unsound, since it is a restatement of our belief that, if God didn't exist, neither would nature exist."
      cites: [{source: S3, locator: "if God didn't exist"}]
      date: "2012-11-09"
      context: "The same lecture, after an argument that a set of possibilities is actualized only by an agent outside that set."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
  changes_over_life:
    - {value: "Britannica: the early work was Marxist, including Marxism: An Interpretation (1953). He left that allegiance because Marxist regimes could not be criticized in Marxist moral terms. The later books are the Aristotelian project. The 2012 lecture is the Catholic statement used for the scores.", certainty: 0.7, cites: [{source: S1, locator: "Marxism: An Interpretation"}], how_known: "Britannica. The date he entered the Catholic church is not in the pages read."}
  coder_notes: "Coder's call: CHRIST, not CLASS_THEISM and not CLTHEI, because the lecture keeps church, scripture, and the first-cause argument in one Catholic account. Coder's call: B 2 rather than 3, because intervention 'here and not there' is not one limited exception. Coder's call: mid_basin stays TODO. The 1953 book is the phase he left and is not in the span. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Glasgow is named. No further label."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The adult lecture is Catholic. The childhood church is not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1958-2016", certainty: 0.7, cites: [{source: S1, locator: "1958-59"}, {source: S2, locator: "2016"}], how_known: "See working_years. Death is 2025."}
  age_at_first_lasting_contribution: {value: 29, certainty: 0.5, cites: [{source: S1, locator: "1929; 1958"}], how_known: "1958 minus 1929 (P30). The birth day is one source, and the essay's year is the start of a range. If the lasting start is After Virtue, the age is 52."}
  first_evidence_of_lio_type_views: {value: "no LIO-type view found", certainty: 0.5, cites: [{source: S3, locator: "2012"}], how_known: "B is 2, not 3 or 4. A is 1. Neither is an LIO-type view (P27). The label used below is the closed list's 'no LIO-type views found'."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The 2012 lecture is inside the span and scores B at 2, which is not an LIO-type view.", certainty: 0.7, cites: [{source: S3, locator: "2012"}], how_known: "P27."}
  worldview_during_major_work: {value: "The 2012 lecture, inside the span, states a Catholic God who is creator, who ordains laws of nature, and who works miracles. The early Marxism is a phase he left.", certainty: 0.7, cites: [{source: S3, locator: "2012"}, {source: S1, locator: "Marxism"}], how_known: "The lecture and Britannica."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lecture and the books, as described, argue in prose. They are not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S3, locator: "the lecture"}], how_known: "The lecture. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "God is prior to and independent of nature. Nature would not exist if God did not. That is not God identical with the world.", certainty: 0.7, cites: [{source: S3, locator: "if God didn't exist"}], how_known: "The lecture. Lane B only."}
  reading: "Lane B, as belief, not a finding. A creator who also works miracles is the shape the mid-basin test does not decide, because B is 2. The fear hypothesis is not applied."
  notes: "The early Marxism is in the change note, not in the scores."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_catholic
    detail: "2012 lecture: he speaks as a Catholic of the creeds, the Eucharist, the bishops, and a creator who works miracles."
    cites: [{source: S3, locator: "Catholic Christians believe"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for that stance in the United States in these years."
  practice_gap:
    gap: aligned
    evidence: "The lecture states the Catholic affiliation it describes. No adult text in the pages read leaves it."
    cites: [{source: S3, locator: "the lecture"}]

institutions:
  - {value: "University of Notre Dame", role: "professor of philosophy, later emeritus, and senior research fellow", kind: university, years: "1985-2010; fellow after", certainty: 0.7, cites: [{source: S2, locator: "1985; emeritus in 2010"}], how_known: "Notre Dame. He gave the fall-conference lecture through 2022."}
  - {value: "Boston University, Vanderbilt University, and Duke University", role: "professor", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Boston University, Vanderbilt, Duke"}], how_known: "Britannica names them among the American posts. Years are not given there."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 436"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The 2012 lecture was read as an unofficial transcript. Notre Dame confirms the title and the 2012 conference, not the wording."
    - "After Virtue and the other books were not opened. Britannica is the account of them."
    - "The date he entered the Catholic church is not in the pages read."
    - "Birth day is Britannica. Notre Dame confirms 1929 and Glasgow."
  open_questions:
    - "His own text of the 2012 lecture, if the transcript has changed a sentence."
    - "A dated statement of when the Catholic commitment began, if it is later than the books."
    - "Whether After Virtue's rejection of Aristotle's metaphysical biology changes B. The book was not opened. Britannica describes that rejection as about ethics and biology, not as a denial of miracles."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Mark C. Murphy"
    citation: "Murphy, Mark C. 'Alasdair MacIntyre.' Encyclopaedia Britannica. https://www.britannica.com/biography/Alasdair-MacIntyre Read as https://kids.britannica.com/scholars/article/Alasdair-MacIntyre/489873"
    url: "https://kids.britannica.com/scholars/article/Alasdair-MacIntyre/489873"
    accessed: 2026-12-12
    reliability_note: "A signed Britannica article. Used for the life, the early Marxism, and the books. Not a substitute for After Virtue."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, institutions]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "Kenneth Hallenius"
    citation: "Hallenius, Kenneth. 'de Nicola Center Mourns the Passing of Alasdair MacIntyre (1929-2025).' University of Notre Dame, 23 May 2025. https://ethicscenter.nd.edu/news/de-nicola-center-mourns-the-passing-of-alasdair-macintyre-19292025/"
    url: "https://ethicscenter.nd.edu/news/de-nicola-center-mourns-the-passing-of-alasdair-macintyre-19292025/"
    accessed: 2026-12-12
    reliability_note: "The center's notice. Used for the death, Glasgow, the posts, and the book list. It includes quotations from colleagues about his character. Those are not used for the scores."
    source_quality: other
    used_for: [identity, basics, contribution, institutions]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Alasdair MacIntyre"
    citation: "MacIntyre, Alasdair. 'Catholic Instead of What?' Lecture at the Notre Dame Center for Ethics and Culture fall conference, 9 November 2012. Read as the transcript at https://chamberscreek.net/library/macintyre/macintyre2012catholic.html The page calls it a transcript of the lecture, with questions after."
    url: "https://chamberscreek.net/library/macintyre/macintyre2012catholic.html"
    accessed: 2026-12-12
    reliability_note: "An unofficial transcript. Notre Dame's conference page names the lecture in 2012. The wording was not checked against a recording or his manuscript. Capped as a web copy."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity, timing, lane_b]
  - id: S4
    type: secondary
    kind: "institutional page"
    author: "University of Notre Dame"
    citation: "University of Notre Dame, de Nicola Center for Ethics and Culture. '2012: Exploring the Many Facets of Justice.' Lists 'Catholic Instead of What?' by Alasdair MacIntyre. https://ethicscenter.nd.edu/programs/fall-conference/2012/"
    url: "https://ethicscenter.nd.edu/programs/fall-conference/2012/"
    accessed: 2026-12-12
    reliability_note: "The center's conference page. Used to confirm that he gave a lecture of this title in 2012. It does not print the text."
    source_quality: other
    used_for: [contribution, worldview]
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

# Alasdair MacIntyre

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alasdair MacIntyre was born in Glasgow on 12 January 1929 and died on 21 May 2025 [S1, S2]. After Virtue (1981) is the book both pages treat as the statement of his Aristotelian ethics [S1, S2]. In the 2012 lecture Catholic Instead of What? he says God is creator and first cause, ordains laws of nature, and works miracles [S3]. primary_system CHRIST at 0.7. A 1 at 0.7. B 2 at 0.7. mid_basin has no branch. He would plot, dark and hollow. The chart image was not redrawn.

## Life and work

Britannica gives London in 1949, Manchester in 1951, Oxford in 1961, and the move to the United States in 1970 [S1]. Notre Dame gives the Glasgow origin, the Notre Dame appointment in 1985, emeritus status in 2010, and the death on 21 May 2025 [S2].

## Contribution and impact

The essay Britannica treats as the start is Notes from the Moral Wilderness (1958-59) [S1]. After Virtue is 1981. The latest book Notre Dame names is Ethics in the Conflicts of Modernity (2016) [S2]. The coarse band is 20c_late. The 2012 lecture is the text used for God and nature. The books were not opened [S3].

## Childhood and education

The childhood household is not in the pages read. The degrees are classics at London and philosophy at Manchester and Oxford [S1].

## Adult working worldview

Britannica says the early allegiance was Marxist, and that he left it [S1]. In 2012 he speaks as a Catholic. God, he says, is creator and first cause, omnipresent, the providential sustainer of the natural order, and one who intervenes here and not there, ordains laws of nature, and works miracles [S3]. If God did not exist, he says, nature would not [S3]. Physics, as he describes it, does not have God among its objects, and he accepts that limit [S3]. The laws and the miracles are both in the account, so B is 2. The test for a mid-basin theist has no branch for that pair.

## Heritage (context only)

The childhood church is not stated. The 2012 lecture is the adult affiliation [S3].

## Timing

The span used is 1958 to 2016. He was 29 in 1958 [S1]. The lecture is inside the span. The Marxist book of 1953 is the phase he left and is not in the span [S1].

## Lane B notes (labeled belief model)

God, in the lecture, is prior to nature [S3]. Not the circle. Belief, not a finding.

## Open questions

His own text of the lecture. The date of the Catholic commitment. After Virtue, if its remark on metaphysical biology bears on miracles.

## Research log

- 2026-12-12: Read Murphy's Britannica article, the Notre Dame death notice, the Notre Dame 2012 conference page, and the chamberscreek transcript of Catholic Instead of What? Did not open After Virtue, the 1958 essay, or a recording of the lecture.
---
