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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from Peyre's Britannica article. The god and determinism sentences from the 1915 English of The Elementary Forms of the Religious Life, Gutenberg. primary_system ATHE at 0.7. A 4 at 0.7 (alt 3). B 4 at 0.7 (alt 3). E 4 at 0.5 (alt 3). C and D below the bar or unknown. mid_basin false at 0.7. Would plot, dark and hollow. Draft, not reviewed."}

identity:
  id: durkheim-emile
  display_name: "Emile Durkheim"
  roster:
    canonical_name: "Emile Durkheim"
    rank: 285
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: sociology
    field_bucket: "social science"
  full_name: {value: "Émile Durkheim", certainty: 0.7, cites: [{source: S2, locator: "title"}], how_known: "Peyre's Britannica article uses the accent. The roster line does not."}
  native_name: {value: UNKNOWN, how_known: "The article gives the French name Émile Durkheim. A different form was not printed."}
  aliases: []

basics:
  birth:
    date: {value: "1858-04-15", certainty: 0.7, cites: [{source: S2, locator: "April 15, 1858"}], how_known: "Peyre's article. One narrative."}
    place: {value: "Épinal", modern_name: "Épinal, France", polity_then: "France", certainty: 0.7, cites: [{source: S2, locator: "Épinal, France"}], how_known: "The article. The polity name beyond France is not given there."}
  death:
    date: {value: "1917-11-15", certainty: 0.7, cites: [{source: S2, locator: "November 15, 1917"}], how_known: "Peyre's article. One narrative."}
    place: {value: "Paris", modern_name: "Paris, France", polity_then: "France", certainty: 0.7, cites: [{source: S2, locator: "Paris"}], how_known: "The article."}
  first_lasting_contribution_year: {value: 1893, certainty: 0.7, cites: [{source: S2, locator: "De la division du travail social (1893)"}], how_known: "Peyre dates the doctoral thesis 1893. That is the earliest lasting work in the paragraphs used. The Rules of Sociological Method was not dated from those paragraphs."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1893"}], how_known: "1893 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "France"}], how_known: "France is Western Europe in regions.csv."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "Bordeaux; Paris"}], how_known: "Bordeaux from 1887 and Paris from 1902. Both in France."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "he"}], how_known: "The article."}
  languages_of_work: {value: [French], certainty: 0.7, cites: [{source: S1, locator: "translated from the French"}, {source: S2, locator: "De la division du travail social"}], how_known: "The thesis title is French. The Elementary Forms volume read is Swain's English of a French book."}
  occupations: {value: ["professor", "sociologist"], certainty: 0.7, cites: [{source: S2, locator: "Bordeaux"}], how_known: "Lecturer at Bordeaux in 1887, then professor, teaching social philosophy until 1902, then the University of Paris. Peyre calls him a founder of the French school of sociology."}

