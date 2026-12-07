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
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created from the Memoirs and Decline and Fall, volume 1, chapter 15, both on Project Gutenberg. primary_system BELOW_THRESHOLD. A 0 at 0.5. B 3 at 0.5 (alternative 4). Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: gibbon-edward
  display_name: "Edward Gibbon"
  roster:
    canonical_name: "Edward Gibbon"
    rank: 627
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: history
    field_bucket: history
  full_name: {value: "Edward Gibbon", certainty: 0.7, cites: [{source: S1, locator: "birth"}], how_known: "The memoirs. He gives his Christian name as Edward."}
  native_name: {value: UNKNOWN, how_known: "The English name is the one he uses."}
  aliases: []

basics:
  birth:
    date: {value: "1737-04-27", certainty: 0.7, cites: [{source: S1, locator: "birth"}], how_known: "He writes: Putney, 27 April, Old Style, 1737. The date is kept as he gives it. It was not converted to New Style."}
    place: {value: "Putney, Surrey", certainty: 0.7, cites: [{source: S1, locator: "birth"}], how_known: "The memoirs."}
  death:
    date: {value: UNKNOWN, how_known: "The memoirs break off in his lifetime. No death record was opened."}
    place: {value: UNKNOWN, how_known: "Not in the pages read."}
  first_lasting_contribution_year: {value: 1776, certainty: 0.7, cites: [{source: S1, locator: "1761-1776"}], how_known: "He dates the interval from the Essay on the Study of Literature to the first volume of the Decline and Fall as 1761-1776. Hume's letter about the book, printed in the memoirs, is 18 March 1776."}
  era_bucket: {value: "1750 to 1849", certainty: 0.7, cites: [{source: S1, locator: "1776; 1787"}], how_known: "1776 and 1787 both fall in 1750 to 1849 (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Putney"}], how_known: "England is Northern Europe in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.5, cites: [{source: S1, locator: "London; Lausanne"}], how_known: "The first volume was prepared in England. The last lines were written on 27 June 1787 in a summer-house he describes with the lake and the mountains, at Lausanne, which is Western Europe. Coder's call: Northern Europe at 0.5."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "memoirs"}], how_known: "His own grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S2, locator: "the history"}], how_known: "The history and the memoirs are English. He also wrote French, which was not scored."}
  occupations: {value: ["historian"], certainty: 0.7, cites: [{source: S1, locator: "my History"}], how_known: "The memoirs."}

