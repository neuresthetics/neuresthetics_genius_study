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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read The Quest of the Historical Jesus in the Gutenberg Montgomery text. His own closing on miracle says the problem is not solved, the narratives keep a question mark, and the exclusion of miracle is a principle of historical criticism. That is a rule for the historian, not a statement that events have exceptions or have none. The earlier miracle sentence remains Paulus. B stays unknown. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Nobel biographical note and the Nobel facts page. Civilization and Ethics says he lives his life in God, a divine personality he does not know as such in the world, and experiences as a Will within himself. A 2 at 0.5. B stays unknown: the miracle sentences in The Quest of the Historical Jesus are his report of Paulus. Would not plot. Draft, not reviewed."}

identity:
  id: schweitzer-albert
  display_name: "Albert Schweitzer"
  roster:
    canonical_name: "Albert Schweitzer"
    rank: 439
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: medicine-humanitarianism
    field_bucket: medicine
  full_name: {value: "Albert Schweitzer", certainty: 1.0, cites: [{source: S1, locator: "Albert Schweitzer"}, {source: S2, locator: "Albert Schweitzer"}], how_known: "The Nobel biographical note and the facts page."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1875-01-14", certainty: 1.0, cites: [{source: S1, locator: "January 14, 1875"}, {source: S2, locator: "14 January 1875"}], how_known: "The Nobel note and the facts page."}
    place: {value: "Kaysersberg", modern_name: "Kaysersberg, France", polity_then: "German Empire", certainty: 0.7, cites: [{source: S2, locator: "Kaysersberg, Germany (now France)"}], how_known: "The Nobel facts page. One source."}
  death:
    date: {value: "1965-09-04", certainty: 1.0, cites: [{source: S1, locator: "September 4, 1965"}, {source: S2, locator: "4 September 1965"}], how_known: "The Nobel note and the facts page."}
    place: {value: "Lambaréné", certainty: 1.0, cites: [{source: S1, locator: "buried at Lambaréné"}, {source: S2, locator: "Lambaréné, Gabon"}], how_known: "The Nobel note says he died and was buried at Lambaréné. The facts page names Gabon."}
  first_lasting_contribution_year: {value: 1906, certainty: 0.7, cites: [{source: S1, locator: "1906"}], how_known: "The Nobel note dates The Quest of the Historical Jesus to 1906. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1906"}], how_known: "1906 is in this bucket (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "now France"}], how_known: "France and Germany are both Western Europe."}
  region_of_work: {value: "Sub-Saharan Africa", certainty: 0.7, cites: [{source: S1, locator: "Lambaréné"}, {source: S2, locator: "Gabon"}], how_known: "The hospital is at Lambaréné. Gabon is Sub-Saharan Africa. He also worked in Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The Nobel note uses he."}
  languages_of_work: {value: [French, German], certainty: 0.7, cites: [{source: S1, locator: "1905 in French"}, {source: S1, locator: "German in 1908"}], how_known: "The Nobel note names the French and German Bach books."}
  occupations: {value: ["physician", "theologian", "musician"], certainty: 0.7, cites: [{source: S1, locator: "doctor and surgeon"}], how_known: "The Nobel note."}

