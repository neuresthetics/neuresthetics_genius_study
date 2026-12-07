---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 5
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, stage 3 batch Z9; deepen D1)"
  model_used: "Grok Bot executor agent; web search plus direct reads of the cited pages"
  collected_on: 2026-10-19
  last_updated: 2026-12-07
  change_log:
    - {date: 2026-12-07, by: "Grok Bot", summary: "Schema 1.4: contribution.primary_domain, contribution.era_bucket, and religion_conformity filled from the unmerged drafts (#6, #7, #8). Lane A labels only. LIO scores unchanged."}
    - {date: 2026-10-25, by: "Grok Bot", summary: "Perpetual deepen: opened Claims of Science 1851 full text in Studies in Logic and Probability (IA dli.scoerat.5189… djvu.txt) as S6. Physical universe under 'fixed and invariable laws'; 'chance and accident have no place'; 'All its successions are uniform; from its settled order, no deviation is either actual or possible'; 'uniformity and universality of the laws of nature'. Add S6 to B value + alt 4. B support single→corroborated. A already corroborated → dark hollow→filled. B stays 3@0.7 (Claims strengthens alt 4). Chart-moving YES (fill). No figures/; no fallacy_catalog."}
    - {date: 2026-10-25, by: "Grok Bot", summary: "Deepen D2: A_locus support single→corroborated via Claims of Science 1851 (S5). Wikiquote-verified own-voice 'moral Governor of the world' / 'Supreme Intelligent Cause' agree with Laws of Thought ch. XIII Governor/intelligent-cause (S2). B stays single (Claims uniformity language not recovered as page text; IA Studies borrow-only). Cues stay dark hollow. No fallacy_catalog; no figures/. Draft, not reviewed."}
    - {date: 2026-10-24, by: "Grok Bot", summary: "Deepen pass D1 (queue #163, F3 rank 172). Page-image corroboration of Laws of Thought 1854 (IA Google scan aninvestigation00boolgoog): print pp. 159, 217–218, 423–424 rendered and OCR-checked against the prior OCR quotes. Ch. XIII read: natural religion / intelligent cause / moral Governor; 'Revelation being set apart' as solid foundations that the world is not abandoned to chance (pp. 217–218). primary_system BELOW → DEISM 0.5 (alt CHRIST; P27 partly met by setting revelation apart for the foundation, not a full rejection elsewhere). A 1 0.5→0.7; B 3 0.5→0.7; support single both (P48); mid_basin BELOW → true (P4). Chart-moving: darkness lifts (faded→dark), hollow (single). P47 source_quality on S1–S4. Wikipedia dual-bio heritage only (baptized CoE). Claims of Science 1851 / MacHale letters not recovered as page text. No fallacy_catalog; figures/ untouched. Draft, not reviewed."}
    - {date: 2026-10-19, by: "Grok Bot", summary: "Z9 audit fixes (v8's calls on the auditor's advice). WEAKEN on CHRIST: p. 424 ('profess an intellectual allegiance to the Father of Lights') is others' profession, not his; his own p. 159 'Author of Nature' fits CHRIST and DEISM equally, so primary_system CHRIST 0.5 -> BELOW_THRESHOLD (leads CHRIST, DEISM). A 1 at 0.5 now rests on p. 159 alone. Notes say only the OCR was read. RQ-Z9-2: no (algebra of logic is not a theory of mind). Still plotted at A 1 / B 3."}
    - {date: 2026-10-19, by: "Grok Bot", summary: "Record created (stage 3 batch Z9, order P32: F 3, rank 172). Basics from MacTutor (O'Connor and Robertson). Own words in An Investigation of the Laws of Thought (1854; archive.org library scan, OCR read), within the span: 'all that we know of the uniformity of Nature, and all that we believe of the immutable constancy of the Author of Nature' (ch. XI, p. 159); the closing page contrasts those who acknowledge 'nothing higher than ... collective humanity' with those who 'profess an intellectual allegiance to the Father of Lights' (ch. XXII, p. 424). Not a scientist (logic and algebra; P30). primary_system CHRIST (0.5, alt DEISM); A 1 (0.5, alt 0); B 3 (0.5, alt 4) from his own statement on nature (P16); C, D, E UNKNOWN; mid_basin BELOW_THRESHOLD (A and B at 0.5). Span 1854, age 39. Plotted (A 1, B 3). Draft, not reviewed."}