contribution:
  primary_domain: history
  era_bucket: 18c
  fields: {value: ["Roman history"], certainty: 0.7, cites: [{source: S1, locator: "1776-1787"}], how_known: "The composition runs from the first volume, 1776, to the last lines, 27 June 1787. All of those years are inside 1700-1799."}
  lasting_original_contributions:
    - {value: "The History of the Decline and Fall of the Roman Empire", kind: work, year: 1776, lasting: "He treats the history as the work of his life. The first volume is 1776. He wrote the last lines on 27 June 1787.", certainty: 0.7, cites: [{source: S1, locator: "1776; 27 June 1787"}], how_known: "The memoirs."}
  evidence_of_impact: []
  major_works:
    - {value: "The History of the Decline and Fall of the Roman Empire", year: 1776, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1776"}, {source: S2, locator: "volume 1"}], how_known: "Volume 1 was read for chapter 15. The later volumes were not opened."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Decline and Fall is a lasting original history, as he presents it and as the printed volume stands.", certainty: 0.7, cites: [{source: S1, locator: "my History"}], how_known: "The memoirs and the book."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "William Law was the family's spiritual director at Putney. The household church is not named in the sentences read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not described beyond Law's presence."}
  parents_and_household:
    - {value: "Father Edward Gibbon, born October 1707", name: "Edward Gibbon", role: father, certainty: 0.7, cites: [{source: S1, locator: "father"}], how_known: "The memoirs."}
    - {value: "Mother Judith Porten", name: "Judith Porten", role: mother, certainty: 0.7, cites: [{source: S1, locator: "birth"}], how_known: "The memoirs."}
  household_circumstances: {value: "First child of Edward Gibbon and Judith Porten, at Putney.", certainty: 0.7, cites: [{source: S1, locator: "birth"}], how_known: "The memoirs."}
  schooling:
    - {value: "Dr. Wooddeson's school at Kingston-upon-Thames, from January 1746, his ninth year", stage: "grammar or secondary school", years: "from 1746", certainty: 0.7, cites: [{source: S1, locator: "Kingston"}], how_known: "The memoirs."}
    - {value: "University of Oxford, cut short after his conversion to Rome", stage: university, certainty: 0.7, cites: [{source: S1, locator: "Oxford"}], how_known: "The memoirs. The college is not named in the sentences used."}
    - {value: "Lausanne, under M. Pavilliard, from July 1753", stage: other, years: "from 1753", certainty: 0.7, cites: [{source: S1, locator: "Lausanne"}], how_known: "The memoirs."}
  early_mathematics: {value: UNKNOWN, how_known: "The mathematics he describes, two winters with M. de Traytorrens, were at Lausanne after he was sixteen. Nothing before 18 is stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated for childhood."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "He says his French was imperfect when he reached Lausanne. The childhood language is not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1776-1787", certainty: 0.7, cites: [{source: S1, locator: "1776; 27 June 1787"}], how_known: "From the first volume to the last lines of the history. Chapter 15 is in volume 1, inside the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "He says the historian's duty is not to interpose a private judgment on the miracles of the primitive church, and that modern reason is accustomed to the invariable order of Nature and is not prepared for the visible action of the Deity.", certainty: 0.5, cites: [{source: S2, locator: "chapter 15"}], how_known: "Decline and Fall, volume 1. He is describing modern times in the first person plural."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "He names the Deity and an invariable order of Nature, and he refuses a private judgment on the miracle controversy. He does not reject revelation in his own voice, so DEISM fails. He does not confess a church in chapter 15, so CHRIST is not opened. The youthful conversion to Rome, in the memoirs, is before the span."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: DEISM, reason: "Lead only: a Deity, and an invariable order that modern reason respects. Against a code: he does not reject revelation. He says every friend to revelation is persuaded that miraculous powers were real, and every reasonable man that they ceased."}
    - {code: CHRIST, reason: "Against for the working years: the memoirs record a teenage conversion to Rome and a later residence at Lausanne. Chapter 15 does not confess a church."}
    - {code: ATHE, reason: "Against: he writes of the Deity and of the visible action the modern mind is not prepared to sustain. He does not deny a God."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.5, cites: [{source: S2, locator: "chapter 15"}], how_known: "One published history, read on Gutenberg, so not 1.0. 'Our' may be the age rather than a creed, so 0.5. Alternative below the bar.", alternatives: [{value: BELOW_THRESHOLD, note: "The sentence describes modern times. If 'our reason' is not his own locus, A is not scored.", cites: [{source: S2, locator: "chapter 15"}]}], rationale: "Transcendent pole: the Deity, whose visible action would be something other than the invariable order of Nature. He is not that order."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S2, locator: "chapter 15"}], how_known: "Not a scientist (P30): the lasting work is a history. This is his own sentence on the order of nature (P16). One book, and 'our' may be the age, so 0.5. Alternative 4: 'invariable' can be read as no exception at all (P40 would still cap a strict reading).", alternatives: [{value: 4, note: "Invariable order, and a mind not prepared for the visible action of the Deity, can be read as exceptionless. He does not say the Deity never acts.", cites: [{source: S2, locator: "invariable order"}]}], rationale: "Leans LIO: modern reason respects the invariable order of Nature. The visible action of the Deity is what that reason, or at least that imagination, is not prepared to sustain. He does not say there is no such action. Not B 4 as the value. Not B 2: he does not put miracles in the ordinary course of his own day."}
    C_ledger: {value: UNKNOWN, how_known: "Chapter 15 discusses faith as a pledge of future felicity in the primitive church. That is their view, not scored as his ledger."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.5, cites: [{source: S2, locator: "chapter 15"}], how_known: "He says it is hard to reconcile the interest of religion with that of reason, and he will not give a private judgment. Alternative 3 if reason's standard of evidence is the one he actually uses.", alternatives: [{value: 3, note: "The degree of evidence we require for a miracle is what he says governs the sentiments. If that is reason over revelation, D is 3.", cites: [{source: S2, locator: "degree of evidence"}]}], rationale: "D 2: religion and reason are both in the difficulty he will not dissolve by a private judgment. He does not hand the question to either side."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.5, cites: [{source: S2, locator: "order of Nature"}], how_known: "Scored on the world's order (P7). 'The invariable order of Nature' is not limited to one people. Certainty 0.5 with the 'our' hedge.", rationale: "The order he names is Nature's, not an in-group's."}
  mid_basin: {value: BELOW_THRESHOLD, certainty: 0.5, cites: [{source: S2, locator: "chapter 15"}], how_known: "A is 0 and B is 3, both only at 0.5. The true branch needs both at 0.7.", rationale: "The shape is mid-basin. The certainties are under the bar."}
  statements:
    - text: "Accustomed long since to observe and to respect the invariable order of Nature, our reason, or at least our imagination, is not sufficiently prepared to sustain the visible action of the Deity."
      cites: [{source: S2, locator: "chapter 15"}]
      date: "1776"
      context: "Decline and Fall, volume 1, chapter 15, after he contrasts modern scepticism with the second and third centuries. Milman's footnotes, marked M, were not used."
      axes: [A_locus, B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
      note: "Project Gutenberg text of volume 1. Not checked against the 1776 printing."
    - text: "The duty of an historian does not call upon him to interpose his private judgment in this nice and important controversy; but he ought not to dissemble the difficulty of adopting such a theory as may reconcile the interest of religion with that of reason."
      cites: [{source: S2, locator: "chapter 15"}]
      date: "1776"
      context: "Same chapter, on the miracles of the primitive church, before the sentence on the order of Nature."
      axes: [D_authority]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-07
  changes_over_life:
    - {value: "At sixteen he became a Roman Catholic, from books, and was sent to Lausanne. That is before the 1776 span. The adult chapter does not repeat the teenage creed.", year: 1753, certainty: 0.7, cites: [{source: S1, locator: "sixteen; Lausanne"}], how_known: "The memoirs. He says the conversion was at sixteen."}
  coder_notes: "Coder's call: no system code. Coder's call: A 0 and B 3, both at 0.5, because 'our reason' may describe the age. Milman's notes were not scored. The God-of-nature sentence in the chapter on Arabia is in a later volume and was not used."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "An English family at Putney. No further label in the sentences used."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Law directed the family. The birth church is not named."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "He mentions baptism of his brothers. His own rite is not dated in the sentences used."}
  childhood_catechism: {value: UNKNOWN, how_known: "He says he was left to the dim light of his catechism at Oxford. The childhood instruction is not described."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1776-1787", certainty: 0.7, cites: [{source: S1, locator: "1776; 27 June 1787"}], how_known: "First volume to the last lines."}
  age_at_first_lasting_contribution: {value: 39, certainty: 0.7, cites: [{source: S1, locator: "1737; 1776"}], how_known: "1776 minus 1737."}
  first_evidence_of_lio_type_views: {value: "1776: chapter 15 (age 39)", certainty: 0.5, cites: [{source: S2, locator: "chapter 15"}], how_known: "The invariable order is stated there. Later volumes were not read. The score is 3, not the LIO pole of 4."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "Chapter 15 is in the 1776 volume, inside 1776-1787.", certainty: 0.7, cites: [{source: S2, locator: "1776"}], how_known: "The volume date and the span."}
  worldview_during_major_work: {value: "In the 1776 volume he writes that modern reason respects the invariable order of Nature and is not prepared for the visible action of the Deity, and that the historian does not give a private judgment on the miracle controversy.", certainty: 0.5, cites: [{source: S2, locator: "chapter 15"}], how_known: "Inside the span."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The history is a narrative, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S2, locator: "chapter 15"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "The Deity's visible action is set over against the order of Nature. He is not that order.", certainty: 0.5, cites: [{source: S2, locator: "chapter 15"}], how_known: "The sentence. Certainty 0.5 with the 'our' hedge."}
  reading: "Lane B, as belief, not a finding. A Deity and an invariable order, under a historian's refusal of a private judgment. The fear hypothesis is not applied."
  notes: "Milman's footnotes were not used."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The memoirs record a teenage conversion to Rome and the Lausanne years. Chapter 15 does not name an adult church. The adult label was not settled from the pages used."
  conformity_pressure:
    level: unknown
    evidence: "He writes that the priests' hands were disarmed from persecution when the chapters were attacked. A used sanction in his own case is not documented in the sentences read."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation to compare."

institutions:
  - {value: "University of Oxford", role: "student", kind: university, certainty: 0.7, cites: [{source: S1, locator: "Oxford"}], how_known: "The memoirs. The stay was short."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 627"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Chapter 15 was read in the Project Gutenberg text, not in the 1776 printing."
    - "Death is not in the memoirs."
    - "'Our reason' may describe the age. A and B are at 0.5 for that reason."
  open_questions:
    - "A death record."
    - "Whether a later volume states the same order of Nature in the first person singular."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Edward Gibbon"
    citation: "Gibbon, Edward. Memoirs of My Life and Writings. Project Gutenberg eBook 6031. https://www.gutenberg.org/files/6031/6031-h/6031-h.htm"
    url: "https://www.gutenberg.org/ebooks/6031"
    accessed: 2026-12-07
    reliability_note: "His memoirs, as printed by Sheffield and reproduced on Gutenberg. Used for the life and the dates of the history. Not checked against the 1796 printing."
    source_quality: "unofficial web copy"
    used_for: [identity, basics, contribution, childhood, timing]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Edward Gibbon"
    citation: "Gibbon, Edward. The History of the Decline and Fall of the Roman Empire. Vol. 1. Project Gutenberg eBook 731. https://www.gutenberg.org/files/731/731-0.txt Chapter 15."
    url: "https://www.gutenberg.org/ebooks/731"
    accessed: 2026-12-07
    reliability_note: "Gutenberg text with Milman's notes. Only Gibbon's paragraphs were used. The notes marked M were not scored. Not checked against 1776."
    source_quality: "unofficial web copy"
    used_for: [worldview, lane_b]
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

# Edward Gibbon

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Edward Gibbon published the first volume of the Decline and Fall in 1776 and wrote the last lines on 27 June 1787 [S1]. In chapter 15 he says that modern reason respects the invariable order of Nature and is not prepared for the visible action of the Deity [S2]. primary_system stays below the bar. A 0 at 0.5. B 3 at 0.5 (alternative 4). He would plot, faded and hollow. The chart image was not redrawn.

## Life and work

He was born at Putney on 27 April 1737, Old Style, the first child of Edward Gibbon and Judith Porten [S1]. The memoirs do not record his death. The first volume is 1776. He was 39 [S1].

## Contribution and impact

The lasting work is the history [S1]. The coarse band of 1776 through 1787 is 18c.

## Childhood and education

Kingston-upon-Thames from his ninth year, then Oxford, then Lausanne under Pavilliard from July 1753 [S1]. At sixteen he became a Roman Catholic, from books [S1].

## Adult working worldview

He says an historian should not interpose a private judgment on the miracle controversy, and should not hide the difficulty of reconciling religion and reason [S2]. He then writes that our reason, or at least our imagination, respects the invariable order of Nature and is not prepared to sustain the visible action of the Deity [S2]. Milman's footnotes were not used. "Our" may be the age, so both scores sit at 0.5.

## Heritage (context only)

Not stated beyond the Putney family [S1].

## Timing

The span is 1776 to 1787. Chapter 15 is inside it [S1, S2].

## Lane B notes (labeled belief model)

A Deity set over against an invariable order. Not the circle. Belief, not a finding.

## Open questions

A death record. A later volume, if the same order is stated in the first person singular.

## Research log

- 2026-12-07: Read the Gutenberg memoirs for the life and the dates, and Gutenberg volume 1, chapter 15, for the worldview. Did not open the later volumes. Did not use Milman's notes.
