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
    - {date: 2026-12-08, by: "Grok Bot", summary: "Record created. Life from Britannica and IEP. God and cause from her 1973 essay The Metaphysical Versus the Man-Made, read on the ARI site. primary_system OBJCT at 0.7. A 4 at 0.7 (alt BELOW_THRESHOLD). B 4 at 0.7 (alt 3). D 4 at 0.7. E 4 at 0.7. C BELOW_THRESHOLD. mid_basin false at 0.7. Would plot, dark and hollow. Draft, not reviewed."}

identity:
  id: rand-ayn
  display_name: "Ayn Rand"
  roster:
    canonical_name: "Ayn Rand"
    rank: 253
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: philosophy-literature
    field_bucket: philosophy
  full_name: {value: "Alissa Zinovievna Rosenbaum", certainty: 0.7, cites: [{source: S2, locator: "original name"}], how_known: "Britannica scholars. The published name is Ayn Rand."}
  native_name: {value: UNKNOWN, how_known: "The original name is given in Latin letters. A form in another script was not in the pages read."}
  aliases:
    - {name: "Ayn Rand", kind: "pen or art name"}

basics:
  birth:
    date: {value: "1905-02-02", certainty: 0.7, cites: [{source: S2, locator: "February 2, 1905"}, {source: S3, locator: "February 2, 1905"}], how_known: "Britannica scholars and IEP agree."}
    place: {value: "St. Petersburg, Russia", modern_name: "Saint Petersburg, Russian Federation", certainty: 0.7, cites: [{source: S2, locator: "St. Petersburg, Russia"}, {source: S3, locator: "St. Petersburg"}], how_known: "Both sources. The polity name beyond Russia is not in those sentences."}
  death:
    date: {value: "1982-03-06", certainty: 0.7, cites: [{source: S2, locator: "March 6, 1982"}, {source: S3, locator: "March 6, 1982"}], how_known: "Britannica scholars and IEP agree. IEP: her New York City apartment."}
    place: {value: "New York, New York", modern_name: "New York City, United States of America", certainty: 0.7, cites: [{source: S2, locator: "New York, New York"}, {source: S3, locator: "New York City apartment"}], how_known: "Both sources."}
  first_lasting_contribution_year: {value: 1936, certainty: 0.7, cites: [{source: S3, locator: "We the Living (1936)"}], how_known: "IEP: We the Living, 1936, is the first novel it names. Britannica calls The Fountainhead (1943) her first major work. 1936 is the earlier published book."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S3, locator: "1936"}], how_known: "1936 is in this bucket (P2). The 1943 alternative is in the same bucket."}
  region_of_birth: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S2, locator: "Russia"}], how_known: "The Russian Federation is Eastern Europe in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S3, locator: "United States"}, {source: S2, locator: "New York"}], how_known: "She immigrated and the novels and the essay are the American work. IEP: she came to the United States after university."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S2, locator: "the article"}], how_known: "Britannica's grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the essay"}, {source: S3, locator: "proficient in English"}], how_known: "The essay and the novels IEP lists are English. IEP says she became proficient in English and wrote as a writer of fiction."}
  occupations: {value: ["writer", "philosopher"], certainty: 0.7, cites: [{source: S2, locator: "writer"}, {source: S3, locator: "Objectivism"}], how_known: "Britannica: writer. IEP: she advocated a philosophy she called Objectivism."}