contribution:
  primary_domain: sociology
  era_bucket: 20c_early
  fields: {value: ["sociology", "sociology of religion", "social facts"], certainty: 0.7, cites: [{source: S2, locator: "1893; 1897"}, {source: S1, locator: "1915"}], how_known: "The window is the 1893 thesis through the 1915 English of Elementary Forms, the latest book dated in the pages read. 1893-1899 is 7 years. 1900-1915 is 16 years. 20c_early has more years. The French date of Elementary Forms was not taken from the article's question box."}
  lasting_original_contributions:
    - {value: "De la division du travail social, the thesis on the division of labour, mechanical solidarity, and organic solidarity", year: 1893, kind: theory, lasting: "An empirical theory of how social solidarity changes with the division of labour. Society, in his later book, is part of nature, so this is a theory of a natural system (P30).", certainty: 0.7, cites: [{source: S2, locator: "1893"}], how_known: "Peyre. The thesis was not opened."}
    - {value: "Le Suicide, suicide rates explained by social integration", year: 1897, kind: theory, lasting: "Peyre: the individual decision is explained through social forces, and suicide is less frequent where the person is integrated into a society.", certainty: 0.7, cites: [{source: S2, locator: "1897"}], how_known: "Peyre. The book was not opened."}
    - {value: "The Elementary Forms of the Religious Life, the sacred as social", year: 1915, kind: theory, lasting: "The god of the clan is the clan, and the god is a figurative expression of society. The year is the English edition that was read. The French year may be earlier.", certainty: 0.7, cites: [{source: S1, locator: "1915"}], how_known: "The Gutenberg text of Swain's translation. First published 1915 on that title page."}
  evidence_of_impact:
    - {value: "Peyre calls him a founding figure of social science and the creator, in France, of sociology as an academic discipline", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S2, locator: "founding figures"}], how_known: "Peyre's article."}
  major_works:
    - {value: "De la division du travail social", year: 1893, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1893"}], how_known: "Peyre. Not read."}
    - {value: "Le Suicide", year: 1897, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1897"}], how_known: "Peyre. Not read."}
    - {value: "The Elementary Forms of the Religious Life", year: 1915, kind: book, certainty: 0.7, cites: [{source: S1, locator: "title page"}], how_known: "Swain's translation. The sentences below were read in the Gutenberg HTML."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The thesis, Suicide, and Elementary Forms are lasting original work in sociology.", certainty: 0.7, cites: [{source: S2, locator: "1893"}], how_known: "Peyre, plus the book that was read."}

childhood:
  family_religion: {value: "Born into a Jewish family. It was taken for granted that he would become a rabbi, like his father.", certainty: 0.7, cites: [{source: S2, locator: "Jewish family"}], how_known: "Peyre. Not the adult code."}
  family_religious_practice: {value: "The family expected the rabbinate. Peyre does not describe services or a school.", certainty: 0.7, cites: [{source: S2, locator: "rabbi"}], how_known: "Peyre."}
  parents_and_household:
    - {value: "His father was a rabbi. The father died before Durkheim was 20.", certainty: 0.7, cites: [{source: S2, locator: "his father"}], how_known: "Peyre. The father's name is not in the paragraphs used."}
  household_circumstances: {value: "A Jewish family of very modest means in Épinal.", certainty: 0.7, cites: [{source: S2, locator: "modest means"}], how_known: "Peyre."}
  schooling:
    - {value: "Lycée Louis-le-Grand, then the École Normale Supérieure, which he entered in 1879. Agrégation in 1882.", stage: university, certainty: 0.7, cites: [{source: S2, locator: "École Normale"}], how_known: "Peyre. The baccalaureates are in the article's question box and were not used."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated for the years before 18."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [French], certainty: 0.5, cites: [{source: S2, locator: "Épinal"}], how_known: "The childhood is in France. He does not name the home language. French is the inference from the place, so the certainty stays at 0.5."}
  notable_events:
    - {value: "Peyre says the religious faith had vanished by the time he entered the École Normale, and that the thought had become secular", certainty: 0.7, cites: [{source: S2, locator: "faith had vanished"}], how_known: "Peyre's report, not a sentence of Durkheim's. It is before the 1893 span. The adult code is the book."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1893-1915", certainty: 0.7, cites: [{source: S2, locator: "1893"}, {source: S1, locator: "1915"}], how_known: "From the thesis to the English edition that was read. He died in 1917. A French date earlier than 1915 for the same book was not used."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "The god of the clan is the clan itself, and a god is only a figurative expression of the society. Society is part of nature. The principle of determinism is, he says, solidly established in the physical and natural sciences.", certainty: 0.7, cites: [{source: S1, locator: "Pg 206; Pg 27"}], how_known: "Elementary Forms, Swain's English."}
  primary_system: {value: ATHE, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "Pg 206"}], how_known: "Positive naturalism (ATHE), not PANT. He identifies the clan's god with the clan, a part of nature, and calls the god a figurative expression of society. He does not identify God with Nature as a whole, so the two-part PANT test fails. The Gutenberg copy caps the certainty at 0.7.", alternatives: [{value: BELOW_THRESHOLD, note: "If the clan sentence is only a theory of totemism and not his account of what a god is, the code is below the bar. The later sentence, that the god is only a figurative expression of the society, is why the value stays ATHE.", cites: [{source: S1, locator: "Pg 226"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "For: the god is the clan, and only a figure of society, and society is part of nature. That is naturalism, not a transcendent person."}
    - {code: PANT, reason: "Against: PANT needs God identified with Nature as a whole. The god here is the clan, and society is one realm of nature, its highest representation, not the whole."}
    - {code: JUDA, reason: "Against: the family was Jewish and expected a rabbi. The book does not confess Judaism. Peyre says the faith had vanished before the span. That report is not the code."}
  lio_axes:
    A_locus: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "Pg 206"}, {source: S1, locator: "Pg 226"}], how_known: "The god of the clan is nothing else than the clan itself, and the god is only a figurative expression of the society. No transcendent person remains. Alternative 3 if a figure of the clan is immanent in the group without being identical with it.", alternatives: [{value: 3, note: "Personified and represented, and a figurative expression, can be read as a sacred character in the group rather than identity. The group is also not the whole world.", cites: [{source: S1, locator: "Pg 206"}]}], rationale: "LIO pole: the god and the society are one, and society is part of nature. Not a person outside the world."}
    B_cause: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "Pg 27"}], how_known: "Scored on his account of nature (P6). He is a scientist: the thesis and Suicide are empirical theories of social facts, and he says society is part of nature (P30). He says men came to know the immutability and the inflexibility of the order of things, and that determinism is solidly established in the physical and natural sciences. He treats a legislator's creation out of nothing as the social twin of a divine miracle, and as antiquated. No limited exception is stated for physical nature. Alternative 3 if the paragraph is only a history of the sciences' postulate.", alternatives: [{value: 3, note: "He also calls universal determinism the postulate on which the positive sciences repose. If that is their postulate and not his claim that no exception occurs, B is 3.", cites: [{source: S1, locator: "Pg 27"}]}], rationale: "LIO pole: an immutable, inflexible order, with determinism established in physical nature. The old view, that contingent wills could modify that order arbitrarily, is what he says men held before they knew the immutability."}
    C_ledger: {value: UNKNOWN, how_known: "The pages read do not say whether persons are rewarded or punished, or whether consequences are impersonal. Asceticism in the book is society's demand, and that was not scored as a ledger."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "He says religious recipes for acting on things are generally ineffective, and that determinism is established in the sciences. He also says religious forces are human moral forces. He does not say whether a religious tradition keeps a domain of its own. Not scored."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "Pg 18"}], how_known: "Scored on the world's order (P7). Fundamental relations between things cannot be essentially dissimilar in the different realms, and society is a natural realm. He does not name stars, insects, and humans. Certainty stays at 0.5 because the sentence is about realms. Alternative 3 if 'less pronounced forms' is a real difference of rule.", alternatives: [{value: 3, note: "He says the relations are found elsewhere in less pronounced forms. If that is not the same rule, E is 3.", cites: [{source: S1, locator: "Pg 18"}]}], rationale: "LIO lean: the same fundamental relations hold in the social realm and in the others, because nature cannot differ from itself in what is most essential. No hidden in-group exception is stated. Salvation is not on this axis."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S1, locator: "Pg 206"}], how_known: "False because A is 4, and the named alternative is 3, so A is at least 3 on either reading (P10). B is not needed for this branch.", rationale: "Not a mid-basin theist. The god is the clan, not a transcendent person."}
  statements:
    - text: "The god of the clan, the totemic principle, can therefore be nothing else than the clan itself, personified and represented to the imagination under the visible form of the animal or vegetable which serves as totem."
      cites: [{source: S1, locator: "Pg 206"}]
      date: "1915"
      context: "Elementary Forms, Book II, the totem as the emblem of the clan. The Gutenberg mark Pg 206 precedes the sentence."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
    - text: "since the god is only a figurative expression of the society."
      cites: [{source: S1, locator: "Pg 226"}]
      date: "1915"
      context: "The same book, on what the cult does to the bond with society. The Gutenberg mark Pg 226 precedes the sentence."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
    - text: "So long as men did not know the immutability and the inflexibility of the order of things, and so long as they saw there the work of contingent wills, they found it natural that either these wills or others could modify them arbitrarily."
      cites: [{source: S1, locator: "Pg 27"}]
      date: "1915"
      context: "Book I, chapter I, why the modern idea of the supernatural is late. The Gutenberg mark Pg 27 precedes the sentence."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
    - text: "If the principle of determinism is solidly established to-day in the physical and natural sciences, it is only a century ago that it was first introduced into the social sciences, and its authority there is still contested."
      cites: [{source: S1, locator: "Pg 27"}]
      date: "1915"
      context: "The same chapter. He goes on to say that veritable miracles are still believed possible in social affairs, and that a legislator creating an institution out of nothing is the twin of a divine will creating the world out of nothing."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
    - text: "even if society is a specific reality it is not an empire within an empire; it is a part of nature, and indeed its highest representation. The social realm is a natural realm which differs from the others only by a greater complexity."
      cites: [{source: S1, locator: "Pg 18"}]
      date: "1915"
      context: "Introduction. The next sentences say nature cannot differ radically from itself, and that the fundamental relations between things cannot be essentially dissimilar in the different realms. The Gutenberg mark Pg 18 precedes the sentence."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-12
      note: "Swain's English. The French was not opened."
  changes_over_life: []
  coder_notes: "Coder's call: ATHE, not PANT, because the god is the clan, not Nature as a whole. Coder's call: A 4, with 3 named, because 'nothing else than the clan' is identity and 'figurative expression' can be read as short of identity. Coder's call: B 4. The immutability sentence is his account of the order of things, not only a history, and the alternative 3 is named because he also calls determinism a postulate. Coder's call: the 1915 English date ends the span. The French year was not taken from Britannica's question box. Earlier books were not read for these axes, so the first-evidence year stays at 0.5. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Peyre says a Jewish family. No further ethnic label in the paragraphs used."}
  religious_heritage_by_birth: {value: "A Jewish family. The father was a rabbi, and the rabbinate was expected.", certainty: 0.7, cites: [{source: S2, locator: "Jewish family"}], how_known: "Peyre. Not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated. The expected rabbinate is not a text."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1893-1915", certainty: 0.7, cites: [{source: S2, locator: "1893"}, {source: S1, locator: "1915"}], how_known: "See working_years. Death is 1917."}
  age_at_first_lasting_contribution: {value: 35, certainty: 0.7, cites: [{source: S2, locator: "1858; 1893"}], how_known: "1893 minus 1858 (P30)."}
  first_evidence_of_lio_type_views: {value: "1915: Elementary Forms, the god-of-the-clan sentence and the determinism chapter, in the English that was read (age 57)", certainty: 0.5, cites: [{source: S1, locator: "Pg 206; Pg 27"}], how_known: "A 4 and B 4 are LIO-type scores. The thesis and Suicide were not read. The year might be earlier. The French edition was not opened."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1915 is the end of the span 1893-1915.", certainty: 0.7, cites: [{source: S1, locator: "1915"}], how_known: "The edition date and the span."}
  worldview_during_major_work: {value: "The Elementary Forms sentences are at the end of the span. The earlier books were not read for God or for the order of nature.", certainty: 0.5, cites: [{source: S1, locator: "1915"}], how_known: "Earlier works not read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The books are theories of social types and laws. They are prose.", certainty: 0.5, cites: [{source: S2, locator: "types and laws"}], how_known: "Peyre says facts had no meaning for him unless grouped into types and laws. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S2, locator: "1893"}], how_known: "The thesis is the adult work. Childhood geometry is not stated."}
  circle_present: {value: "no", rationale: "The god is the clan, a part of nature, not Nature as a whole.", certainty: 0.7, cites: [{source: S1, locator: "Pg 206"}], how_known: "The book. Lane B only."}
  reading: "Lane B, as belief, not a finding. A god who is only the society, and an immutable order in physical nature, is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The family's Judaism is heritage, not the score."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "Elementary Forms: the god of the clan is the clan itself, and the god is only a figurative expression of society."
    cites: [{source: S1, locator: "Pg 206"}]
  conformity_pressure:
    level: unknown
    evidence: "Peyre says the family expected him to become a rabbi. No sanction for the published stance is described in the pages read."
  practice_gap:
    gap: aligned
    evidence: "The book treats gods as expressions of society. No adult rite of his own is described in the pages read."
    cites: [{source: S1, locator: "Pg 226"}]

institutions: []
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 285"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The sentences are Swain's 1915 English on Gutenberg, not the French and not the printing in hand."
    - "The French year of Elementary Forms was not taken from Britannica's question box. The span ends at 1915, the edition that was read."
    - "The Division of Labour and Suicide were not opened."
    - "Birth and death are Peyre's article alone."
  open_questions:
    - "The French text, if Swain's wording is stronger than Durkheim's."
    - "A sentence in the 1893 thesis or in Suicide that states the order of nature would move the first-evidence year earlier."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Émile Durkheim"
    citation: "Durkheim, Émile. The Elementary Forms of the Religious Life. Translated by Joseph Ward Swain. London: George Allen and Unwin, 1915. Gutenberg HTML: https://www.gutenberg.org/files/41360/41360-h/41360-h.htm"
    url: "https://www.gutenberg.org/files/41360/41360-h/41360-h.htm"
    accessed: 2026-12-12
    reliability_note: "A web transcription of Swain's translation, not the 1915 printing and not the French. The sentences used were read there. Capped as a web copy."
    source_quality: "unofficial web copy"
    used_for: [contribution, worldview, timing, lane_b, religion_conformity]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Henri M. Peyre"
    citation: "Peyre, Henri M. 'Émile Durkheim.' Encyclopaedia Britannica. https://www.britannica.com/biography/Emile-Durkheim"
    url: "https://www.britannica.com/biography/Emile-Durkheim"
    accessed: 2026-12-12
    reliability_note: "A signed biographical article. The question boxes on the page were not used for dates of books. One narrative, so life dates stay at 0.7."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, review]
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
---

# Emile Durkheim

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Émile Durkheim was born in Épinal on 15 April 1858 and died in Paris on 15 November 1917 [S2]. The doctoral thesis on the division of labour is 1893, and Suicide is 1897 [S2]. In The Elementary Forms of the Religious Life, read in Swain's 1915 English, the god of the clan is the clan itself, and determinism is solidly established in the physical and natural sciences [S1]. primary_system ATHE at 0.7. A 4 at 0.7. B 4 at 0.7. He would plot, dark and hollow. The chart image was not redrawn.

## Life and work

Peyre: a Jewish family of modest means, a father who was a rabbi, Bordeaux from 1887, Paris from 1902 [S2]. The faith, Peyre says, had vanished by the École Normale. That report is not the code. The code is the book.

## Contribution and impact

The earliest dated lasting work in the paragraphs used is the 1893 thesis [S2]. The latest book dated from a page that was read is the 1915 English of Elementary Forms [S1]. The coarse band is 20c_early. The thesis and Suicide were not opened.

## Childhood and education

The family expected the rabbinate [S2]. That is heritage. It does not set the adult score.

## Adult working worldview

The god and the society are one, in the totem chapter, and a god is only a figurative expression of society [S1]. Society is part of nature [S1]. He writes of the immutability and inflexibility of the order of things, and of determinism as solidly established in the physical and natural sciences [S1]. He does not leave a stated exception in that order. The wording is Swain's. The French was not opened.

## Heritage (context only)

The Jewish family is Peyre's report [S2]. It does not set the code.

## Timing

The span used is 1893 to 1915. He was 35 in 1893 [S2]. The Elementary Forms sentences are at the end of that span. The earlier books were not read for these axes.

## Lane B notes (labeled belief model)

The god is the clan, not Nature as a whole [S1]. Belief, not a finding.

## Open questions

Swain's English against the French. A sentence in the 1893 thesis or in Suicide would move the first year.

## Research log

- 2026-12-12: Read the Gutenberg HTML of Swain's Elementary Forms at the introduction (society as part of nature), Book I chapter I (determinism), the totem chapter (the god is the clan), and the cult passage (figurative expression). Read Peyre's Britannica article for the life and the 1893 and 1897 books. Did not use the article's question boxes for book years. Did not open the French, the thesis, or Suicide.
---
