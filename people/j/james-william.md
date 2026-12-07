---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 4
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, stage 3 batch AB1)"
  model_used: "Grok Bot executor agent; web search plus direct reads of the cited pages"
  collected_on: 2026-10-19
  last_updated: 2026-12-07
  change_log:
    - {date: 2026-12-07, by: "Grok Bot", summary: "Schema 1.4: contribution.primary_domain, contribution.era_bucket, and religion_conformity filled from the unmerged drafts (#6, #7, #8). Lane A labels only. LIO scores unchanged."}
    - {date: 2026-10-25, by: "Grok Bot", summary: "Perpetual deepen: opened Human Immortality (1898, IA humanimmortalit00jame) as S7 — within span. Own endorsement that some psychical phenomena including 'providential leadings in answer to prayer' and 'instantaneous healings' are facts; transmission theory allows 'exceptional waves' / power from without. Add S7 to B value cites; clear exclusive S1 from P35 alt cites (note retained) → B support single→corroborated (beside Varieties Postscript S3). A already corroborated → faded hollow→filled. Certainty stays 0.5 (named alt 3). Chart-moving YES (fill). No figures/; no fallacy_catalog."}
    - {date: 2026-10-24, by: "Grok Bot", summary: "Deepen D1 (queue #213/228, F 3, rank 226). Goals: firm A and B from Varieties / Will to Believe / letters; pragmatism/pluralism may keep A mixed; do not force plot; P20/P38 if agnostic. Opened Varieties Postscript (S3 Wikisource/Gutenberg): own piecemeal supernaturalism; transmundane energies / God produce immediate effects in nature; larger power other and continuous; rejects popular Christianity and scholastic theism. Will to Believe (S4): Reflex Action theism (God as mental personality / Thou; ultimate opacity); Will to Believe essay refuses agnostic veto. Pragmatism lecture VIII (S5): hypothesis of God works / not an atheistic system. Wikipedia dual-bio (S6). A BELOW_THRESHOLD → 2 @ 0.5 written_profession, support corroborated (S3+S4), alt 1. B 3 @ 0.5 single → 2 @ 0.5 written_profession (piecemeal miracles/providence as live), support single, alt 3 (P35 working-science). primary_system BELOW_THRESHOLD → PRAG @ 0.5 written_profession (alt PANENT). Not AGNOS (P20/P38): he adopts the God hypothesis and refuses agnostic rules. mid_basin stays BELOW_THRESHOLD (A 2 between branches; both @ 0.5). Chart-moving YES: not plotted → faded hollow at next refresh (A corroborated, B single → hollow; both faded @ 0.5). No fallacy_catalog; figures/ untouched. Draft, not reviewed."}
    - {date: 2026-10-20, by: "Grok Bot", summary: "AB1 audit fixes: 'ultimate opacity' quote dated 1881 (reprinted 1897), before the span (no score change). RQ-AB1-1, v8's call on the auditor's advice: scientist under the P35 theories-of-mind addendum, B 3 at 0.5, alt 4; 'piecemeal supernaturalism' (Varieties postscript) noted as a B 2 lead. Still not plotted (A BELOW_THRESHOLD)."}
    - {date: 2026-10-20, by: "Grok Bot", summary: "Record created (stage 3 batch AB1, order P32: F 3, rank 226). Source: SEP 'William James' (Russell Goodman, 2021, read in full). Lasting: The Principles of Psychology (1890), which 'influenced generations of thinkers in Europe and America' (S1), and Pragmatism (1907), 'influential', in the 'pragmatist tradition that he founded (along with Charles Peirce)' (S1). Span 1890–1907, age 48. Worldview: he advocated a 'theism' positing 'an ultimate opacity in things' ('Reflex Action and Theism', 1881, reprinted 1897) and wrote 'if the hypothesis of God works satisfactorily in the widest sense of the word, it is true' (Pragmatism, 1907); S1: he 'oscillated' between a naturalistic 'Science of Religion' and 'an altogether supernatural domain'. primary_system BELOW_THRESHOLD (theistic and pragmatist leads); A BELOW_THRESHOLD; mid_basin BELOW_THRESHOLD. B 3 at 0.5, alt 4 (P35; RQ-AB1-1). Not plotted. Draft, not reviewed."}

