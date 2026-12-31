---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 3
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Britannica article body, not the Top Questions. A 2 at 0.7 from The Minimum Working Hypothesis: the Ground is at once transcendent and immanent. B below the bar: the Dharma is a way of life, not a law of events. Would not plot. Draft, not reviewed."}
    - {date: 2026-12-31, by: "Grok Bot", summary: "B moves from 3 to 2, still at 0.5. Chapter 23 of The Perennial Philosophy says the exponents of that philosophy are convinced that miracles do happen, and that psychic healing is in steady supply. The earlier sentence still says a direct divine act is very exceptional. The two passages disagree on how often miracles enter events, so certainty stays 0.5 and 3 stays the alternative. A stays 2 at 0.7. mid_basin stays below the bar. He would plot faded."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "B moved from below the bar to 3 at 0.5. The Perennial Philosophy says Providence usually appears to work by wholly natural means, and that very exceptionally the divine Mind may act directly, so that the working appears miraculous. The hedges keep the certainty at 0.5. mid_basin stays below the bar. Would plot faded and hollow."}

identity:
  id: huxley-aldous
  display_name: "Aldous Huxley"
  roster:
    canonical_name: "Aldous Huxley"
    rank: 441
    F: 1
    models: [GPT]
    band: "single-source (1)"
    status: core
    field: literature
    field_bucket: literature
  full_name: {value: "Aldous Leonard Huxley", certainty: 0.7, cites: [{source: S1, locator: "Also known as"}], how_known: "The Britannica article's name line, not the Top Questions box. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Aldous Huxley", kind: "pen or art name"}

basics:
  birth:
    date: {value: "1894-07-26", certainty: 0.7, cites: [{source: S1, locator: "July 26, 1894"}], how_known: "The Britannica article body. One source."}
    place: {value: "Godalming, Surrey, England", modern_name: "Godalming, Surrey, England", polity_then: "England", certainty: 0.7, cites: [{source: S1, locator: "Godalming"}], how_known: "The article. It says England. It does not give a further constitutional title."}
  death:
    date: {value: "1963-11-22", certainty: 0.7, cites: [{source: S1, locator: "November 22, 1963"}], how_known: "The article body. One source. It also says he died aged 69."}
    place: {value: "Los Angeles, California", modern_name: "Los Angeles, California, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Los Angeles"}], how_known: "The article."}
  first_lasting_contribution_year: {value: 1921, certainty: 0.5, cites: [{source: S1, locator: "Crome Yellow"}, {source: S1, locator: "1916"}], how_known: "Crome Yellow, 1921, is the first novel the article names, and it says the first two novels established him. The same paragraph says he published a first book in 1916 and does not name it. The year might be earlier.", alternatives: [{value: 1916, note: "The untitled first book.", cites: [{source: S1, locator: "1916"}]}]}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1916"}], how_known: "Both candidate years are in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "England"}], how_known: "England is Western Europe in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "California"}], how_known: "He settled in California in the late 1930s. The earlier years were England and Italy, which are Western Europe. The essay used here is from the California years, so the work region is recorded as North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he. One source."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Brave New World"}, {source: S2, locator: "the essay"}], how_known: "The novels and the essay are English."}
  occupations: {value: ["novelist", "critic", "essayist"], certainty: 0.7, cites: [{source: S1, locator: "novelist and critic"}], how_known: "The article."}

