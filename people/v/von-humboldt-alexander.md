---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-07)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-07
  last_updated: 2026-12-07
  change_log:
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created from the 1860 English letters to Varnhagen and the 1850 Views of Nature bibliographic frame. primary_system BELOW_THRESHOLD. A 0 at 0.5. B 4 at 0.7 (alternative BELOW_THRESHOLD, P40). Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: von-humboldt-alexander
  display_name: "Alexander von Humboldt"
  roster:
    canonical_name: "Alexander von Humboldt"
    rank: 445
    F: 1
    models: [Gemini]
    band: "single-source (1)"
    status: core
    field: geography-natural history
    field_bucket: "earth science"
  full_name: {value: "Alexander von Humboldt", certainty: 0.7, cites: [{source: S1, locator: "title"}], how_known: "The 1860 letter volume."}
  native_name: {value: UNKNOWN, how_known: "The English volume uses the German name. A different script is not involved."}
  aliases: []

basics:
  birth:
    date: {value: "1769", certainty: 0.5, cites: [{source: S2, locator: "author line"}], how_known: "The Gutenberg record of Views of Nature prints 1769-1859. No day is given there. The letters do not give the birth."}
    place: {value: UNKNOWN, how_known: "Not in the letters or the bibliographic line."}
  death:
    date: {value: "1859", certainty: 0.5, cites: [{source: S2, locator: "author line"}], how_known: "The same Gutenberg author line. The 1860 preface says the letters were published after his death and does not give the day."}
    place: {value: UNKNOWN, how_known: "Not stated."}
  first_lasting_contribution_year: {value: 1807, certainty: 0.5, cites: [{source: S2, locator: "publisher preface"}], how_known: "The 1850 publisher's preface says the first edition appeared forty-three years earlier. 1850 minus 43 is 1807. Cosmos, discussed in the 1845 letter, is later."}
  era_bucket: {value: "1750 to 1849", certainty: 0.7, cites: [{source: S2, locator: "1807; 1845"}], how_known: "1807 and 1845 both fall in 1750 to 1849 (P2)."}
  region_of_birth: {value: UNKNOWN, how_known: "Birth place not stated."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Berlin; Potsdam"}], how_known: "The scored letters are dated from Berlin and Potsdam. Germany is Western Europe. The American travels are earlier and are not the seat of these letters."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "letters"}], how_known: "The volume's grammar."}
  languages_of_work: {value: [German, French], certainty: 0.7, cites: [{source: S1, locator: "1845 letter"}], how_known: "The English volume translates him. He says the Cosmos sentence was in the French translation, and the letters were written to a German friend."}
  occupations: {value: ["naturalist"], certainty: 0.7, cites: [{source: S1, locator: "Kosmos"}], how_known: "He discusses Kosmos and experimental science in the letters."}

contribution:
  primary_domain: geography
  era_bucket: 19c
  fields: {value: ["physical geography", "the physical description of nature"], certainty: 0.7, cites: [{source: S2, locator: "1807-1850"}, {source: S1, locator: "1845"}], how_known: "From the first Views of Nature, about 1807, through the Cosmos passage he cites in October 1845. Those years are inside 1800-1899."}
  lasting_original_contributions:
    - {value: "A physical description of nature as one connected whole, in Views of Nature and in Cosmos", kind: work, lasting: "The 1850 volume presents the views. The 1845 letter defends the Cosmos account of necessity, connexion, and laws.", certainty: 0.7, cites: [{source: S2, locator: "preface"}, {source: S1, locator: "2 October 1845"}], how_known: "The books themselves, beyond these passages, were not scored line by line."}
  evidence_of_impact: []
  major_works:
    - {value: "Views of Nature", year: 1807, kind: book, certainty: 0.5, cites: [{source: S2, locator: "forty-three years"}], how_known: "First edition dated from the 1850 publisher's count. The year is 0.5."}
    - {value: "Cosmos", year: 1845, kind: book, certainty: 0.5, cites: [{source: S1, locator: "eight months ago"}], how_known: "On 2 October 1845 he says the French translation sentence was written eight months earlier. The German first printing was not dated in the letter."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The physical description of nature, as he defends it, is a lasting original account.", certainty: 0.7, cites: [{source: S1, locator: "1845"}], how_known: "The letter and the Views volume."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "He says he was confirmed by a court preacher. The household church is not named."}
  family_religious_practice: {value: UNKNOWN, how_known: "Confirmation is mentioned. Practice is not described."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Not in the letters read."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "Confirmed by a court preacher, who told him the evangelists' biographies were made from their own memoranda", certainty: 0.7, cites: [{source: S1, locator: "3 December 1841"}], how_known: "His letter. The year of the confirmation is not given. He calls himself a boy then."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1807-1845", certainty: 0.5, cites: [{source: S2, locator: "1807"}, {source: S1, locator: "1845"}], how_known: "From the first Views to the Cosmos sentence he cites in 1845. He lived past 1845. The end is the letter, not a last book."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "Physics ascends to the laws. Whatever lies beyond is not an object of physical demonstration. Positive religions, he wrote, are a moral code, a geological dream, and a myth.", certainty: 0.7, cites: [{source: S1, locator: "1841; 1845"}], how_known: "Two letters, published in 1860 by his wish."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He answers a charge of atheism by a controlling power and a beyond that physics does not reach, and he calls the third part of positive religions a myth. He does not say there is no God, and he does not reject revelation in the words DEISM requires. Leads: a controlling power beyond the laws; the myth-reading of positive religion. Not opened as ATHE or DEISM."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: DEISM, reason: "Lead: nature under a controlling power, and the historical part of positive religions called a myth. Against a code: he does not say he rejects revelation. The beyond is 'more elevated speculations,' which he does not name as God."}
    - {code: ATHE, reason: "Against: the letter is a reply to a denunciation of atheism. He points to a controlling power and to Kant, whom he says no one has accused of impiety."}
    - {code: PANT, reason: "Against: nature is submissive to a controlling power. He does not identify the power with nature."}
  lio_axes:
    A_locus: {value: 0, basis: consistent_private_letters, certainty: 0.5, cites: [{source: S1, locator: "2 October 1845"}], how_known: "Letters he meant to be published after his death, printed in 1860. One letter for the locus. Alternative below the bar if the controlling power is only a name for the necessity of things.", alternatives: [{value: BELOW_THRESHOLD, note: "The necessity, the connexion, and the periodical return are what 'constitute Nature submissive to a controlling power.' If that power is the necessity itself, there is no locus beyond the laws.", cites: [{source: S1, locator: "necessity of things"}]}], rationale: "Transcendent lean: nature is submissive to a controlling power, and whatever lies beyond physical demonstration belongs to a more elevated order. He does not name that power God. Not A 4."}
    B_cause: {value: 4, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S1, locator: "2 October 1845"}], how_known: "His own account of nature (P6). He is a scientist: Cosmos is a physical description (P30). 'Necessity of things' is the P40 pattern: B 4 at most 0.7, with BELOW_THRESHOLD as the named alternative, not a higher certainty. The letters were private until the 1860 printing, so the private ceiling also holds.", alternatives: [{value: BELOW_THRESHOLD, note: "P40: a necessity claim does not by itself rule out every other reading of how events go. If 'controlling power' is an agent who could do otherwise, the necessity reading fails.", cites: [{source: S1, locator: "controlling power"}]}], rationale: "LIO pole: necessity of things, a permanent connexion, and a periodical return, and physics ascending to laws. He states necessity. Not B 3, because the sentence is necessity, not silence about exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "The moral code in positive religions is described as very pure. He does not state his own ledger."}
    D_authority: {value: 3, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S1, locator: "2 October 1845"}], how_known: "Physics reaches the laws. What lies beyond is not physical demonstration. Alternative 2 if the elevated speculations are a second authority he still grants.", alternatives: [{value: 2, note: "He assigns the beyond to more elevated speculations. If those speculations have their own say, D is 2.", cites: [{source: S1, locator: "elevated speculations"}]}], rationale: "D 3: the phenomena of the physical world are deduced from the properties of matter and generalised as laws. The beyond is not an object of that demonstration. He does not say a myth outranks the laws. The 1841 letter calls the myth the most important part of positive religions, which is about those religions, not about his own ranking for nature."}
    E_scope: {value: 4, basis: consistent_private_letters, certainty: 0.7, cites: [{source: S1, locator: "Nature"}], how_known: "Scored on the world's order (P7). The necessity is said of Nature and of the physical world, not of one people.", rationale: "Nature, phenomena, and events. No hidden exception for an in-group."}
  mid_basin: {value: BELOW_THRESHOLD, certainty: 0.5, cites: [{source: S1, locator: "1845"}], how_known: "A is 0 only at 0.5. The true branch needs A and B both at 0.7. B is 4 at 0.7.", rationale: "The shape would be mid-basin if the controlling power were located at 0.7. It is not."}
  statements:
    - text: "It is this necessity of things, this occult but permanent connexion, this periodical return in the progress, development of formation, phenomena, and events, which constitute Nature submissive to a controlling power."
      cites: [{source: S1, locator: "2 October 1845"}]
      date: "1845-10-02"
      context: "Letter from Potsdam to Varnhagen. He says this is what he wrote eight months earlier in the French translation of Cosmos, answering a Westminster Review charge of atheism."
      axes: [A_locus, B_cause, E_scope]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "English translation in the 1860 volume, Gutenberg. He says the sentence was in the French Cosmos. The French page was not opened."
    - text: "Whatever lies beyond is no object for physical demonstration, it belongs to another order of more elevated speculations."
      cites: [{source: S1, locator: "2 October 1845"}]
      date: "1845-10-02"
      context: "The next sentences of the same letter, after he says physics ascends to the laws."
      axes: [A_locus, D_authority]
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
    - text: "All positive religions contain three distinct parts—First, a code of morals, very pure and nearly the same in all—next, a geological dream—and thirdly, a myth or historical novellette; which last becomes the most important of all."
      cites: [{source: S1, locator: "3 December 1841"}]
      date: "1841-12-03"
      context: "Letter from Berlin. He says he wrote this many years earlier. Bauer had called him a preadamite convert."
      axes: []
      kind: "private letter"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Used for the religion description. Not a locus score by itself."
  changes_over_life: []
  coder_notes: "Coder's call: no system code. Coder's call: A 0 at 0.5, because the controlling power may be only the necessity. Coder's call: B 4 under P40, not the P35 default of 3, because he states necessity. The French Cosmos page was not opened. The 1860 book prints the letters after his death, which he had wanted."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Confirmation by a court preacher is not a named birth religion."}
  baptism_or_initiation: {value: "Confirmed by a court preacher, as a boy", certainty: 0.7, cites: [{source: S1, locator: "3 December 1841"}], how_known: "His letter. No year."}
  childhood_catechism: {value: UNKNOWN, how_known: "The court preacher's remark about the evangelists is the only detail."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1807-1845", certainty: 0.5, cites: [{source: S2, locator: "1807"}, {source: S1, locator: "1845"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 38, certainty: 0.5, cites: [{source: S2, locator: "1769; 1807"}], how_known: "1807 minus 1769. Both years are at 0.5."}
  first_evidence_of_lio_type_views: {value: "1845: the Cosmos sentence in the letter to Varnhagen (age 76 if born 1769)", certainty: 0.5, cites: [{source: S1, locator: "2 October 1845"}], how_known: "He says he wrote it eight months earlier in the French translation. Earlier books were not read for this sentence."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1845 is the end of the span used here.", certainty: 0.5, cites: [{source: S1, locator: "1845"}], how_known: "The span end is the coder's."}
  worldview_during_major_work: {value: "In 1845 he states a necessity of things and a nature submissive to a controlling power, and says physics stops at the laws.", certainty: 0.7, cites: [{source: S1, locator: "1845"}], how_known: "Inside the span."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The letter is a defence of a book, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "1845"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "Nature is submissive to a controlling power. He does not identify the power with nature.", certainty: 0.5, cites: [{source: S1, locator: "controlling power"}], how_known: "The alternative, that the power is only the necessity, is named under A."}
  reading: "Lane B, as belief, not a finding. Necessity, and a power the sentence keeps on the other side of nature. The fear hypothesis is not applied."
  notes: "The French sentence was not opened."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The 1841 letter analyses positive religions into morals, a geological dream, and a myth. It does not name his own adult church. Confirmation as a boy is not the adult label."
  conformity_pressure:
    level: unknown
    evidence: "The letters answer a review's charge of atheism. They do not document a sanction in Berlin."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation to compare."

institutions: []
collaborators:
  - {value: "Karl August Varnhagen von Ense", relation: correspondent, certainty: 0.7, cites: [{source: S1, locator: "letters"}], how_known: "The addressee. The 1860 preface calls him the friend in whom Humboldt placed confidence."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 445"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Birth and death years are the Gutenberg author line, 1769-1859, without a day or a place."
    - "The necessity sentence is his English report of what he wrote in the French Cosmos. The French page was not opened."
    - "The letters were printed in 1860, after his death, which the preface says he wanted."
  open_questions:
    - "The French Cosmos page of the necessity sentence."
    - "A birth record."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Alexander von Humboldt"
    citation: "Humboldt, Alexander von. Letters to Varnhagen von Ense, 1827-1858. English translation. New York: Rudd and Carleton, 1860. Project Gutenberg eBook 67420. https://www.gutenberg.org/ebooks/67420 Letters of 3 December 1841 and 2 October 1845."
    url: "https://www.gutenberg.org/ebooks/67420"
    accessed: 2026-12-07
    reliability_note: "Ludmilla Assing's 1860 edition. She says she changed no word. Gutenberg text, not checked against the 1860 printing. The 1845 passage quotes his French Cosmos in English."
    source_quality: "unofficial web copy"
    used_for: [worldview, lane_b, religion_conformity, basics]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Alexander von Humboldt"
    citation: "Humboldt, Alexander von. Views of Nature. Translated by E. C. Otté and Henry G. Bohn. London: Henry G. Bohn, 1850. Project Gutenberg eBook 67684. https://www.gutenberg.org/ebooks/67684 The bibliographic author line and the publisher's preface on the first edition."
    url: "https://www.gutenberg.org/ebooks/67684"
    accessed: 2026-12-07
    reliability_note: "Used for the author dates printed on the Gutenberg record and for the publisher's count of forty-three years back to the first edition. The essays were not scored for the axes."
    source_quality: "unofficial web copy"
    used_for: [basics, contribution]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-07
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Alexander von Humboldt

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Alexander von Humboldt's letters to Varnhagen, printed in 1860 by his wish, defend Cosmos against a charge of atheism [S1]. He says a necessity of things makes nature submissive to a controlling power, and that whatever lies beyond the laws is not physics [S1]. primary_system stays below the bar. A 0 at 0.5. B 4 at 0.7, under the necessity rule, alternative below the bar. He would plot, faded and hollow. The chart image was not redrawn.

## Life and work

The Gutenberg record of Views of Nature prints 1769-1859 [S2]. The letters do not give the day or the place. The 1850 publisher's preface puts the first edition about forty-three years earlier [S2]. He was writing from Berlin and Potsdam in the scored letters [S1].

## Contribution and impact

The lasting work is the physical description of nature, in the Views and in Cosmos [S1, S2]. The coarse band of about 1807 through 1845 is 19c.

## Childhood and education

He says a court preacher confirmed him and told him the evangelists' lives were made from their own notes [S1].

## Adult working worldview

On 3 December 1841 he says he had written that positive religions are a moral code, a geological dream, and a myth [S1]. On 2 October 1845 he quotes what he had put in the French Cosmos: necessity, a permanent connexion, and a periodical return constitute nature submissive to a controlling power; physics ascends to the laws; the beyond is a more elevated speculation [S1]. The French page was not opened. The controlling power may be only another name for the necessity, so A sits at 0.5.

## Heritage (context only)

Not stated beyond the confirmation [S1].

## Timing

The span used is about 1807 to 1845. If he was born in 1769, he was 38 in 1807 [S2].

## Lane B notes (labeled belief model)

Necessity, and a power the sentence keeps over nature. Not the circle. Belief, not a finding.

## Open questions

The French Cosmos page. A birth record.

## Research log

- 2026-12-07: Read the Gutenberg text of the 1860 letters (3 December 1841 and 2 October 1845) and the publisher's preface and author line of the 1850 Views of Nature. Did not open the French Cosmos.