identity:
  id: james-william
  display_name: "William James"
  roster:
    canonical_name: "William James"
    rank: 226
    F: 3
    models: [Claude, DeepSeek, Grok]
    band: "core (3–4)"
    status: "core"
    field: "psychology"
    field_bucket: "psychology / neuroscience"
  full_name: {value: "William James", certainty: 0.7, cites: [{source: S1, locator: "1. Chronology"}, {source: S6, locator: "lead"}], how_known: "SEP + Wikipedia dual-bio (P50)."}
  native_name: {value: "William James", certainty: 0.7, cites: [{source: S1, locator: "1. Chronology"}], how_known: "SEP."}
  aliases: []

basics:
  birth:
    date: {value: "1842-01-11", certainty: 0.7, cites: [{source: S6, locator: "lead"}, {source: S1, locator: "1. Chronology"}], how_known: "Wikipedia dual-bio full date; SEP year 1842."}
    place: {value: "New York City", modern_name: "New York City, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "1. Chronology"}], how_known: "SEP."}
  death:
    date: {value: "1910-08-26", certainty: 0.7, cites: [{source: S6, locator: "lead"}, {source: S1, locator: "1. Chronology"}], how_known: "Wikipedia dual-bio full date; SEP year 1910."}
    place: {value: "Chocorua, New Hampshire", modern_name: "Chocorua, New Hampshire, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "1. Chronology"}], how_known: "SEP: 'at summer home in Chocorua, New Hampshire'."}
  first_lasting_contribution_year: {value: 1890, certainty: 0.7, cites: [{source: S1, locator: "opening; 3"}], how_known: "The Principles of Psychology (1890) (S1); P30 publication."}
  era_bucket: {value: "1850 to 1949", certainty: 1.0, cites: [{source: S1, locator: "opening"}], how_known: "1890 (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "1. Chronology"}], how_known: "United States (P3)."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "1. Chronology"}], how_known: "Harvard."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "As recorded."}
  languages_of_work: {value: ["English"], certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "English."}
  occupations: {value: ["psychologist", "philosopher", "physiologist"], certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "SEP."}

contribution:
  primary_domain: psychology
  era_bucket: 19c
  fields: {value: ["psychology", "philosophy"], certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "SEP."}
  lasting_original_contributions:
    - {value: "The Principles of Psychology", year: 1890, kind: "work", lasting: "'has given us such ideas as \"the stream of thought\"'; it 'influenced generations of thinkers in Europe and America, including Edmund Husserl, Bertrand Russell, John Dewey, and Ludwig Wittgenstein' (S1)", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "1890 (S1)."}
    - {value: "Pragmatism (with Peirce, founder of the pragmatist tradition)", year: 1907, kind: "work", lasting: "'his influential Pragmatism (1907)'; 'the pragmatist tradition that he founded (along with Charles Peirce)' (S1)", certainty: 0.7, cites: [{source: S1, locator: "opening; 6"}, {source: S5, locator: "Lecture VIII"}], how_known: "1907 (S1; S5)."}
  evidence_of_impact:
    - {value: "Husserl incorporated his notions of the 'fringe' and 'halo'; Russell's Analysis of Mind is indebted to him", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S1, locator: "6"}], how_known: "SEP."}
  major_works:
    - {value: "The Will to Believe and Other Essays", year: 1897, kind: "book", certainty: 0.7, cites: [{source: S1, locator: "4"}, {source: S4, locator: "title page"}], how_known: "SEP; Gutenberg."}
    - {value: "The Varieties of Religious Experience", year: 1902, kind: "book", certainty: 0.7, cites: [{source: S1, locator: "5"}, {source: S3, locator: "Postscript"}], how_known: "SEP; Wikisource/Gutenberg. Not listed as lasting under roster wording (create-pass)."}
    - {value: "A Pluralistic Universe", year: 1909, kind: "book", certainty: 0.7, cites: [{source: S1, locator: "6"}], how_known: "SEP. After span end 1907."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Founder of American psychology and pragmatism (S1).", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "SEP."}

childhood:
  family_religion: {value: "Swedenborgian (father Henry James Sr., independent / non-ecclesiastical)", certainty: 0.5, cites: [{source: S6, locator: "Early life"}, {source: S1, locator: "1. Chronology"}], how_known: "Father was a Swedenborgian theologian who rejected organized New Church affiliation (S6; create-pass SEP silent on creed). Not William's own affiliation."}
  family_religious_practice: {value: UNKNOWN, how_known: "Household practice not detailed in sources read (P19)."}
  parents_and_household:
    - {value: "First child of Henry James (Sr.) and Mary Walsh James; brother of the novelist Henry James and of Alice James", role: "family", certainty: 0.7, cites: [{source: S1, locator: "1. Chronology"}, {source: S6, locator: "Early life"}], how_known: "SEP; Wikipedia dual-bio."}
  household_circumstances: {value: UNKNOWN, how_known: "Not stated beyond wealthy / itinerant European schooling (P19)."}
  schooling:
    - {value: "Tutors and schools in New York, Geneva, Paris, Boulogne; Lawrence Scientific School (1861) and Harvard Medical School (from 1864)", certainty: 0.7, cites: [{source: S1, locator: "1. Chronology"}], how_known: "SEP."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated (P19)."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated (P19)."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated (P19)."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1890–1907", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "Equals timing.major_work_period."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "Religious hypotheses may be live options that science has not ruled out; faith may be tested by working consequences (Will to Believe; Pragmatism). Piecemeal supernaturalism holds that ideal/divine influences can enter particular natural facts (Varieties Postscript).", certainty: 0.5, cites: [{source: S4, locator: "Will to Believe, §§VIII–X"}, {source: S5, locator: "Lecture VIII"}, {source: S3, locator: "Postscript"}], how_known: "Own published essays during the span."}
  primary_system:
    value: PRAG
    basis: written_profession
    certainty: 0.5
    cites: [{source: S5, locator: "Lecture VIII (Pragmatism and Religion)"}, {source: S1, locator: "opening; 6"}, {source: S3, locator: "Postscript"}]
    how_known: "Founder (with Peirce) of the pragmatist tradition; lasting Pragmatism (1907) inside the span (S1; S5). Own: 'if the hypothesis of God works satisfactorily in the widest sense of the word, it is true'; 'exempt my own pragmatism from the charge of being an atheistic system' (S5). Capped at 0.5: named alt PANENT; PRAG as system leaves A open among members (P44b); religious metaphysics is pluralistic / piecemeal-supernaturalist more than a school creed."
    rationale: "Pragmatism as his owned method and lasting contribution, explicitly applied to the God-hypothesis and denied to be atheistic (S5). Not CLASS_THEISM: he rejects scholastic theism (S3). Not CHRIST: inability to accept popular Christianity (S3). Not AGNOS: refuses agnostic rules for truth-seeking and adopts the God hypothesis (S4; S3; P20/P38 do not apply)."
    note: "PANENT kept as named alternative for the continuous larger-power metaphysics (S3), not as a second published system (P29)."
  secondary_system: {value: UNKNOWN, how_known: "One system (P29). PANENT is the named alternative on primary, not a second code."}
  candidate_codes_considered:
    - {code: PRAG, reason: "Adopted at 0.5: founded tradition; Pragmatism 1907 lasting; own God-hypothesis working-truth claim (S5)."}
    - {code: PANENT, reason: "Named alternative: Varieties larger power 'beyond each man and in a fashion continuous with him' / transmundane energies affecting nature (S3) — includes-and-exceeds lean. Not primary: he leaves open polytheism / finite gods and rejects scholastic theism; not a settled panentheist creed."}
    - {code: CLASS_THEISM, reason: "Rejected: 'inability to accept ... scholastic theism' (S3 Postscript)."}
    - {code: CHRIST, reason: "Rejected: 'inability to accept either popular Christianity or scholastic theism' (S3)."}
    - {code: AGNOS, reason: "Rejected (P20/P38): he refuses 'agnostic rules for truth-seeking' (S4 Will to Believe) and adopts piecemeal supernaturalism / God hypothesis (S3; S5)."}
    - {code: PANT, reason: "Rejected: Reflex Action insists subject and Divinity are numerically two (S4); Varieties power is other as well as continuous."}
  lio_axes:
    A_locus:
      value: 2
      basis: written_profession
      certainty: 0.5
      support: corroborated
      cites: [{source: S3, locator: "Postscript (larger power continuous; transmundane energies; God if you will)"}, {source: S4, locator: "Reflex Action and Theism, WB pp. 122, 134–136 (God as mental personality; numerical otherness)"}, {source: S5, locator: "Lecture VIII (hypothesis of God works; higher form of experience)"}]
      how_known: "Own published Varieties (1902, inside span), Will to Believe / Reflex Action (1897 reprint of 1881; inside span as reprint and as adult evidence under P31), and Pragmatism (1907). Support corroborated (P48): S3 + S4 (+ S5) independently give a divine / Ideal reality that is other than the self yet continuous with experience. Certainty 0.5: named alt 1; pluralism / possible polytheism / 'God, if you will' hedges; pragmatic rather than ontological commitment."
      rationale: "Mixed (2): transcendent / other features (God as mental personality and Thou; 'radically other than the Divinity'; transmundane energies; deepest power in the universe — S4; S3) sit with immanent / continuous features (larger power 'in a fashion continuous with him'; communion with the Ideal; possible 'larger and more godlike self' — S3). Neither pole is stated as a limited exception. Named alternative: 1, if Reflex Action's numerical otherness and mental-personality essentials are read as leaning transcendent person. Not BELOW_THRESHOLD / AGNOS: he adopts the hypothesis and classifies himself among piecemeal supernaturalists (S3)."
      alternatives:
        - {value: 1, note: "Transcendent-person lean from Reflex Action essentials (mental personality; numerical otherness of God and worshipper).", cites: [{source: S4, locator: "WB pp. 122, 134–136"}]}
    B_cause:
      value: 2
      basis: written_profession
      certainty: 0.5
      support: corroborated
      cites: [{source: S3, locator: "Postscript (piecemeal supernaturalism; miracles and providential leadings; transmundane energies in natural world)"}, {source: S7, locator: "Human Immortality pp. 24–27 (providential leadings; instantaneous healings; exceptional waves)"}]
      how_known: "Two independent own works inside the span: Varieties Postscript (S3, 1902) and Human Immortality (S7, 1898 Ingersoll lecture). Both are direct statements on exception / influx into the natural world, so P35's working-science-only cap does not bind the value. Independent source ids → corroborated (P48). Certainty 0.5: named alt 3; hedged 'God, if you will'; lasting contribution is also lawful psychology (Principles)."
      rationale: "Scored on his account of nature (P6). Varieties: piecemeal / crasser supernaturalism 'admits miracles and providential leadings' and interpolates ideal influences among causal forces; transmundane energies 'produced immediate effects within the natural world' (S3). Human Immortality: to his own mind some psychical phenomena — including 'providential leadings in answer to prayer' and 'instantaneous healings' — are facts; transmission theory allows 'exceptional waves occasionally pouring over the dam' and a 'power from without' (S7). That is B 2: lawfulness with exceptions that are not limited (P27). Named alternative: 3, if B is taken only from working psychology science under P35 (Principles; RQ-AB1-1 scientist) with no own no-exception claim."
      alternatives:
        - {value: 3, note: "P35 working-science reading of Principles (scientist under theories-of-mind addendum; SEP S1 chronology/background). Alt would itself name 4 under P35. No exclusive alt cite — the disagreement is a reading rule over Principles, not a second primary that contests S3/S7.", cites: []}
    C_ledger: {value: UNKNOWN, how_known: "Immortality left open in Varieties Postscript; no scored reward/punishment ledger in sources read (P19)."}
    D_authority: {value: BELOW_THRESHOLD, how_known: "Will to Believe defends passional decision for religious hypotheses against a scientific evidence-veto (S4), and Pragmatism tests by working consequences (S5), but he does not rank revelation against observation as two domains (P27 D 2). Too indirect for a 0.5 score (P19)."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). Piecemeal prayerful-communion effects are personal regenerative claims, not a clear same-rules vs in-group-favor reading."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A_locus 2 sits between the P4 branches; both A and B are only at 0.5, under the test's 0.7 bar (§6, P19)."}
  statements:
    - text: "Notwithstanding my own inability to accept either popular Christianity or scholastic theism, I suppose that my belief that in communion with the Ideal new force comes into the world, and new departures are made here below, subjects me to being classed among the supernaturalists of the piecemeal or crasser type."
      cites: [{source: S3, locator: "Postscript"}]
      date: "1902"
      context: "Varieties of Religious Experience, Postscript; inside the 1890–1907 span."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-10-24
      note: "TODO: map Wikisource/Gutenberg Postscript to a printed Longmans 1902 page (P30 Gutenberg rule)."
    - text: "At these places at least, I say, it would seem as though transmundane energies, God, if you will, produced immediate effects within the natural world to which the rest of our experience belongs."
      cites: [{source: S3, locator: "Postscript"}]
      date: "1902"
      context: "Varieties Postscript; on prayerful communion / subliminal incursions."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-10-24
      note: "TODO: printed Longmans 1902 page check (P30)."
    - text: "All that the facts require is that the power should be both other and larger than our conscious selves. Anything larger will do, if only it be large enough to trust for the next step. It need not be infinite, it need not be solitary. It might conceivably even be only a larger and more godlike self, of which the present self would then be but the mutilated expression, and the universe might conceivably be a collection of such selves, of different degrees of inclusiveness, with no absolute unity realized in it at all."
      cites: [{source: S3, locator: "Postscript"}]
      date: "1902"
      context: "Varieties Postscript; pluralistic hypothesis kept open."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-10-24
      note: "TODO: printed Longmans 1902 page check (P30)."
    - text: "an ultimate opacity in things, of a dimension of being which escapes our theoretic control"
      cites: [{source: S4, locator: "Reflex Action and Theism, WB p. 143 (Gutenberg)"}]
      date: "1881"
      context: "'Reflex Action and Theism' (1881), reprinted in The Will to Believe, 1897; James discusses empirical theism's confession of opacity (via Renouvier)."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-10-24
      note: "Primary check against Gutenberg WB; TODO printed Longmans 1897 page (P30). Before first lasting year; counts under P31 (no documented change)."
    - text: "if the hypothesis of God works satisfactorily in the widest sense of the word, it is true. Now whatever its residual difficulties may be, experience shows that it certainly does work [...]. I firmly disbelieve, myself, that our human experience is the highest form of experience extant in the universe."
      cites: [{source: S5, locator: "Lecture VIII, Pragmatism and Religion"}]
      date: "1907"
      context: "Pragmatism, final lecture; lasting contribution year."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-10-24
      note: "TODO: printed Longmans 1907 page check (P30)."
    - text: "I cannot do so for this plain reason, that a rule of thinking which would absolutely prevent me from acknowledging certain kinds of truth if those kinds of truth were really there, would be an irrational rule."
      cites: [{source: S4, locator: "The Will to Believe, §X"}]
      date: "1896"
      context: "Will to Believe address (published New World June 1896; volume 1897); refusing agnostic evidence-veto for religious hypotheses."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-10-24
      note: "Blocks AGNOS / P38 path. TODO printed edition page (P30)."
    - text: "I refer to those obscure and exceptional phenomena reported at all times throughout human history… such phenomena, namely, as religious conversions, providential leadings in answer to prayer, instantaneous healings, premonitions, apparitions at time of death, clairvoyant visions or impressions, and the whole range of mediumistic capacities… if any of these things are facts, — and to my own mind some of them are facts, — we may not suppose that they can occur without preliminary brain-action."
      cites: [{source: S7, locator: "Human Immortality (1898) pp. 24–25"}]
      date: "1898"
      context: "Ingersoll Lecture, Human Immortality: Two Supposed Objections to the Doctrine; defending the transmission theory of consciousness."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-10-25
      note: "IA humanimmortalit00jame PDF/text."
    - text: "We need only suppose the continuity of our consciousness with a mother sea, to allow for exceptional waves occasionally pouring over the dam."
      cites: [{source: S7, locator: "Human Immortality (1898) p. 27"}]
      date: "1898"
      context: "Same lecture; exceptional influx under the transmission theory."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-10-25
  changes_over_life: []
  coder_notes: "D1 coder's calls: (1) Not AGNOS under P20/P38 — he adopts God hypothesis and refuses agnostic rules. (2) B moves from P35 3@0.5 to written_profession 2@0.5 because Postscript is an own law-and-exception statement; P35 alt kept. (3) A 2 mixed rather than 1 — continuous larger-power + possible polytheism balance Reflex Action otherness. (4) primary PRAG not PANENT — founded lasting tradition; PANENT alt for metaphysics. (5) Chart-moving YES to faded hollow — figures/ not refreshed. Letters unread this pass. 2026-10-25: Human Immortality (S7) corroborates B → faded filled."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond U.S. / Irish-Scots family leads unread in detail (P19)."}
  religious_heritage_by_birth: {value: "Swedenborgian household (father Henry James Sr.)", certainty: 0.5, cites: [{source: S6, locator: "Early life"}], how_known: "Wikipedia dual-bio; father Swedenborgian theologian. Not William's worldview code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated in sources read (P19)."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated (P19)."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1890–1907", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "The Principles (1890) to Pragmatism (1907), the first and last lasting items (P29, P30)."}
  age_at_first_lasting_contribution: {value: 48, certainty: 0.7, cites: [{source: S1, locator: "1. Chronology; opening"}], how_known: "1890 − 1842 = 48 (P30 year difference)."}
  first_evidence_of_lio_type_views: {value: "1881", certainty: 0.5, cites: [{source: S4, locator: "Reflex Action and Theism"}], how_known: "Reflex Action theism lecture 1881; Varieties Postscript 1902 is the firmer A/B statement."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "Varieties 1902 and Pragmatism 1907 fall inside 1890–1907; Will to Believe volume 1897 also inside. 1881 lecture is before first lasting year but reprinted 1897.", certainty: 0.7, cites: [{source: S3, locator: "Postscript"}, {source: S5, locator: "Lecture VIII"}, {source: S4, locator: "title page"}], how_known: "Publication years."}
  worldview_during_major_work: {value: "PRAG (0.5); A 2 / B 2 both @ 0.5", certainty: 0.5, cites: [{source: S3, locator: "Postscript"}, {source: S5, locator: "Lecture VIII"}], how_known: "Axes and primary from span publications."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "Psychology and philosophy (S1).", certainty: 0.5, cites: [{source: S1, locator: "text"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "Not applicable."}
  circle_present: {value: "unclear", rationale: "Not assessed.", certainty: 0.5, cites: [{source: S1, locator: "text"}], how_known: "Coder's reading."}
  reading: "Belief model only. Piecemeal supernaturalism and pragmatist God-hypothesis are Lane A."
  notes: "H1 not tested."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "Varieties postscript: he cannot accept popular Christianity or scholastic theism, and he affirms communion with the Ideal and piecemeal supernaturalism. No church is stated."
    cites: [{source: S3, locator: "Postscript"}]
  conformity_pressure:
    level: unknown
    evidence: "Sources read do not document a sanction or a legal protection for religious dissent."
  practice_gap:
    gap: aligned
    evidence: "Pragmatism and the postscript both claim that God-hypothesis. Rejecting popular Christianity is part of that stance, not a second affiliation."
    cites: [{source: S5, locator: "Lecture VIII, Pragmatism and Religion"}]
institutions:
  - {value: "Harvard University", role: "instructor in physiology and psychology; professor of philosophy", years: "1873–1907", kind: "university", certainty: 0.5, cites: [{source: S1, locator: "1. Chronology"}], how_known: "SEP chronology; end year is the coder's reading."}
collaborators:
  - {value: "Charles Sanders Peirce", relation: "collaborator", note: "co-founder of pragmatism", certainty: 0.7, cites: [{source: S1, locator: "6"}], how_known: "SEP."}
  - {value: "Louis Agassiz", relation: "teacher", note: "Amazon expedition 1865", certainty: 0.7, cites: [{source: S1, locator: "1. Chronology"}], how_known: "SEP."}

review:
  roster_status_reason: {value: "Core in v8 (F 3).", certainty: 0.7, cites: [{source: S2, locator: "roster.csv, rank 226"}], how_known: "Study roster."}
  controversies: []
  data_quality_flags:
    - "Scientist under the P35 theories-of-mind addendum (RQ-AB1-1); B now written_profession 2 with P35 as alt."
    - "Deepen D1: A corroborated @ 0.5; B single @ 0.5; primary PRAG @ 0.5."
  open_questions:
    - "Printed Longmans page-checks for Varieties Postscript, Will to Believe, Pragmatism (P30 Gutenberg TODOs)."
    - "Letters (Perry / Skrupskelis editions) unread."
    - "A Pluralistic Universe (1909, after span) unread for change-of-view check."
    - "If a second independent source states the same miracle/providence claim as Varieties Postscript, B support can become corroborated (fill cue)."

sources:
  - id: S1
    type: tertiary
    kind: "encyclopedia"
    author: "Russell Goodman"
    citation: "Goodman, Russell. 'William James.' Stanford Encyclopedia of Philosophy (substantive revision 3 November 2021). https://plato.stanford.edu/entries/james/"
    url: "https://plato.stanford.edu/entries/james/"
    accessed: 2026-10-19
    source_quality: "reference entry"
    reliability_note: "Signed encyclopedia entry, read in full."
    used_for: [identity, basics, contribution, childhood, worldview, timing, institutions, collaborators]
  - id: S2
    type: secondary
    kind: "database"
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-10-19
    source_quality: "study roster"
    reliability_note: "Study's own roster."
    used_for: [review]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "William James"
    year: 1902
    citation: "James, William. The Varieties of Religious Experience: A Study in Human Nature. New York / London: Longmans, Green, 1902. Postscript read via Wikisource and Project Gutenberg ebook #621 (accessed 2026-10-24)."
    url: "https://en.wikisource.org/wiki/The_Varieties_of_Religious_Experience/Postscript"
    accessed: 2026-10-24
    source_quality: "primary / own words"
    reliability_note: "Public-domain primary; Wikisource/Gutenberg used this pass. Each statement carries a TODO to map to printed Longmans 1902 pages (P30)."
    used_for: [contribution, worldview, timing]
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "William James"
    year: 1897
    citation: "James, William. The Will to Believe and Other Essays in Popular Philosophy. New York: Longmans, Green, 1897. Includes 'The Will to Believe' (1896) and 'Reflex Action and Theism' (1881). Project Gutenberg ebook #26659 (accessed 2026-10-24)."
    url: "https://www.gutenberg.org/files/26659/26659-h/26659-h.htm"
    accessed: 2026-10-24
    source_quality: "primary / own words"
    reliability_note: "Public-domain primary via Gutenberg; TODO printed Longmans 1897 page-checks (P30)."
    used_for: [worldview, timing]
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "William James"
    year: 1907
    citation: "James, William. Pragmatism: A New Name for Some Old Ways of Thinking. New York: Longmans, Green, 1907. Lecture VIII 'Pragmatism and Religion' read via Project Gutenberg ebook #5116 (accessed 2026-10-24)."
    url: "https://www.gutenberg.org/files/5116/5116-h/5116-h.htm"
    accessed: 2026-10-24
    source_quality: "primary / own words"
    reliability_note: "Public-domain primary via Gutenberg; TODO printed Longmans 1907 page-check (P30)."
    used_for: [contribution, worldview, timing]
  - id: S6
    type: tertiary
    kind: encyclopedia
    author: "Wikipedia contributors"
    citation: "Wikipedia. 'William James.' English Wikipedia. Dual-biography use only (P50)."
    url: "https://en.wikipedia.org/wiki/William_James"
    accessed: 2026-10-24
    source_quality: "other"
    reliability_note: "P50 dual-bio / heritage dates only; not used for worldview axis scores."
    used_for: [identity, basics, childhood, heritage]
  - id: S7
    type: primary
    kind: "published work by the subject"
    author: "William James"
    citation: "James, William. Human Immortality: Two Supposed Objections to the Doctrine (Ingersoll Lecture, 1897/1898). Boston: Houghton, Mifflin, 1898. Internet Archive humanimmortalit00jame."
    url: "https://archive.org/details/humanimmortalit00jame"
    accessed: 2026-10-25
    source_quality: "primary / own words"
    reliability_note: "Own published lecture within span; IA PDF OCR read this pass for providential leadings / exceptional waves (B)."
    used_for: [worldview]
---

## Summary

William James (1842–1910), psychologist and philosopher [S1]. Deepen D1: primary_system PRAG @ 0.5; A 2 @ 0.5 corroborated; B 2 @ 0.5 single (piecemeal supernaturalism); mid_basin BELOW_THRESHOLD. Chart cue at next refresh: faded hollow.

## Life and work

New York; Europe; Harvard [S1].

## Contribution and impact

Principles 1890; Pragmatism 1907 [S1; S5]. Varieties 1902 is major worldview evidence, not a listed lasting item [S1; S3].

## Childhood and education

Swedenborgian father Henry James Sr.; Lawrence Scientific School; Harvard Medical School [S1; S6].

## Adult working worldview

Piecemeal supernaturalist pragmatist: adopts God hypothesis as working truth; transmundane energies may affect natural particulars; larger power other and continuous; rejects popular Christianity and scholastic theism [S3; S4; S5]. A 2; B 2; PRAG @ 0.5.

## Heritage (context only)

Swedenborgian household (father); not William's code [S6].

## Timing

Lasting span 1890–1907, age 48 [S1]. LIO-type views during major work (Varieties 1902; Pragmatism 1907) [S3; S5].

## Lane B notes (labeled belief model)

Everything in this section is Lane B: labeled belief, not a finding. Psychology/philosophy; H1 not tested.

## Open questions

- Printed Longmans page-checks; letters; Pluralistic Universe 1909; second source for B corroboration.

## Research log

- 2026-10-24: Deepen D1. Varieties Postscript (S3); Will to Believe / Reflex Action (S4); Pragmatism VIII (S5); Wikipedia dual-bio (S6). A 2 corroborated; B 2 single; PRAG @ 0.5.
- 2026-10-20: AB1 audit fixes (opacity date; RQ-AB1-1 scientist B).
- 2026-10-20: Read SEP (Goodman).