contribution:
  primary_domain: literature
  era_bucket: 20c_early
  fields: {value: ["fiction", "essays"], certainty: 0.7, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1962"}], how_known: "From Crome Yellow in 1921 to Island in 1962. More of those years fall before 1950 than after, so the coarse band is 20c_early. He is not a scientist under P30. The novels are not a theory of physical systems."}
  lasting_original_contributions:
    - {value: "Brave New World", year: 1932, kind: work, lasting: "The article calls it the novel he remains best known for, and a model for much dystopian science fiction that followed.", certainty: 0.7, cites: [{source: S1, locator: "1932"}], how_known: "The article. The novel was not opened. Crome Yellow, 1921, is earlier and is the first named novel."}
    - {value: "The Perennial Philosophy", year: 1946, kind: work, lasting: "The article says many later works reflect the interest in Hindu philosophy and mysticism shown in Eyeless in Gaza, notably this book.", certainty: 0.7, cites: [{source: S1, locator: "1946"}], how_known: "The article. The book was not opened. Island, 1962, is the last novel named."}
  evidence_of_impact:
    - {value: "The article says Brave New World was a model for much later dystopian science fiction", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "dystopian science fiction"}], how_known: "The Britannica article body."}
  major_works:
    - {value: "Brave New World", year: 1932, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1932"}], how_known: "The article. Not opened."}
    - {value: "The Minimum Working Hypothesis", year: 1945, kind: other, certainty: 0.7, cites: [{source: S2, locator: "essay header"}], how_known: "The reprint says the essay subsequently appeared in Sebastian's notebook in Time Must Have a Stop (1945). The Vedanta and the West issue was not opened, so 1945 may be late."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Brave New World is a lasting original work in literature, and the article marks it as the novel he is known for.", certainty: 0.7, cites: [{source: S1, locator: "Brave New World"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The grandfather was a biologist. A household religion is not stated."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Third child of Leonard Huxley. Grandson of Thomas Henry Huxley. Brothers included Julian Huxley and Andrew Fielding Huxley.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "Leonard Huxley"}], how_known: "The article. Andrew Huxley is a different person on the roster and is not scored here."}
  household_circumstances: {value: UNKNOWN, how_known: "Godalming is the birthplace. The household is not described."}
  schooling:
    - {value: "Eton, where keratitis left him partially blind, then Balliol College, Oxford, graduating in 1916.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Balliol"}], how_known: "The article. He retained enough sight to read with difficulty."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "He hoped for a career in science, in a family of biologists, and keratitis turned him from it.", certainty: 0.7, cites: [{source: S1, locator: "keratitis"}], how_known: "The article. The age is the Eton and Oxford years."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Eton"}], how_known: "Inferred from the English schooling. Not named as a childhood language."}
  notable_events:
    - {value: "Keratitis at Eton left him partially blind.", certainty: 0.7, cites: [{source: S1, locator: "keratitis"}], how_known: "The article."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1921-1962", certainty: 0.5, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1962"}], how_known: "From Crome Yellow to Island. Certainty 0.5 because an untitled book in 1916 may start the span earlier. The essay is inside the span. He died in 1963."}
  nominal_affiliations:
    - {value: "In the essay he writes for those of us who are not members of an organized church by birth, and who have found that humanism and nature-worship are not enough.", certainty: 0.7, cites: [{source: S2, locator: "organized church"}], how_known: "The essay. An editor's later claim that he was initiated was not used. It is not his sentence."}
  self_described_science_religion_relation: {value: "He defines natural science as research into sense-experience, and religion as research into spiritual experience. In The Perennial Philosophy he says Providence usually appears to work by wholly natural means, and very exceptionally by a direct act that appears miraculous.", certainty: 0.7, cites: [{source: S2, locator: "natural science"}, {source: S4, locator: "wholly natural means"}], how_known: "The essay and the book. The book sentence is hedged with may and appear."}
  primary_system: {value: PANENT, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "transcendent and immanent"}], how_known: "His sentence keeps a Ground that is the principle of all manifestations and is at once transcendent and immanent. That is a divine reality that includes the world and exceeds it (PANENT, S6). Not HINDU as the code: he says he is not a member of an organized church, and Brahman is one name in a list. Not PANT: the Ground is unmanifested and transcendent, not only the world. Certainty 0.7 because HINDU is the live alternative and the magazine issue was not opened.", alternatives: [{value: HINDU, note: "Brahman and Dharma are in the list, and the essay was printed for Vedanta and the West. If that context is the working tradition, the code is HINDU. He lists several names and refuses a church.", cites: [{source: S2, locator: "Brahman"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "Clear Light of the Void is another name in the same list, not a second system he keeps beside the Ground."}
  candidate_codes_considered:
    - {code: PANENT, reason: "The Ground is the principle of all manifestations and is at once transcendent and immanent."}
    - {code: HINDU, reason: "The alternative. Brahman, Dharma, and the Vedanta magazine."}
    - {code: BUDDH, reason: "Against as the code: Clear Light of the Void is one name in the list, not a separate Buddhism."}
    - {code: PANT, reason: "Against: the Ground is unmanifested and transcendent, not identical with the world and nothing beyond it."}
    - {code: CHRIST, reason: "Against: he sets the hypothesis against the dogmatic working hypotheses of the churches, including the Catholics."}
    - {code: DEISM, reason: "Against: he does not reject a way or a Ground that can be known and become identical with. He is not stating a creator known only by reason (P27)."}
  lio_axes:
    A_locus: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "transcendent and immanent"}], how_known: "The magazine issue was not opened, and the alternative is named, so not 1.0. He states both poles in one sentence.", alternatives: [{value: 1, note: "If transcendent is the locus and immanent is only presence in the manifestations, A is 1. He says at once.", cites: [{source: S2, locator: "at once"}]}], rationale: "Mixed: the Ground is transcendent and immanent at once, the unmanifested principle of all manifestations. Not only outside the world, and not only the world. Becoming identical with it is the human end in the next sentence, not a second locus."}
    B_cause: {value: 2, basis: written_profession, certainty: 0.5, cites: [{source: S4, locator: "miracles do happen"}, {source: S4, locator: "wholly natural means"}], how_known: "Scored on the account of nature (P6). He is not a scientist (P30). Chapter 23 of The Perennial Philosophy says the exponents of that philosophy are convinced that miracles do happen, and that the miracles now in greatest demand are those of psychic healing, of which there is the steadest supply. An earlier chapter says a direct divine act is very exceptional and only appears miraculous. The two passages do not agree on how often miracles enter events, so certainty stays 0.5. The page is an unofficial web copy. Alternative 3 if the chapter 23 sentence only reports the tradition, and the earlier sentence's 'very exceptionally' is his own limit. Alternative BELOW_THRESHOLD if both passages are only reports of other people's views.", alternatives: [{value: 3, note: "If 'very exceptionally' is his own limit, and chapter 23 only describes the tradition he is expounding, B is 3. Chapter 23 says the exponents are convinced that miracles do happen, and he writes as one of those exponents.", cites: [{source: S4, locator: "very exceptionally"}]}, {value: BELOW_THRESHOLD, note: "If both passages only report other people's views of miracle, B stays below the bar.", cites: [{source: S4, locator: "miracles do happen"}]}], rationale: "Mixed, on nature: he says miracles do happen, and that psychic healing is in steady supply. The earlier sentence still allows wholly natural means as the ordinary appearance. Not B 3 as the value, because chapter 23 does not keep miracle as a rare exception. Not B 1: he does not say events are mostly interventions."}
    C_ledger: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S2, locator: "we get exactly what we ask for"}], how_known: "The disasters are the consequence of keeping the ego, not the sentence of a judging person. Certainty 0.5 because the alternative is live.", alternatives: [{value: 4, note: "If there is no ledger at all, only a final end, C is 4. He says we get what we ask for, inevitably.", cites: [{source: S2, locator: "inevitably"}]}], rationale: "Leans LIO: wars and the other disasters are what follows from not mortifying the ego. No judge is named. The limit is that a final end is still stated, so it is not scored as none."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "natural science"}, {source: S2, locator: "religion is also research"}], how_known: "Two researches, each with its own field.", alternatives: [{value: 3, note: "If the minimum hypothesis is only a tool and the spiritual research can look through dogma, D is 3.", cites: [{source: S2, locator: "looking through their dogmas"}]}], rationale: "D 2: sense-experience is the field of natural science, and nonsensuous experience is the field of the religious research. Church dogma, he says, makes most people find only what they were taught. Neither field is said to cancel the other."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether the same rules cover every kind of being (P7). The historical disasters are on C."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "B is scored only at 0.5, under the test's 0.7 bar. A is 2, which also has no true branch (P4).", note: "He would plot faded."}
  statements:
    - text: "That there is a Godhead, Ground, Brahman, Clear Light of the Void, which is the unmanifested principle of all manifestations. That the Ground is at once transcendent and immanent."
      cites: [{source: S2, locator: "minimum working hypothesis"}]
      date: "1945"
      context: "The Minimum Working Hypothesis, offered for those who are not members of an organized church and who have found humanism and nature-worship not enough. He says the hypothesis would seem to run to about this."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "scholarly edition"
      verified_on: 2026-12-12
      note: "The reprint says the essay later appeared in a character's notebook in Time Must Have a Stop (1945). The score uses the essay, not the novel. The Vedanta and the West issue was not opened. 1945 may be late."
    - text: "Analogously the physical situations willed by a divine Providence may be arranged by the perpetually creating Mind that sustains the universe—in which case Providence will appear to do its work by wholly natural means; or else, very exceptionally, the divine Mind may act directly on the universe from the outside, as it were—in which case the workings of Providence and the gifts of grace will appear to be miraculous."
      cites: [{source: S4, locator: "wholly natural means"}]
      date: "1945"
      context: "The Perennial Philosophy, after he compares the acts of a human mind with the sustaining of the universe. The sentence is his, not one of the anthology quotations."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read on the Huxley Archive page of the book. The printed edition was not compared. The em dash is the page's."
    - text: "Because they have had experience of the spiritual life and its by-products, the exponents of the Perennial Philosophy are convinced that miracles do happen, but regard them as things of little importance, and that mainly negative and anti-spiritual."
      cites: [{source: S4, locator: "miracles do happen"}]
      date: "1945"
      context: "The Perennial Philosophy, chapter 23, The Miraculous. He has just quoted teachers who warn against seeking miracles. The next sentence says the miracles now in greatest demand are those of psychic healing, of which there is the steadest supply."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Read in the Huxley Archive PDF of the book. The printed edition was not compared. The scan breaks the line after 'happen, but'."
  changes_over_life: []
  coder_notes: "Coder's call: A is 2 because he says both. Coder's call: B 2 at 0.5. Chapter 23 says miracles do happen. The earlier sentence says a direct act is very exceptional, so 3 stays the alternative and certainty stays 0.5. He would plot faded. The editor's sentence that he believed in God, and the editor's report of an initiation, are not his words and are not scored. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "An English family is stated. No further label was read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated. The essay's 'not congenitally the members of an organized church' is his adult phrasing for the people he includes himself among."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "An editor says he was initiated. That sentence is not his, and it was not used."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1921-1962", certainty: 0.5, cites: [{source: S1, locator: "1921"}, {source: S1, locator: "1962"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 27, certainty: 0.5, cites: [{source: S1, locator: "1894"}, {source: S1, locator: "1921"}], how_known: "1921 minus 1894, no month adjustment (P30). Certainty 0.5 because the year may be 1916, which would make him 22."}
  first_evidence_of_lio_type_views: {value: "The Perennial Philosophy: Providence appears to work by wholly natural means, and very exceptionally a direct divine act appears miraculous.", year: 1945, certainty: 0.5, cites: [{source: S4, locator: "wholly natural means"}], how_known: "The sentence scores B at 3. Earlier works were not read for an earlier sentence, so 0.5. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1945 is inside 1921-1962. The B score is 3 at 0.5.", certainty: 0.5, cites: [{source: S4, locator: "wholly natural means"}], how_known: "The book. Earlier works not read."}
  worldview_during_major_work: {value: "The essay is the Ground that is transcendent and immanent, inside the span. The Perennial Philosophy of the same year is the nature sentence. Brave New World was not opened for a different view. No reversal was read.", certainty: 0.7, cites: [{source: S2, locator: "the Ground"}, {source: S4, locator: "1945"}], how_known: "The novel of 1932 was not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is the novel and the essays, not a formal system.", certainty: 0.7, cites: [{source: S1, locator: "Brave New World"}], how_known: "The article. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "No childhood formal system is dated."}
  circle_present: {value: "yes", rationale: "The Ground is immanent as well as transcendent, the principle of the manifestations, and he says a person can become identical with it.", certainty: 0.7, cites: [{source: S2, locator: "immanent"}], how_known: "The essay. Lane B only. Not a finding."}
  reading: "Lane B, as belief, not a finding. A Ground that is both beyond and in the manifestations, with B at 3 only at 0.5, is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The novel's reuse of the essay was not scored as the character's speech."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "The essay states a minimum hypothesis of a Godhead or Ground, and he writes as one of those who are not members of an organized church. The pages read do not use the name of a church he joined."
    cites: [{source: S2, locator: "organized church"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in England or California in his years."
  practice_gap:
    gap: aligned
    evidence: "The essay is his own statement of the hypothesis. No text in the pages read rejects it. The editor's initiation report was not used."
    cites: [{source: S2, locator: "minimum working hypothesis"}]

institutions:
  - {value: "Balliol College, Oxford", role: "student, graduated 1916", kind: university, years: "to 1916", certainty: 0.7, cites: [{source: S1, locator: "1916"}], how_known: "The article."}
  - {value: "The Athenaeum", role: "staff, 1919-1921", kind: other, years: "1919-1921", certainty: 0.7, cites: [{source: S1, locator: "Athenaeum"}], how_known: "The article. A periodical, not a university."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 441"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The essay text is a reprint. The Vedanta and the West issue was not opened."
    - "The same essay was later put in a character's notebook. The score uses the essay."
    - "An editor says he was initiated and that he believed in God. Those sentences are not his."
  open_questions:
    - "The Vedanta and the West issue and year, if the wording differs from the reprint."
    - "Compare the Perennial Philosophy sentences with a printed edition. The web copy was not checked against one."
    - "An earlier book, if it states the same view of natural means and rare miracle. That could raise the certainty of the year."
    - "Brave New World was not opened."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Aldous Huxley.' Article body, Britannica Editors. https://www.britannica.com/biography/Aldous-Huxley"
    url: "https://www.britannica.com/biography/Aldous-Huxley"
    accessed: 2026-12-12
    reliability_note: "The article body. The Top Questions box was not used. One encyclopedia, so life facts stay at 0.7."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Aldous Huxley"
    citation: "Huxley, Aldous. 'The Minimum Working Hypothesis.' Reprinted in Jacqueline Hazard Bridgeman, ed., Huxley and God: Essays. The reprint says the essay later appeared in Time Must Have a Stop (1945). https://huxleyarchive.org/Non-fiction/BOOKS/Huxley%20and%20God.pdf"
    url: "https://huxleyarchive.org/Non-fiction/BOOKS/Huxley%20and%20God.pdf"
    accessed: 2026-12-12
    reliability_note: "His essay, in a later reprint. The magazine issue was not opened. The novel's reuse was not scored."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview, religion_conformity]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "Aldous Huxley"
    year: 1945
    citation: "Huxley, Aldous. The Perennial Philosophy. 1945. Chapter 2 on Providence, natural means, and miracle, and chapter 23, The Miraculous. Read in the Huxley Archive PDF. https://huxleyarchive.org/Non-fiction/BOOKS/The%20perennial%20philosophy.pdf"
    url: "https://huxleyarchive.org/Non-fiction/BOOKS/The%20perennial%20philosophy.pdf"
    accessed: 2026-12-31
    reliability_note: "His book, read in an unofficial web PDF. The printed edition was not compared. The B score stays at 0.5 because chapter 2 and chapter 23 do not agree on how often miracles enter events."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
---

# Aldous Huxley

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Aldous Leonard Huxley was born in Godalming on 26 July 1894 and died in Los Angeles on 22 November 1963 [S1]. Brave New World is 1932 [S1]. In The Minimum Working Hypothesis he says the Ground is at once transcendent and immanent [S2]. primary_system is PANENT. A is 2 at 0.7. B is 2 at 0.5 from The Perennial Philosophy [S4]. He would plot faded. The chart image was not redrawn.

## Life and work

He was the grandson of Thomas Henry Huxley, went to Eton and Balliol, and settled in California in the late 1930s [S1]. Keratitis at Eton left him partially blind [S1].

## Contribution and impact

Crome Yellow is 1921. An untitled book in 1916 may be earlier. Island is 1962 [S1]. The coarse band is 20c_early.

## Childhood and education

The scientific family and the blindness are the article's account [S1]. They do not set the code.

## Adult working worldview

The essay is a minimum hypothesis for people who are not members of an organized church [S2]. The Ground is the unmanifested principle of all manifestations, transcendent and immanent at once [S2]. That is A 2. In The Perennial Philosophy he says Providence usually appears to work by wholly natural means, and that very exceptionally a direct divine act appears miraculous [S4]. Chapter 23 says the exponents of that philosophy are convinced that miracles do happen [S4]. B is 2 at 0.5. He would plot faded.

## Heritage (context only)

The English family is the article's account [S1]. It does not set the code.

## Timing

The span used is 1921 to 1962, at 0.5. He was 27 in 1921 if that year holds [S1]. The 1945 book is inside the span. B at 3 is the LIO-type view, at 0.5.

## Lane B notes (labeled belief model)

The novels are not a formal system [S1]. The Ground is in the manifestations as well as beyond them [S2]. A is 2, so this is not a mid-basin case. Belief, not a finding.

## Open questions

The magazine issue. A printed edition of The Perennial Philosophy. Brave New World was not opened.

## Research log

- 2026-12-12: Read the Britannica article body, skipping the Top Questions, and the reprint of The Minimum Working Hypothesis. Did not open the Vedanta and the West issue, the novel, or The Perennial Philosophy.
- 2026-12-26: Read the Huxley Archive page of The Perennial Philosophy. The Providence sentence was used for B. The printed edition was not compared.
- 2026-12-31: Read chapter 23 of the Huxley Archive PDF. It says miracles do happen. B moves from 3 to 2, still at 0.5, with 3 as the alternative. He would plot faded.