contribution:
  primary_domain: literature
  era_bucket: 20c_late
  fields: {value: ["novels", "philosophy"], certainty: 0.7, cites: [{source: S3, locator: "1936; 1973"}], how_known: "The dated window is We the Living (1936) through the 1973 essay. 1936-1949 is 14 years. 1950-1973 is 24 years. The later band wins. Literature is the craft of the novels. Philosophy was the other candidate."}
  lasting_original_contributions:
    - {value: "We the Living", year: 1936, kind: work, lasting: "IEP names it as her first novel and says the later novels embodied the themes she then wrote as essays.", certainty: 0.7, cites: [{source: S3, locator: "1936"}], how_known: "IEP. The novel was not opened."}
    - {value: "The Fountainhead", year: 1943, kind: work, lasting: "Britannica: her first major work, a novel of individualism. IEP: it made her famous and became a best seller.", certainty: 0.7, cites: [{source: S2, locator: "1943"}, {source: S3, locator: "1943"}], how_known: "Both. The novel was not opened."}
    - {value: "Atlas Shrugged", year: 1957, kind: work, lasting: "IEP calls it her magnum opus.", certainty: 0.7, cites: [{source: S3, locator: "1957"}], how_known: "IEP. Not opened."}
    - {value: "The essay The Metaphysical Versus the Man-Made", year: 1973, kind: work, lasting: "Published in The Ayn Rand Letter, March 1973, and later in Philosophy: Who Needs It (1982). This file's scores are from it.", certainty: 0.7, cites: [{source: S1, locator: "March 1973"}], how_known: "The ARI page."}
  evidence_of_impact:
    - {value: "IEP: she was a major intellectual of the twentieth century, and the philosophy influenced academics and a wide public", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S3, locator: "opening"}], how_known: "IEP's opening judgment."}
  major_works:
    - {value: "We the Living", year: 1936, kind: book, certainty: 0.7, cites: [{source: S3, locator: "1936"}], how_known: "IEP. Not read."}
    - {value: "The Fountainhead", year: 1943, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1943"}], how_known: "Britannica. Not read."}
    - {value: "The Metaphysical Versus the Man-Made", year: 1973, kind: other, certainty: 0.7, cites: [{source: S1, locator: "March 1973"}], how_known: "The Ayn Rand Letter. Read on the ARI site."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The novels and the philosophy she named are lasting original work. IEP and Britannica treat them as such.", certainty: 0.7, cites: [{source: S3, locator: "opening"}, {source: S2, locator: "novels"}], how_known: "IEP and Britannica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not in the pages read. A critic's word for her later naturalism is not a childhood religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not described."}
  parents_and_household: []
  household_circumstances: {value: "IEP: raised in a middle-class family in St. Petersburg.", certainty: 0.7, cites: [{source: S3, locator: "middle-class family"}], how_known: "IEP. The parents' names are not in that sentence."}
  schooling:
    - {value: "Educated in Russia, then immigrated after university", stage: university, certainty: 0.7, cites: [{source: S3, locator: "educated there; graduating from university"}], how_known: "IEP. The university's name is not in the sentences used. The degree is after 18."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "She was born and educated in Russia, and IEP says she later became proficient in English. The home language is not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1936-1973", certainty: 0.7, cites: [{source: S3, locator: "1936"}, {source: S1, locator: "1973"}], how_known: "From We the Living to the essay. She died in 1982. The 1982 anthology of the essay was not used as a new end. The novels were not opened. The essay is the scored text and it is inside the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "The universe is not the product of a consciousness, human or divine. Knowledge is looking outward, not at revelations from a superior consciousness. Nature is ruled by the Law of Identity, not by will or chance.", certainty: 0.7, cites: [{source: S1, locator: "divine"}, {source: S1, locator: "Law of Identity"}], how_known: "The 1973 essay."}
  primary_system: {value: OBJCT, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "a philosophy she called Objectivism"}, {source: S1, locator: "the essay"}], how_known: "IEP: she advocated a philosophy she called Objectivism, and the 1973 essay is one of the essays from The Ayn Rand Letter, which IEP places in that project. The essay was read as the ARI web text, so not 1.0. Not ATHE as the code: she does not say the word atheist in the essay. The critics' use of that word is not hers. Not CHRIST. Not PANT: nature is not a divine entity."}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The novels are the same project, and they were not opened."}
  candidate_codes_considered:
    - {code: OBJCT, reason: "For: IEP says she called the philosophy Objectivism, and the essay states its metaphysics."}
    - {code: ATHE, reason: "Against as the code: the essay rejects a divine consciousness as the source of the universe. She does not say 'atheist' in the pages read. A critic says the naturalism involves an atheism. That word is the critic's."}
    - {code: PANT, reason: "Against: the universe is not ruled by a consciousness. God is not identified with nature."}
    - {code: CLASS_THEISM, reason: "Against: nature cannot be created, and it is not the product of a divine consciousness."}
  lio_axes:
    A_locus: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "human or divine"}, {source: S1, locator: "cannot be created"}], how_known: "The essay. Web text, so not 1.0. Alternative below the bar if rejecting a divine source is not a claim about where God is.", alternatives: [{value: BELOW_THRESHOLD, note: "She rejects the idea that the universe is the product of a divine consciousness. If that is only a rejection of one argument, and not a claim that there is no God in or out of the world, A is not scored.", cites: [{source: S1, locator: "divine"}]}], rationale: "LIO pole: the universe exists independent of any consciousness, cannot be created or annihilated, and is not the product of a divine consciousness. Nothing transcendent is left in the account she accepts."}
    B_cause: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "not ruled by a consciousness"}, {source: S1, locator: "nothing is exempt"}], how_known: "Scored on her account of nature (P6). She is not a scientist (P30): the lasting works named are novels and a philosophy, not a theory of a physical system. The essay is her statement. Web text, so not 1.0. Alternative 3 if volition is read as a break in the law.", alternatives: [{value: 3, note: "She says man has volition. If that volition is not bound by the law, B is 3. She says volition does not contradict identity, and that nothing is exempt.", cites: [{source: S1, locator: "volition"}]}], rationale: "LIO pole: nature is not ruled by a consciousness or by will or by chance, but by the Law of Identity. From dust to a galaxy to life, the forms are caused by the identities of the elements. Nothing is exempt from that law. Volition, she says, does not contradict identity, and man cannot alter the elements of reality."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "She writes about survival and about character as a fact once chosen. She does not state a ledger of reward, punishment, or a divine consequence. Not guessed."}
    D_authority: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "looking outward"}, {source: S1, locator: "revelations"}], how_known: "The essay. Alternative 3 if ethics is a domain she leaves outside looking outward.", alternatives: [{value: 3, note: "The essay's ethics are not the passage scored. If a value-domain sits beside looking outward, D is 3.", cites: [{source: S1, locator: "the essay"}]}], rationale: "D 4: knowledge is looking outward at what exists. The view she rejects is looking inward at revelations from a superior consciousness. Revelation is not given a domain that outranks that looking."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "speck of dust"}, {source: S1, locator: "nothing is exempt"}], how_known: "Scored on the world's order (P7). The same essay.", rationale: "The Law of Identity covers a speck of dust, a galaxy, and the emergence of life, and she says nothing is exempt, including man. No hidden exception for an in-group. Survival talk is not scored here."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S1, locator: "cannot be created"}], how_known: "A is 4 at 0.7. The false branch uses A only (P10).", rationale: "Not a mid-basin theist. There is no transcendent creator in the account she accepts."}
  statements:
    - text: "To grasp the axiom that existence exists, means to grasp the fact that nature, i.e., the universe as a whole, cannot be created or annihilated, that it cannot come into or go out of existence. Whether its basic constituent elements are atoms, or subatomic particles, or some yet undiscovered forms of energy, it is not ruled by a consciousness or by will or by chance, but by the Law of Identity."
      cites: [{source: S1, locator: "Law of Identity"}]
      date: "1973-03"
      context: "The Metaphysical Versus the Man-Made, The Ayn Rand Letter, March 1973."
      axes: [A_locus, B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "The ARI Campus page of the essay. Not checked against the 1973 letter or the 1982 book."
    - text: "the notion that the universe has no independent existence, that it is the product of a consciousness (either human or divine or both)"
      cites: [{source: S1, locator: "human or divine"}]
      date: "1973-03"
      context: "She calls this the reversal she rejects, the primacy of consciousness, whose corollary is revelations from a superior consciousness."
      axes: [A_locus, D_authority]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Same page. The sentence is the view she rejects."
    - text: "But nothing is exempt from the Law of Identity."
      cites: [{source: S1, locator: "nothing is exempt"}]
      date: "1973-03"
      context: "After she says people treat man as exempt because of volition."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Same page."
  changes_over_life: []
  coder_notes: "Coder's call: literature as primary_domain, because the novels are the lasting books. Philosophy was the other candidate. Coder's call: OBJCT rather than ATHE, because she named Objectivism and did not say atheist in the essay. Coder's call: B 4, because she says nothing is exempt and that volition does not contradict identity. The novels were not opened. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "St. Petersburg and a middle-class family are stated. No further ethnic label in the pages read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1936-1973", certainty: 0.7, cites: [{source: S3, locator: "1936"}, {source: S1, locator: "1973"}], how_known: "See working_years. Death is 1982."}
  age_at_first_lasting_contribution: {value: 31, certainty: 0.7, cites: [{source: S2, locator: "1905"}, {source: S3, locator: "1936"}], how_known: "1936 minus 1905, no month adjustment (P30). If the first lasting book is The Fountainhead, the age is 38."}
  first_evidence_of_lio_type_views: {value: "1973: the essay (age 68)", certainty: 0.5, cites: [{source: S1, locator: "March 1973"}], how_known: "The essay is the dated evidence read. Earlier works not read. The year might be earlier."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "March 1973 is inside 1936-1973.", certainty: 0.7, cites: [{source: S1, locator: "1973"}], how_known: "The essay date and the span."}
  worldview_during_major_work: {value: "In the 1973 essay, inside the span, nature cannot be created, is not ruled by a divine consciousness or by chance, and nothing is exempt from the Law of Identity.", certainty: 0.7, cites: [{source: S1, locator: "1973"}], how_known: "The essay. The novels were not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The essay moves from an axiom, existence exists, to the Law of Identity and to what follows for nature and for man. It is an argument, not a formal system.", certainty: 0.5, cites: [{source: S1, locator: "existence exists"}], how_known: "Coder's reading of the form."}
  form_acquired: {value: UNKNOWN, how_known: "The essay does not say when she learned that form."}
  circle_present: {value: "no", rationale: "Nature is not a divine consciousness, and it is not ruled by one. God is not identified with the world.", certainty: 0.7, cites: [{source: S1, locator: "not ruled by a consciousness"}], how_known: "Her sentence. Lane B only."}
  reading: "Lane B, as belief, not a finding. No creator, and a law with nothing exempt, is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The novels were not used."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "1973 essay: the universe cannot be created and is not the product of a divine consciousness, and knowledge is not revelations from a superior consciousness. She does not say the word atheist in the essay."
    cites: [{source: S1, locator: "human or divine"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in her American years."
  practice_gap:
    gap: aligned
    evidence: "The essay states the metaphysical stance it describes. No contrary adult text is in the pages read."
    cites: [{source: S1, locator: "the essay"}]

institutions: []
collaborators:
  - {value: "Nathaniel Branden", relation: collaborator, certainty: 0.7, cites: [{source: S3, locator: "Branden"}], how_known: "IEP: he wrote essays published with her sanction, and they parted in 1968. No roster id."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 253"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The essay was read on the ARI site, not in the March 1973 Ayn Rand Letter or the 1982 book."
    - "The novels were not opened. The first year is We the Living, 1936. Britannica's 'first major work' is The Fountainhead, 1943. Same P2 bucket."
    - "A critic's sentence that her naturalism involves an atheism was not used as her word."
  open_questions:
    - "The printing of the March 1973 letter, if the web text has dropped a sentence."
    - "A sentence in her own words that says atheist would not change A. It would only name the word."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Ayn Rand"
    citation: "Rand, Ayn. 'The Metaphysical Versus the Man-Made.' The Ayn Rand Letter, March 1973. Later in Philosophy: Who Needs It (1982). Read at https://courses.aynrand.org/works/the-metaphysical-versus-the-man-made/"
    url: "https://courses.aynrand.org/works/the-metaphysical-versus-the-man-made/"
    accessed: 2026-12-08
    reliability_note: "The Ayn Rand Institute's web text of her essay. Not checked against the 1973 letter. Used as her words."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing, lane_b, religion_conformity, contribution]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Brian Duignan, Encyclopaedia Britannica"
    citation: "Duignan, Brian. 'Ayn Rand.' Encyclopaedia Britannica, Scholars. https://kids.britannica.com/scholars/article/Ayn-Rand/62648"
    url: "https://kids.britannica.com/scholars/article/Ayn-Rand/62648"
    accessed: 2026-12-08
    reliability_note: "A signed encyclopedia article. Used for the original name, the dates, and The Fountainhead (1943)."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S3
    type: secondary
    kind: encyclopedia
    author: "Internet Encyclopedia of Philosophy"
    citation: "Internet Encyclopedia of Philosophy. 'Ayn Rand.' https://iep.utm.edu/rand/ Life section: birth 2 February 1905, St. Petersburg; We the Living 1936; The Fountainhead 1943; Atlas Shrugged 1957; death 6 March 1982, New York. Opening: a philosophy she called Objectivism."
    url: "https://iep.utm.edu/rand/"
    accessed: 2026-12-08
    reliability_note: "A reference article. Used for the life, the book years, the name Objectivism, and Branden. The novels were not opened."
    source_quality: "reference entry"
    used_for: [basics, contribution, childhood, worldview, institutions, collaborators, timing]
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

# Ayn Rand

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Ayn Rand, original name Alissa Zinovievna Rosenbaum, was born in St. Petersburg on 2 February 1905 and died in New York on 6 March 1982 [S2, S3]. In a 1973 essay she says nature cannot be created and is not ruled by a consciousness, by will, or by chance, but by the Law of Identity, and that nothing is exempt [S1]. primary_system OBJCT at 0.7. A 4 at 0.7. B 4 at 0.7 (alternative 3). mid_basin false. She would plot, dark and hollow. The chart image was not redrawn.

## Life and work

Britannica and IEP give the birth and the death [S2, S3]. IEP names We the Living (1936), The Fountainhead (1943), and Atlas Shrugged (1957) [S3]. She called the philosophy Objectivism [S3]. The novels were not opened.

## Contribution and impact

The first year used here is 1936 [S3]. Britannica's first major work is 1943, which is the same fine era bucket [S2]. The coarse band of 1936 through 1973 is 20c_late, because most of those years are 1950 or later.

## Childhood and education

IEP says a middle-class family in St. Petersburg, and an education in Russia before she immigrated [S3]. The childhood religion is not in the pages read.

## Adult working worldview

The 1973 essay says the universe exists independent of any consciousness, cannot be created, and is not the product of a human or divine consciousness [S1]. Nature is not ruled by a consciousness or by will or by chance, but by the Law of Identity, from a speck of dust to a galaxy to life [S1]. Nothing is exempt, and volition does not contradict identity [S1]. That is her Objectivism, not a creator, and a law with no stated exception [S1, S3].

## Heritage (context only)

No birth religion is named in the pages read.

## Timing

The span used is 1936 to 1973. She was 31 in 1936 and 68 in 1973 [S2, S3]. The essay falls inside the span. She died in 1982 [S2].

## Lane B notes (labeled belief model)

No divine ruler, and a law nothing is exempt from [S1]. Not the circle. Not the mid-basin shape. Belief, not a finding.

## Open questions

The March 1973 printing of the letter. The novels were not read.

## Research log

- 2026-12-08: Read the ARI page of the 1973 essay, the Britannica scholars article, and the IEP life and opening. Did not open the novels, the 1973 letter as printed, or the 1982 book. Did not use a critic's word "atheism" as hers.
---