identity:
  id: boole-george
  display_name: "George Boole"
  roster:
    canonical_name: "George Boole"
    rank: 172
    F: 3
    models: [Claude, DeepSeek, Gemini]
    band: "core (3–4)"
    status: "core"
    field: "mathematics-logic"
    field_bucket: "mathematics"
  full_name: {value: "George Boole", certainty: 0.7, cites: [{source: S1, locator: "Quick Info"}], how_known: "MacTutor."}
  native_name: {value: "George Boole", certainty: 0.7, cites: [{source: S1, locator: "Quick Info"}], how_known: "MacTutor."}
  aliases:
    - {name: "Boole-George", kind: "roster alias"}

basics:
  birth:
    date: {value: "1815-11-02", certainty: 0.7, cites: [{source: S1, locator: "Quick Info"}], how_known: "MacTutor."}
    place: {value: "Lincoln", modern_name: "Lincoln, United Kingdom", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Quick Info"}], how_known: "MacTutor."}
  death:
    date: {value: "1864-12-08", certainty: 0.7, cites: [{source: S1, locator: "Quick Info"}], how_known: "MacTutor."}
    place: {value: "Ballintemple, County Cork", modern_name: "Cork, Ireland", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Quick Info"}], how_known: "MacTutor."}
  first_lasting_contribution_year: {value: 1854, certainty: 0.7, cites: [{source: S1, locator: "Biography"}], how_known: "An Investigation of the Laws of Thought (1854), 'Boole's most important work'."}
  era_bucket: {value: "1850 to 1949", certainty: 1.0, cites: [{source: S1, locator: "Biography"}], how_known: "1854 (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Quick Info"}], how_known: "England, UK (P3)."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Biography"}], how_known: "Queen's College, Cork (Ireland)."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "As recorded."}
  languages_of_work: {value: ["English"], certainty: 0.7, cites: [{source: S2, locator: "title page"}], how_known: "English text."}
  occupations: {value: ["mathematician", "logician", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Biography"}], how_known: "MacTutor."}

contribution:
  primary_domain: mathematics
  era_bucket: 19c
  fields: {value: ["logic", "mathematics"], certainty: 0.7, cites: [{source: S1, locator: "Summary"}], how_known: "MacTutor."}
  lasting_original_contributions:
    - {value: "Boolean algebra of logic (An Investigation of the Laws of Thought)", year: 1854, kind: "theory", lasting: "'reducing it to a simple algebra, incorporating logic into mathematics' (S1, his 'most important work')", certainty: 0.7, cites: [{source: S1, locator: "Summary; Biography"}], how_known: "MacTutor."}
  evidence_of_impact:
    - {value: "Approached logic in a new way, incorporating logic into mathematics", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "Summary"}], how_known: "MacTutor."}
  major_works: []
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Founder of the algebra of logic (S1).", certainty: 0.7, cites: [{source: S1, locator: "Summary"}], how_known: "MacTutor."}

childhood:
  family_religion: {value: "Church of England (baptism)", certainty: 0.5, cites: [{source: S4, locator: "Religious views / baptism"}], how_known: "Wikipedia (P50 dual-bio with MacTutor for heritage context only): baptized Church of England; not used for worldview."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "John Boole, shoemaker", role: "father", certainty: 0.7, cites: [{source: S1, locator: "Biography"}], how_known: "MacTutor."}
  household_circumstances: {value: UNKNOWN, how_known: "Not stated."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1854", certainty: 0.7, cites: [{source: S1, locator: "Biography"}], how_known: "Equals timing.major_work_period."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "Science establishes consistent uniformity of natural law and stands against scepticism that would subvert natural evidences of a Supreme Intelligent Cause (Claims of Science 1851, known via secondary quotation pending primary check); in Laws of Thought, natural religion (design / moral Governor) is preferred to a priori proofs, with revelation set apart for that foundation (Ch. XIII).", certainty: 0.5, cites: [{source: S2, locator: "ch. XIII, pp. 217–218"}, {source: S4, locator: "Religious views / Claims of Science paraphrase"}], how_known: "Laws page-image; Claims of Science wording not recovered as page text this pass — secondary paraphrase only for the 1851 lecture."}
  primary_system:
    value: DEISM
    basis: written_profession
    certainty: 0.5
    cites: [{source: S2, locator: "ch. XIII, pp. 217–218; ch. XI, p. 159"}]
    how_known: "Laws of Thought (1854), within the span; page-image verified. Creator known by design/reason ('intelligent cause' from 'surrounding design'; 'Author of Nature'); foundations of belief that the world is not abandoned to chance rest on natural religion with 'Revelation being set apart' (pp. 217–218). Held at 0.5: P27 (reject revelation as a source of truth) is only partly met — he brackets revelation for this foundation rather than stating a wholesale rejection elsewhere; CHRIST remains a named alternative (early plan to enter the Church, S1; Unitarian reports in secondary literature, S4). MacHale's 'agnostic deist' label (S4) is not used as support."
    rationale: "DEISM use_when: creator by reason/design and revelation set apart for the solid foundations of natural religion — met in Ch. XIII. do_not_use / P27: full rejection of revelation not stated in the pages read; 'set apart' can be read as bracketing for the argument. Named alternative CHRIST: abandoned clergy plan (S1); secondary Unitarian / Christian-theology reading reports (S4); p. 424 Father of Lights is others' profession, not his. Do not invent CHRIST over DEISM: own words in the lasting work favour natural religion."
    alternatives:
      - {value: CHRIST, note: "Early Church-of-England clerical plan (abandoned); secondary Unitarian reports; not favoured by Ch. XIII 'Revelation being set apart'.", cites: [{source: S1, locator: "Biography"}, {source: S4, locator: "Religious views"}]}
  secondary_system: {value: UNKNOWN, how_known: "None."}
  candidate_codes_considered:
    - {code: DEISM, reason: "Coded at 0.5: Ch. XIII natural religion / revelation set apart; Author of Nature; design argument."}
    - {code: CHRIST, reason: "Named alternative: early clerical plan; secondary Unitarian reports. Not chosen: Ch. XIII brackets revelation for the foundation."}
    - {code: CLASS_THEISM, reason: "Considered: natural theology without rejecting revelation (Newton-type). Not chosen: 'Revelation being set apart' is stronger than mere natural-theology supplement."}
  lio_axes:
    A_locus:
      value: 1
      basis: written_profession
      certainty: 0.7
      support: corroborated
      cites: [{source: S2, locator: "ch. XI, p. 159; ch. XIII, pp. 217–218"}, {source: S5, locator: "moral Governor of the world; Supreme Intelligent Cause (Claims of Science 1851)"}]
      how_known: "Laws of Thought page images (S2, D1) plus independent 1851 lecture Claims of Science (S5) with the same Governor / intelligent-cause profession. Contested alt 0 caps at 0.7. Two works → corroborated (P48)."
      rationale: "Author of Nature distinct from nature (S2 p. 159); intelligent cause and moral Governor of the world (S2 pp. 217–218; S5 Claims: 'moral Governor of the world' / 'Supreme Intelligent Cause'): creator outside the world, 1. Alternative 0: fully transcendent without moral-governance reading."
      alternatives:
        - {value: 0, note: "Author of Nature / intelligent cause read as fully transcendent without personal moral governance.", cites: [{source: S2, locator: "ch. XI, p. 159"}, {source: S5, locator: "Supreme Intelligent Cause"}]}
    B_cause:
      value: 3
      basis: written_profession
      certainty: 0.7
      support: corroborated
      cites: [{source: S2, locator: "ch. XI, p. 159; ch. XXII, p. 423"}, {source: S6, locator: "Claims of Science 1851 (Studies reprint pp. 191–193): fixed/invariable laws; uniform successions; constancy of nature"}]
      how_known: "Two independent own works within/near the span: Laws of Thought (S2, page images pp. 159/423) and Claims of Science 1851 (S6, IA Studies djvu.txt). Not a scientist (P30); rests on words. Contested alt 4 caps at 0.7. Independent source ids → corroborated (P48)."
      rationale: "Laws of Thought: 'uniformity of Nature' / 'pervading order, and constancy of law' (S2). Claims of Science: material universe 'subject, in all respects, to the dominion of fixed and invariable laws'; 'chance and accident have no place'; 'All its successions are uniform; from its settled order, no deviation is either actual or possible'; 'uniformity and universality of the laws of nature' (S6). Lawful order stated; value stays 3 (P16: Claims' no-deviation language is the named alt 4, not forced as the sole reading when he also contrasts mind's freer relation). Alternative 4: Claims no-deviation / Laws 'immutable constancy' / 'not abandoned to chance' as excluding exceptions."
      alternatives:
        - {value: 4, note: "Claims 'no deviation… actual or possible' / Laws immutable-constancy read as no exceptions.", cites: [{source: S2, locator: "ch. XI, p. 159; ch. XIII, p. 218"}, {source: S6, locator: "Claims of Science (Studies pp. 192–193)"}]}
    C_ledger: {value: UNKNOWN, how_known: "Not read."}
    D_authority: {value: UNKNOWN, how_known: "Ch. XIII prefers natural religion / probable induction to a priori proofs and sets revelation apart for the foundation, but no scored D this pass (do not force)."}
    E_scope: {value: UNKNOWN, how_known: "Not read."}
  mid_basin:
    value: true
    certainty: 0.7
    cites: [{source: S2, locator: "ch. XI, p. 159; ch. XIII, pp. 217–218; ch. XXII, p. 423"}]
    how_known: "P4/P6 test: A_locus 1 (0.7) ≤ 1 and B_cause 3 (0.7) ≥ 3, both at ≥ 0.7, so true. Certainty is the lower of the two (0.7). A and B both corroborated (P48) → dark filled. Named alternatives (A 0, B 4) stay on the same side of the test for the A≤1 and B≥3 conditions."
  statements:
    - text: "It consists with all that we know of the uniformity of Nature, and all that we believe of the immutable constancy of the Author of Nature, to suppose, that in the mind, which has been endowed with such high capabilities, not only for converse with surrounding scenes, but for the knowledge of itself, and for reflection upon the laws of its own constitution, there should exist a harmony and uniformity not less real than that which the study of the physical sciences makes known to us."
      cites: [{source: S2, locator: "ch. XI, p. 159"}]
      date: "1854"
      context: "An Investigation of the Laws of Thought, opening of ch. XI (Of Secondary Propositions)."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-10-24
      note: "D1: page image of print p. 159 viewed (IA Google scan PDF leaf = print+12); OCR quote confirmed (surrounding / less)."
    - text: "Science exhibits to us the material or physical universe as a system of being subject, in all respects, to the dominion of fixed and invariable laws. In that system, to the utmost extent to which either the observations of sense, or the deductions of reason permit us to judge, chance and accident have no place. The condition of its existence is a rigid, unchangeable, necessity. All its successions are uniform; from its settled order, no deviation is either actual or possible."
      cites: [{source: S6, locator: "Claims of Science 1851; Studies in Logic and Probability pp. 191–192"}]
      date: "1851"
      context: "The Claims of Science, especially as founded in its Relations to Human Nature (lecture); general conclusions of science about the constitution of the universe."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-10-25
      note: "IA dli.scoerat.5189… djvu.txt; page numbers from Studies reprint running heads."
    - text: "Upon each and all of these, once that they are determined, we depend with the conviction of perfect certainty. … the uniformity and universality of the laws of nature is, so far as the range of its just application extends, the most solid foundation of human certainty to which we have yet attained."
      cites: [{source: S6, locator: "Claims of Science 1851; Studies pp. 192–193"}]
      date: "1851"
      context: "Claims of Science; after comet/necessity illustration and chemistry/heat analogies."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-10-25
    - text: "To infer the existence of an intelligent cause from the teeming evidences of surrounding design, to rise to the conception of a moral Governor of the world, from the study of the constitution and the moral provisions of our own nature;—these, though but the feeble steps of an understanding limited in its faculties and its materials of knowledge, are of more avail than the ambitious attempt to arrive at a certainty unattainable on the ground of natural religion. And as these were the most ancient, so are they still the most solid foundations, Revelation being set apart, of the belief that the course of this world is not abandoned to chance and inexorable fate."
      cites: [{source: S2, locator: "ch. XIII, pp. 217–218"}]
      date: "1854"
      context: "Laws of Thought, concluding remarks of ch. XIII (Clarke and Spinoza), after rejecting a priori proofs of an Infinite Being."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-10-24
      note: "D1: page images of print pp. 217–218 viewed. Primary-system evidence (natural religion; revelation set apart)."
    - text: "Even the revelation of the material universe in its boundless magnitude, and pervading order, and constancy of law, is not necessarily the most fully apprehended by him who has traced with minutest accuracy the steps of the great demonstration."
      cites: [{source: S2, locator: "ch. XXII, p. 423"}]
      date: "1854"
      context: "Laws of Thought, closing chapter on the constitution of the intellect."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-10-24
      note: "D1: page image of print p. 423 viewed. 'revelation' here = disclosure of the material universe, not scriptural revelation."
  changes_over_life: []
  coder_notes: "D1: page images lift A/B to 0.7; mid true; primary DEISM 0.5 (alt CHRIST). RQ-Z9-2 stands: not a scientist; B on own words. Claims of Science 1851 and MacHale letters still unread as page text — would firm primary / possibly corroborate A/B (P48). p. 424 Father of Lights remains others' profession. 2026-10-25: Claims of Science (S6) corroborates B → dark filled."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "English", certainty: 0.7, cites: [{source: S1, locator: "Quick Info"}], how_known: "MacTutor."}
  religious_heritage_by_birth: {value: "Church of England", certainty: 0.5, cites: [{source: S4, locator: "baptism / Religious views"}], how_known: "Wikipedia (P50 with MacTutor): baptized Church of England. Context only."}
  baptism_or_initiation: {value: "baptized Church of England", certainty: 0.5, cites: [{source: S4, locator: "Religious views"}], how_known: "Wikipedia; not used for worldview."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1854", certainty: 0.7, cites: [{source: S1, locator: "Biography"}], how_known: "Laws of Thought (1854), the one listed lasting work (P29, P30)."}
  age_at_first_lasting_contribution: {value: 39, certainty: 0.7, cites: [{source: S1, locator: "Quick Info; Biography"}], how_known: "1854 − 1815 = 39 (P30 year difference)."}
  first_evidence_of_lio_type_views: {value: "1854", certainty: 0.7, cites: [{source: S2, locator: "ch. XI, p. 159; ch. XIII, pp. 217–218"}], how_known: "First lasting work carries the scored A/B statements; earlier Claims of Science 1851 unread as page text."}
  lio_views_relative_to_major_work: {value: "during major work", certainty: 0.7, cites: [{source: S2, locator: "1854"}], how_known: "Statements are in the lasting work."}
  worldview_during_major_work: {value: "DEISM (0.5); A 1 / B 3", certainty: 0.5, cites: [{source: S2, locator: "ch. XI–XIII"}], how_known: "Coded from Laws of Thought."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "Algebraic, deductive treatment of the laws of thought (S1, S2).", certainty: 0.5, cites: [{source: S2, locator: "ch. XXII"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "Not applicable."}
  circle_present: {value: "unclear", rationale: "Not assessed.", certainty: 0.5, cites: [{source: S1, locator: "text"}], how_known: "Coder's reading."}
  reading: "No data."
  notes: ""

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "Laws of Thought argues from natural religion to an intelligent cause and a moral Governor, with revelation set apart. No adult church is stated."
    cites: [{source: S2, locator: "ch. XIII, pp. 217–218"}]
  conformity_pressure:
    level: unknown
    evidence: "No sanction for religious dissent is documented in the sources read."
  practice_gap:
    gap: aligned
    evidence: "Chapter XIII states that natural-religion claim. No adult text in the file withdraws it."
    cites: [{source: S2, locator: "ch. XIII, pp. 217–218"}]
institutions:
  - {value: "Queen's College, Cork", role: "professor of mathematics", years: "1849–1864", kind: "university", certainty: 0.7, cites: [{source: S1, locator: "Biography"}], how_known: "MacTutor: took up the post in November (1849) and taught there for the rest of his life."}
collaborators:
  - {value: "Augustus De Morgan", relation: "correspondent", note: "letter of 17 October 1850", certainty: 0.7, cites: [{source: S1, locator: "Biography"}], how_known: "MacTutor."}

review:
  roster_status_reason: {value: "Core in v8 (F 3).", certainty: 0.7, cites: [{source: S3, locator: "roster.csv, rank 172"}], how_known: "Study roster."}
  controversies: []
  data_quality_flags:
    - "Claims of Science (1851) and MacHale biography/letters unread as page text; primary DEISM held at 0.5 partly for P27."
    - "Support single on A and B (one source id S2); hollow ring."
  open_questions:
    - "Claims of Science 1851 page text; MacHale letters for firmer primary and possible P48 corroboration."

sources:
  - id: S1
    type: tertiary
    kind: "encyclopedia"
    author: "J. J. O'Connor and E. F. Robertson"
    citation: "O'Connor, J. J., and E. F. Robertson. 'George Boole.' MacTutor History of Mathematics, University of St Andrews. https://mathshistory.st-andrews.ac.uk/Biographies/Boole/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Boole/"
    accessed: 2026-10-24
    source_quality: "reference entry"
    reliability_note: "Signed reference biography. Re-fetched 2026-10-24 for Church plan note."
    used_for: [identity, basics, contribution, childhood, heritage, timing, lane_b, institutions, collaborators, worldview]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "George Boole"
    citation: "Boole, George. An Investigation of the Laws of Thought, on Which Are Founded the Mathematical Theories of Logic and Probabilities (London: Walton and Maberly, 1854). Internet Archive Google/Harvard scan. https://archive.org/details/aninvestigation00boolgoog"
    url: "https://archive.org/details/aninvestigation00boolgoog"
    accessed: 2026-10-24
    source_quality: "primary / own words"
    reliability_note: "Library scan of the first edition (page images of the work as issued = primary facsimile). D1: print pp. 159, 217–218, 423–424 rendered from the PDF and OCR-checked; earlier create-pass OCR-only note superseded for those pages."
    used_for: [basics, worldview, lane_b, timing]
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "George Boole"
    citation: "Boole, George. The Claims of Science, especially as founded in its Relations to Human Nature (lecture, 1851). Reprinted in Studies in Logic and Probability (ed. R. Rhees; Open Court / Dover reprints). Quotes verified via Wikiquote 'George Boole' (Governor / Supreme Intelligent Cause); Google Books id BAlcAAAAQAAJ notes p. 24 for the Governor passage. Full page images of the 1851 pamphlet not recovered this pass (IA Studies borrow-only)."
    url: "https://en.wikiquote.org/wiki/George_Boole"
    accessed: 2026-10-25
    source_quality: "primary / own words"
    reliability_note: "Own lecture; access this pass via Wikiquote transcription + bibliographic pointer to Studies reprint / Google Books BAlcAAAAQAAJ. Not a page-image read of the 1851 printing."
    used_for: [worldview]
  - id: S6
    type: primary
    kind: "published work by the subject"
    author: "George Boole"
    citation: "Boole, George. The Claims of Science, especially as founded in its Relations to Human Nature (1851). In Studies in Logic and Probability, ed. R. Rhees. Internet Archive dli.scoerat.5189studiesinlogicandprobability (djvu.txt); Claims section ~pp. 187– of the Studies reprint."
    url: "https://archive.org/details/dli.scoerat.5189studiesinlogicandprobability"
    accessed: 2026-10-25
    source_quality: "primary / own words"
    reliability_note: "Own 1851 lecture in collected Studies; IA djvu OCR read this pass for fixed/invariable laws, uniform successions, constancy of nature (B). Distinct from Wikiquote S5 access path for Governor/Cause (A)."
    used_for: [worldview]
  - id: S3
    type: secondary
    kind: "database"
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-10-19
    source_quality: "study roster"
    reliability_note: "Study's own roster."
    used_for: [review]
  - id: S4
    type: tertiary
    kind: "encyclopedia"
    author: "Wikipedia contributors"
    citation: "Wikipedia. 'George Boole.' EN (Religious views section). https://en.wikipedia.org/wiki/George_Boole"
    url: "https://en.wikipedia.org/wiki/George_Boole"
    accessed: 2026-10-24
    source_quality: "reference entry"
    reliability_note: "P50 dual-bio with MacTutor (S1) for baptism / CoE heritage and for pointers to Claims of Science / MacHale 'agnostic deist' label only. Not used to score worldview axes. MacHale label not used as support for DEISM."
    used_for: [childhood, heritage, worldview]
---

## Summary

George Boole (1815–1864), logician and mathematician [S1]. Draft D1: DEISM (0.5, alt CHRIST); A 1 / B 3 at 0.7 (support single); mid_basin true. Plotted dark hollow.

## Life and work

Lincoln; Queen's College, Cork [S1].

## Contribution and impact

Algebra of logic [S1].

## Childhood and education

Shoemaker's son; baptized Church of England [S1, S4].

## Adult working worldview

Author of Nature; uniformity / constancy of law; Ch. XIII natural religion with revelation set apart [S2]. Primary DEISM 0.5; A 1 / B 3 @0.7; mid true.

## Heritage (context only)

English; CoE baptism [S1, S4].

## Timing

1854, age 39 [S1].

## Lane B notes (labeled belief model)

Everything in this section is Lane B: labeled belief, not a finding. No data.

## Open questions

- Claims of Science 1851; MacHale letters.

## Research log

- 2026-10-19: Read MacTutor; Laws of Thought (1854) OCR.
- 2026-10-24 (D1): Page images pp. 159, 217–218, 423–424; Ch. XIII; Wikipedia religious-views pointers. Scores lifted as above.