contribution:
  primary_domain: medicine
  era_bucket: 20c_early
  fields: {value: ["mission medicine", "theology", "music"], certainty: 0.7, cites: [{source: S1, locator: "hospital at Lambaréné"}, {source: S1, locator: "Quest of the Historical Jesus"}], how_known: "The hospital and the Quest. The coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "The Quest of the Historical Jesus", year: 1906, kind: work, lasting: "The Nobel note says much of his fame as a theological scholar rests on this book.", certainty: 0.7, cites: [{source: S1, locator: "1906"}], how_known: "The Nobel note."}
    - {value: "The hospital at Lambaréné", year: 1913, kind: institution, lasting: "The Nobel note says that by the early 1960s it could take care of over 500 patients.", certainty: 0.7, cites: [{source: S1, locator: "1913"}], how_known: "The Nobel note."}
    - {value: "Civilization and Ethics", year: 1923, kind: work, lasting: "The Nobel bibliography lists the German edition of 1923. The reverence-for-life ethic is stated there.", certainty: 0.7, cites: [{source: S1, locator: "Civilization and Ethics"}], how_known: "The Nobel bibliography. The English translation is 1929."}
  evidence_of_impact:
    - {value: "Nobel Peace Prize, 1952, given in 1953", kind: "honours in lifetime", certainty: 1.0, cites: [{source: S1, locator: "Nobel Peace Prize"}, {source: S2, locator: "1952"}], how_known: "Two Nobel pages."}
  major_works:
    - {value: "The Quest of the Historical Jesus", year: 1906, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1906"}], how_known: "The Nobel note."}
    - {value: "Civilization and Ethics", year: 1923, kind: book, certainty: 0.7, cites: [{source: S1, locator: "Civilization and Ethics"}], how_known: "The Nobel bibliography."}
  honours:
    - {value: "Nobel Peace Prize", year: 1952, certainty: 1.0, cites: [{source: S1, locator: "1952"}, {source: S2, locator: "1952"}], how_known: "Two Nobel pages. The note says it was given on 10 December 1953."}
  definition_fit: {value: "clearly meets", rationale: "The Quest and the Lambaréné hospital are lasting original work. The Nobel award marks the later recognition.", certainty: 0.7, cites: [{source: S1, locator: "fame as a theological scholar"}], how_known: "The Nobel note."}

childhood:
  family_religion: {value: "The Nobel note says his father and maternal grandfather were ministers.", certainty: 0.7, cites: [{source: S1, locator: "ministers"}], how_known: "The Nobel note. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "The note names the ministers and does not describe the practice."}
  parents_and_household:
    - {value: "An Alsatian family devoted to religion, music, and education.", certainty: 0.7, cites: [{source: S1, locator: "Alsatian family"}], how_known: "The Nobel note."}
  household_circumstances: {value: UNKNOWN, how_known: "The note does not describe the household further."}
  schooling:
    - {value: "University of Strasbourg, theological studies from 1893; doctorate in philosophy, 1899; licentiate in theology, 1900.", stage: university, years: "1893-1900", certainty: 0.7, cites: [{source: S1, locator: "1893"}], how_known: "The Nobel note."}
    - {value: "University of Strasbourg, medicine from 1905; M.D., 1913.", stage: university, years: "1905-1913", certainty: 0.7, cites: [{source: S1, locator: "1905"}, {source: S1, locator: "1913"}], how_known: "The Nobel note."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "He first performed in his father's church at nine.", certainty: 0.7, cites: [{source: S1, locator: "nine"}], how_known: "The Nobel note."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1906-1923", certainty: 0.7, cites: [{source: S1, locator: "1906"}, {source: S1, locator: "1923"}], how_known: "From The Quest of the Historical Jesus to Civilization and Ethics."}
  nominal_affiliations:
    - {value: "Preacher at St. Nicholas Church in Strasbourg from 1899, and later pastor of a congregation at Lambaréné.", certainty: 0.7, cites: [{source: S1, locator: "St. Nicholas"}, {source: S1, locator: "pastor of a congregation"}], how_known: "The Nobel note. Membership is not the code."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The pages read do not state a science-and-religion relation in his voice. The Quest passage on miracles is his report of Paulus."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.5, cites: [{source: S3, locator: "I live my life in God"}, {source: S1, locator: "pastor of a congregation"}], how_known: "Civilization and Ethics says he lives his life in God. The Nobel note says he was pastor of a congregation. Certainty 0.5 because the God sentence is a mystical will, not a creed. Alternative BELOW_THRESHOLD if the sentence is not a Christian confession.", alternatives: [{value: BELOW_THRESHOLD, note: "If living in God as a mysterious Will is not a Christian confession, the code stays below the bar.", cites: [{source: S3, locator: "mysterious Will within myself"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "He was a pastor, and Civilization and Ethics says he lives his life in God. Held at 0.5 because the sentence does not confess a creed."}
    - {code: PANT, reason: "Against: he says he does not know the divine personality as such in the world. The Spinoza sentence in the Quest is his report of another writer."}
    - {code: CLASS_THEISM, reason: "Against: he does not argue to God from the world by reason in the sentence read."}
  lio_axes:
    A_locus: {value: 2, basis: written_profession, certainty: 0.5, support: single, cites: [{source: S3, locator: "I live my life in God"}], how_known: "Civilization and Ethics, read in a Gutenberg copy of the English translation. He says he lives his life in God, a divine personality he does not know as such in the world, and experiences as a mysterious Will within himself. That is neither a God placed outside the world nor a God identified with the world. Certainty 0.5 because one translation, and because the sentence can be read as immanent. Alternative 3 if the Will within is the immanent pole. Alternative 1 if the divine personality is a transcendent person.", alternatives: [{value: 3, note: "If the Will within, and the infinite Will manifested in the universe, is the immanent pole, A is 3. He also says he does not know the personality as such in the world.", cites: [{source: S3, locator: "manifested in the universe"}]}, {value: 1, note: "If the divine personality is a person distinct from the world, A is 1. He says he does not know that personality as such in the world.", cites: [{source: S3, locator: "divine personality"}]}], rationale: "Mixed. A divine personality, not known as such in the world, and a Will experienced within himself. Not A 0. Not A 4."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist under P30: the listed lasting work is a theological history, a hospital, and a book of ethics, not a theory of natural systems. The Quest sentence that Biblical miracles are events whose secondary causes the witnesses did not know is his report of Paulus, not his own account (P42). The same book, in his own closing, says the problem of miracle is not solved, the narratives keep a question mark, and the exclusion of miracle from the historian's view is a principle of criticism (S6). That governs historical method. It does not say whether physical events have exceptions. Civilization and Ethics uses 'miracle' for the power of reverence for life, not for a break in nature. B stays unknown."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored."}
    D_authority: {value: UNKNOWN, how_known: "The pages read do not rank revelation against observation."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: UNKNOWN, how_known: "B is unknown. The test needs B (P4, P19).", note: "He would not plot."}
  statements:
    - text: "I live my life in God, in the mysterious divine personality which I do not know as such in the world, but only experience as a mysterious Will within myself."
      cites: [{source: S3, locator: "I live my life in God"}]
      date: "1923"
      context: "Civilization and Ethics, the preface or opening argument on reverence for life. English translation by Naish. Gutenberg."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Gutenberg eBook 76061. The printed page was not compared. One Gutenberg TODO: map this locator to a printed edition."
    - text: "Since that which is produced by the laws of nature is really produced by God, the Biblical miracles consist merely in the fact that eye-witnesses report events of which they did not know the secondary causes."
      cites: [{source: S4, locator: "secondary causes"}]
      date: "1906"
      context: "The Quest of the Historical Jesus, in the account of Paulus's Life of Jesus. Schweitzer is reporting Paulus. The next sentences continue the report."
      axes: []
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Not scored. The sentence is Paulus as reported by Schweitzer (P42)."
    - text: "That does not mean that the problem of miracle is solved. From the historical point of view it is really impossible to solve it, since we are not able to reconstruct the process by which a series of miracle stories arose, or a series of historical occurrences were transformed into miracle stories, and these narratives must simply be left with a question mark standing against them. What has been gained is only that the exclusion of miracle from our view of history has been universally recognised as a principle of criticism, so that miracle no longer concerns the historian either positively or negatively."
      cites: [{source: S6, locator: "problem of miracle is solved"}]
      date: "1906"
      context: "The Quest of the Historical Jesus, his own closing on the Strauss controversy. Montgomery translation, Gutenberg."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Not scored for B. The sentence is about historical criticism, and it leaves the narratives with a question mark. Gutenberg TODO: map the locator to a printed edition."
  changes_over_life: []
  coder_notes: "Coder's call: A is 2 at 0.5 from the Civilization sentence. B stays unknown: the Paulus sentence is a report, and his own Quest closing is a rule for historians. He would not plot. Gutenberg locator TODO."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Alsatian family.", certainty: 0.7, cites: [{source: S1, locator: "Alsatian family"}], how_known: "The Nobel note. Context only."}
  religious_heritage_by_birth: {value: "Father and maternal grandfather were ministers.", certainty: 0.7, cites: [{source: S1, locator: "ministers"}], how_known: "The Nobel note. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1906-1923", certainty: 0.7, cites: [{source: S1, locator: "1906"}, {source: S1, locator: "1923"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 31, certainty: 0.7, cites: [{source: S1, locator: "1875"}, {source: S1, locator: "1906"}], how_known: "1906 minus 1875 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 2. B is unknown. No axis at 3 or 4."}
  lio_views_relative_to_major_work: {value: "during major work", certainty: 0.5, cites: [{source: S3, locator: "I live my life in God"}], how_known: "Civilization and Ethics is 1923, the end of the span used."}
  worldview_during_major_work: {value: "The Civilization sentence is inside the span. The Quest report of Paulus is not his account.", certainty: 0.5, cites: [{source: S3, locator: "I live my life in God"}], how_known: "The Gutenberg copy."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is theology, a hospital, and an ethic, not a formal system.", certainty: 0.7, cites: [{source: S1, locator: "Quest of the Historical Jesus"}], how_known: "The Nobel note. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "University of Strasbourg"}], how_known: "Lane B only."}
  circle_present: {value: "no", rationale: "He does not identify God with the world. He says he does not know the divine personality as such in the world.", certainty: 0.5, cites: [{source: S3, locator: "not know as such in the world"}], how_known: "Civilization and Ethics. Lane B only."}
  reading: "Lane B, as belief, not a finding. A Will within is not the labeled circle."
  notes: "The book is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_other
    detail: "The Nobel note says he preached at St. Nicholas Church in Strasbourg and was later pastor of a congregation at Lambaréné. The denomination is not named on that page."
    cites: [{source: S1, locator: "St. Nicholas"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his setting."
  practice_gap:
    gap: unknown
    evidence: "The Civilization sentence lives in God. It does not by itself show a match or a contradiction with the pastorate."

institutions:
  - {value: "Hospital at Lambaréné", role: founder and physician, years: "from 1913", kind: other, certainty: 0.7, cites: [{source: S1, locator: "1913"}], how_known: "The Nobel note."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv rank 439"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Civilization and Ethics was read in a Gutenberg copy. One TODO: map the locator to a printed edition."
    - "The Quest miracle sentence is Paulus, reported by Schweitzer."
  open_questions:
    - "A sentence of his own on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: "institutional page"
    author: "NobelPrize.org"
    citation: "Albert Schweitzer – Biographical. NobelPrize.org. Born 14 January 1875. Died 4 September 1965. The Quest of the Historical Jesus, 1906. Hospital at Lambaréné, 1913. Civilization and Ethics. https://www.nobelprize.org/prizes/peace/1952/schweitzer/biographical/"
    url: "https://www.nobelprize.org/prizes/peace/1952/schweitzer/biographical/"
    accessed: 2026-12-26
    reliability_note: "The Nobel biographical note, written for the award."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, religion_conformity]
  - id: S2
    type: tertiary
    kind: "institutional page"
    author: "NobelPrize.org"
    citation: "Albert Schweitzer – Facts. NobelPrize.org. Born 14 January 1875, Kaysersberg, Germany (now France). Died 4 September 1965, Lambaréné, Gabon. https://www.nobelprize.org/prizes/peace/1952/schweitzer/facts/"
    url: "https://www.nobelprize.org/prizes/peace/1952/schweitzer/facts/"
    accessed: 2026-12-26
    reliability_note: "The Nobel facts page."
    source_quality: "reference entry"
    used_for: [basics]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Albert Schweitzer, translated by C. T. Campion or John Naish"
    year: 1923
    citation: "Schweitzer, Albert. Civilization and Ethics. German edition 1923. English translation. Project Gutenberg eBook 76061. 'I live my life in God, in the mysterious divine personality which I do not know as such in the world, but only experience as a mysterious Will within myself.' https://www.gutenberg.org/files/76061/76061-h/76061-h.htm"
    url: "https://www.gutenberg.org/files/76061/76061-h/76061-h.htm"
    accessed: 2026-12-26
    reliability_note: "Gutenberg copy of the English translation. The printed page was not compared. TODO: map the locator to a printed edition."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "Albert Schweitzer, translated by W. Montgomery"
    year: 1910
    citation: "Schweitzer, Albert. The Quest of the Historical Jesus. English edition 1910. Lectern scan of page 85, the report of Paulus on miracles and the laws of nature. https://lectern.restorationcommons.org/d/schweitzer/quest-of-the-historical-jesus/r1/p85"
    url: "https://lectern.restorationcommons.org/d/schweitzer/quest-of-the-historical-jesus/r1/p85"
    accessed: 2026-12-26
    reliability_note: "A scan page of the Montgomery translation. Used only to show that the miracle sentence is the report of Paulus."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S5
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S6
    type: primary
    kind: "published work by the subject"
    author: "Albert Schweitzer, translated by W. Montgomery"
    year: 1910
    citation: "Schweitzer, Albert. The Quest of the Historical Jesus. English edition 1910, translated by W. Montgomery. Project Gutenberg eBook 45422. His closing on the Strauss controversy: the problem of miracle is not solved, and the exclusion of miracle is a principle of criticism. https://www.gutenberg.org/files/45422/45422-h/45422-h.html"
    url: "https://www.gutenberg.org/files/45422/45422-h/45422-h.html"
    accessed: 2026-12-31
    reliability_note: "Gutenberg copy of the Montgomery translation. The printed page was not compared. TODO: map the locator to a printed edition."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Albert Schweitzer

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Albert Schweitzer was born on 14 January 1875 and died on 4 September 1965 at Lambaréné [S1] [S2]. He wrote The Quest of the Historical Jesus and founded the hospital at Lambaréné [S1]. In Civilization and Ethics he says he lives his life in God, a divine personality he does not know as such in the world [S3]. A is 2 at 0.5. B stays unknown. He would not plot. The chart image was not redrawn.

## Life and work

Strasbourg, then Lambaréné [S1]. He died at Lambaréné [S2].

## Contribution and impact

The span used is 1906 to 1923. The coarse band is 20c_early.

## Childhood and education

A family of ministers and organists [S1]. Strasbourg for theology and medicine [S1].

## Adult working worldview

He lives his life in God, experienced as a Will within himself [S3]. A is 2 at 0.5. The miracle sentence in the Quest is his report of Paulus [S4]. His own closing says the problem of miracle is not solved and that historians exclude miracle as a principle of criticism [S6]. B stays unknown. He would not plot.

## Heritage (context only)

The father and the maternal grandfather were ministers [S1]. Context only.

## Timing

He was 31 in 1906 [S1].

## Lane B notes (labeled belief model)

The work is theology and a hospital [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence of his own on whether events have exceptions. A printed page for the Gutenberg locator.

## Research log

- 2026-12-31: Read the Quest in the Gutenberg Montgomery text. The Paulus sentence is still a report. His own closing leaves miracle as a question mark for historians. B stays unknown. The chart image was not redrawn.
- 2026-12-26: Read the Nobel note, the facts page, the Civilization and Ethics sentence in Gutenberg, and the Quest page on Paulus. A is 2 at 0.5. B stays unknown. The chart image was not redrawn.
