---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 4
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, stage 3 batch AA6)"
  model_used: "Grok Bot executor agent; web search plus direct reads of the cited pages"
  collected_on: 2026-10-19
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read Kuhn's account of the Closer to Truth interviews. Minsky says that unless one says how God works, saying that God exists explains nothing. That is a remark about explanation. It does not say whether physical events have exceptions. B stays unknown. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-07, by: "Grok Bot", summary: "Schema 1.4: contribution.primary_domain, contribution.era_bucket, and religion_conformity filled from the unmerged drafts (#6, #7, #8). Lane A labels only. LIO scores unchanged."}
    - {date: 2026-10-24, by: "Grok Bot", summary: "Deepen pass D1 (queue #192, F 3, rank 204). Hunt: primary interview/own words for ATHE/A; B only if P16. Opened: Society of Mind §4.3 Soul (S8; copyright 1985/1986, lasting item year 1985); Kuhn Space.com tribute 4 Mar 2016 (S6) and HuffPost 29 Jan 2016 (S7) printing first-person CTT lines (1999 panel + ~2006–07 MIT one-on-one; Kuhn: all quotes from CTT); videodb CTT ep. 1613 caption transcript cross-check; Wikipedia EN (S5, P50 dual bio with S1); Lederman/Scheppler Portraits 2001 via Wikipedia cite (S9) 'confirmed atheist' + religion contagious-disease quote. No first-person 'I am an atheist' / 'I do not believe in God' found (Celebrity Atheist List, Edge Emotion Universe 2002, searches). Coding: primary UNKNOWN→ATHE @0.5 recorded_interview (P8; alt BELOW — no self-label; after-span CTT + named alt); A UNKNOWN→4 @0.5 (interview; alt BELOW — God-doesn't-explain / soul-creator rejection without clean locus denial; P38-style); B stays UNKNOWN (not scientist as listed P30/P33; RQ-AA3-1 McCarthy; no P16 nature-order — do not force B from AI/mind theory); D UNKNOWN→4 @0.5 (interview: faith vs critical thinking; religion teaches not to ask); C/E UNKNOWN; mid UNKNOWN→BELOW_THRESHOLD (A 4 only at 0.5). Heritage Jewish filled (S5). P47 on S1–S9. Chart-moving NO (still unplottable; B UNKNOWN). No fallacy_catalog. No figures/. Draft, not reviewed."}
    - {date: 2026-10-19, by: "Grok Bot", summary: "Record created (stage 3 batch AA6, order P32: F 3, rank 204). Sources: MIT News obituary (2016, read in full) and Patrick Winston's CSAIL obituary (read in full). Lasting work: co-founding the MIT AI Laboratory (1959, S1), which with his early papers 'firmly established Minsky as one of the founders of Artificial Intelligence' (S2); the Theory of Frames (mid-1970s), with 'high impact on Artificial Intelligence as an emerging engineering discipline' (S2), dated 1 June 1974 by MIT AI Memo 306 (S4), 0.7; The Society of Mind (1985), 'considered a seminal exploration of intellectual structure and function' (S1). Span 1959–1985, age 32. Not a scientist as listed, following McCarthy (RQ-AA3-1; confirmed for Minsky on the AA6 audit, v8's call): an institution, a knowledge-representation scheme and a theory of mind's architecture make no testable claim about nature as listed. Worldview: no own words read; lead ATHE (secondary web summaries of a Closer To Truth interview, not read). primary_system UNKNOWN; A UNKNOWN; B UNKNOWN; mid_basin UNKNOWN. Not plotted. Draft, not reviewed."}

identity:
  id: minsky-marvin
  display_name: "Marvin Minsky"
  roster:
    canonical_name: "Marvin Minsky"
    rank: 204
    F: 3
    models: [Claude, DeepSeek, GPT]
    band: "core (3–4)"
    status: "core"
    field: "computer science"
    field_bucket: "computer science / AI"
  full_name: {value: "Marvin Lee Minsky", certainty: 1.0, cites: [{source: S1, locator: "text"}, {source: S5, locator: "infobox / lead"}], how_known: "MIT News + Wikipedia EN (P50 dual bio)."}
  native_name: {value: "Marvin Minsky", certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "MIT News."}
  aliases:
    - {name: "Marvin-Minsky", kind: "roster alias"}

basics:
  birth:
    date: {value: "1927-08-09", certainty: 1.0, cites: [{source: S1, locator: "text"}, {source: S5, locator: "infobox"}], how_known: "MIT News + Wikipedia EN."}
    place: {value: "New York City", modern_name: "New York City, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S2, locator: "text"}, {source: S5, locator: "infobox"}], how_known: "Winston; Wikipedia; MIT News: 'A native New Yorker'."}
  death:
    date: {value: "2016-01-24", certainty: 1.0, cites: [{source: S1, locator: "text"}, {source: S5, locator: "infobox"}], how_known: "MIT News + Wikipedia EN."}
    place: {value: "Boston, Massachusetts", modern_name: "Boston, Massachusetts, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "text"}, {source: S5, locator: "Death"}], how_known: "MIT News: Brigham and Women's Hospital; Wikipedia agrees Boston."}
  first_lasting_contribution_year: {value: 1959, certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "Co-founded the AI Laboratory 'the following year' after joining MIT in 1958 (S1)."}
  era_bucket: {value: "1950 on", certainty: 1.0, cites: [{source: S1, locator: "text"}], how_known: "1959 (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "USA (P3)."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "MIT."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "As recorded."}
  languages_of_work: {value: ["English"], certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "English books."}
  occupations: {value: ["computer scientist", "mathematician", "professor"], certainty: 0.7, cites: [{source: S1, locator: "text"}, {source: S5, locator: "lead"}], how_known: "MIT News + Wikipedia."}

contribution:
  primary_domain: computer_science
  era_bucket: 20c_late
  fields: {value: ["artificial intelligence", "computer science", "cognitive science"], certainty: 0.7, cites: [{source: S1, locator: "text"}, {source: S5, locator: "lead"}], how_known: "MIT News + Wikipedia."}
  lasting_original_contributions:
    - {value: "MIT Artificial Intelligence Laboratory (co-founded with John McCarthy)", year: 1959, kind: "institution", lasting: "with his early work, 'firmly established Minsky as one of the founders of Artificial Intelligence' (S2); now CSAIL (S1)", certainty: 0.7, cites: [{source: S1, locator: "text"}, {source: S2, locator: "text"}], how_known: "MIT News: 1959; Winston: 'late 1950s', as the AI Group."}
    - {value: "Theory of Frames ('A Framework for Representing Knowledge')", year: 1974, kind: "theory", lasting: "'had high impact on Artificial Intelligence as an emerging engineering discipline: the popular expert-system shells ... all offered tools for ... frames' (S2)", certainty: 0.7, cites: [{source: S2, locator: "text"}, {source: S4, locator: "title page; abstract"}], how_known: "MIT AI Memo 306, issued 1 June 1974 (S4); the memo calls it 'a partial theory of thinking'."}
    - {value: "The Society of Mind", year: 1985, kind: "work", lasting: "'considered a seminal exploration of intellectual structure and function' (S1)", certainty: 0.7, cites: [{source: S1, locator: "text"}, {source: S2, locator: "text"}], how_known: "MIT News and Winston: 1985 (copyright notice 1985/1986; trade pub often listed 1986)."}
  evidence_of_impact:
    - {value: "A.M. Turing Award (1969)", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "text"}, {source: S5, locator: "Awards"}], how_known: "MIT News + Wikipedia."}
  major_works:
    - {value: "First neural network simulator (SNARC)", year: 1951, kind: "device", certainty: 0.7, cites: [{source: S1, locator: "text"}, {source: S5, locator: "Contributions"}], how_known: "MIT News; Wikipedia SNARC."}
    - {value: "The Emotion Machine", year: 2006, kind: "book", certainty: 0.7, cites: [{source: S1, locator: "text"}, {source: S5, locator: "Books"}], how_known: "MIT News + Wikipedia."}
  honours:
    - {value: "A.M. Turing Award", year: 1969, certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "MIT News."}
    - {value: "Japan Prize", year: 1990, certainty: 0.7, cites: [{source: S1, locator: "text"}, {source: S5, locator: "Awards"}], how_known: "MIT News; Wikipedia supplies year."}
  definition_fit: {value: "clearly meets", rationale: "One of the founders of AI (S2, S5).", certainty: 0.7, cites: [{source: S2, locator: "text"}], how_known: "Winston."}

childhood:
  family_religion: {value: "Jewish family (mother a Zionist activist); not a creed statement for adult worldview", certainty: 0.7, cites: [{source: S5, locator: "Early life and education"}], how_known: "Wikipedia EN. Heritage only — never a worldview code."}
  family_religious_practice: {value: UNKNOWN, how_known: "No household liturgy detail in sources read."}
  parents_and_household:
    - {value: "Mother Fannie (Reiser), Zionist activist; father Henry, eye surgeon; New York Jewish household", role: "family", certainty: 0.7, cites: [{source: S5, locator: "Early life and education"}], how_known: "Wikipedia EN."}
  household_circumstances: {value: UNKNOWN, how_known: "Not stated beyond parents' occupations (S5)."}
  schooling:
    - {value: "Ethical Culture Fieldston School; Bronx High School of Science; Phillips Academy (Andover); Harvard (AB mathematics 1950); Princeton (PhD mathematics 1954)", certainty: 0.7, cites: [{source: S2, locator: "text"}, {source: S1, locator: "text"}, {source: S5, locator: "Early life and education"}], how_known: "Winston; MIT News; Wikipedia."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated beyond later math PhD."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: ["English"], certainty: 0.5, cites: [{source: S5, locator: "Early life"}], how_known: "Inferred US upbringing."}
  notable_events:
    - {value: "U.S. Navy service 1944–1945 before returning to education", certainty: 0.7, cites: [{source: S5, locator: "Early life and education"}], how_known: "Wikipedia."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1959–1985", certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "Equals timing.major_work_period."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "Religion / theology 'basically incompatible with science' because it teaches not to ask how God works; faith skill means one is 'not so good at critical thinking' (CTT; S6, S7).", certainty: 0.5, cites: [{source: S6, locator: "trouble with religion; faith and critical thinking"}, {source: S7, locator: "EXISTENCE OF GOD"}], how_known: "(interview) Own words in Closer To Truth as printed by Kuhn (P8). After span → 0.5."}
  primary_system:
    value: ATHE
    basis: recorded_interview
    certainty: 0.5
    cites: [{source: S6, locator: "strong atheist; Unless you say how God works"}, {source: S7, locator: "EXISTENCE OF GOD / Pascal inverted"}, {source: S9, locator: "confirmed atheist; contagious mental disease"}]
    how_known: "(interview) CTT own words via Kuhn tributes (S6, S7) plus Lederman secondary 'confirmed atheist' with religion-as-disease quote (S9). No first-person 'I am an atheist' found this pass."
    rationale: "Positive naturalism / no-gods working stance: soul and creator-gift demeaning; God-exists explains nothing unless how God works; religion infectious / guarantees death; Kuhn (who recorded him) calls him a strong atheist; Lederman 'confirmed atheist'. Alternative BELOW_THRESHOLD: no self-label 'atheist' and God lines are epistemic/anti-explanatory rather than 'there is no God'. Cap 0.5 (after-span interview + named alt; McCarthy/Hinton/Berners-Lee pattern)."
    alternatives:
      - {value: BELOW_THRESHOLD, note: "No first-person atheist self-label; Society of Mind Soul rejects soul/essence without denying God by name.", cites: [{source: S8, locator: "§4.3 The Soul"}, {source: S6, locator: "Unless you say how God works"}]}
  secondary_system: {value: UNKNOWN, how_known: "None."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Coded at 0.5 (interview): CTT anti-God-as-explanation + Kuhn/Lederman atheist characterizations."}
    - {code: AGNOS, reason: "Rejected as primary: he does not suspend; he treats God/soul talk as empty or demeaning. Kept only as soft alt under BELOW."}
    - {code: SECHUM, reason: "Rejected: no humanist-movement public identity."}
  lio_axes:
    A_locus:
      value: 4
      basis: recorded_interview
      certainty: 0.5
      cites: [{source: S6, locator: "Unless you say how God works; soul demeaning"}, {source: S7, locator: "Unless you say how God works"}, {source: S8, locator: "§4.3 spirits, souls, and essences"}]
      support: corroborated
      how_known: "(interview) CTT lines in S6/S7 plus in-span Society of Mind Soul (S8) against spirits/souls/essences. After-span interview ceiling / named alt → 0.5."
      rationale: "No God locus that does explanatory work: 'Unless you say how God works, saying that God exists doesn't explain anything'; creator-via-soul 'very demeaning'; 'old and fierce beliefs in spirits, souls, and essences' are 'insinuations that we're helpless to improve ourselves' (S8). Scored A 4 (LIO / no transcendent person). Alternative BELOW_THRESHOLD: no clean 'I do not believe in God' / 'there is no God' sentence (P38-style caution); God-doesn't-explain is epistemic."
      alternatives:
        - {value: BELOW_THRESHOLD, note: "Epistemic rejection of God-as-explanation and soul, without an explicit no-God profession.", cites: [{source: S6, locator: "Unless you say how God works"}, {source: S8, locator: "§4.3"}]}
    B_cause: {value: UNKNOWN, how_known: "Not a scientist as listed (P30, P33; RQ-AA3-1 McCarthy precedent): institution, frames, Society of Mind architecture make no testable claim about nature as listed. No P16 nature-order / exceptionless-law statement opened this pass. Edge 2002 conservation-law remarks and CTT 'physical world is everything we know' are ontology/simulation talk, not scored as B under standing deepen rule. Do not force B from AI work."}
    C_ledger: {value: UNKNOWN, how_known: "Not read for reward/punishment ledger."}
    D_authority:
      value: 4
      basis: recorded_interview
      certainty: 0.5
      cites: [{source: S6, locator: "faith and critical thinking; theology teaches not to ask"}, {source: S7, locator: "Do Science and Religion Conflict?"}]
      support: corroborated
      how_known: "(interview) CTT via Kuhn (S6, S7). Two source ids → corroborated (P48). After-span → 0.5."
      rationale: "Observation/reason over revelation: faith skill means one is 'not so good at critical thinking'; theology 'teaches you not to ask questions' and is 'basically incompatible with science'. Religion keeps no authority domain of its own in his working stance → D 4. Alt 3 if culture/religion still granted a temporary social-stability role."
      alternatives:
        - {value: 3, note: "He grants short-term social-stability uses of religion before condemning long-term effects.", cites: [{source: S7, locator: "short-term effects of religion"}]}
    E_scope: {value: UNKNOWN, how_known: "Not scored from mind/AI work alone; no same-rules-everywhere statement opened (P19)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A ≥ 3 branch reads A only (P10), but A 4 is scored only at 0.5 — under the 0.7 bar → BELOW_THRESHOLD (McCarthy pattern)."}
  statements:
    - text: >-
        People ask if machines can have souls. And I ask back whether souls can learn.
        It does not seem a fair exchange — if souls can live for endless time and yet
        not use that time to learn — to trade all change for changelessness. And that's
        exactly what we get with inborn souls that cannot grow: a destiny the same as
        death, an ending in a permanence incapable of any change and, hence, devoid of
        intellect. … What are those old and fierce beliefs in spirits, souls, and
        essences? They're all insinuations that we're helpless to improve ourselves.
      cites: [{source: S8, locator: "§4.3 The Soul"}]
      context: "The Society of Mind (Simon & Schuster; copyright 1985/1986). Lasting contribution year 1985 — at span end."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-10-24
      note: "In-span written rejection of soul/essence; supports A but does not alone supply ATHE self-label."
    - text: >-
        If you want real meaning, and you can't find one, it's all very well to make one
        up. But I don't see how that [God] solves any problems. Unless you say how God
        works, saying that God exists doesn't explain anything.
      cites: [{source: S6, locator: "The Minsky way of thinking"}, {source: S7, locator: "EXISTENCE OF GOD"}]
      context: "Closer To Truth interviews (1999 / ~2006–07), printed by host Robert Lawrence Kuhn."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-10-24
      note: "P8; after span. Kuhn preface in same essay: 'It's no secret that Marvin was a strong atheist.'"
    - text: >-
        If a lot of people believe something and it's complicated [like religion], then
        it's unlikely that they thought of it themselves. So it's probably an infectious
        mental disease, a little network of ideas like a virus that knows how to jump
        from brain to brain and spread.
      cites: [{source: S6, locator: "The trouble with religion"}]
      context: "Closer To Truth, printed by Kuhn (Space.com)."
      axes: [A_locus, D_authority]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-10-24
      note: "P8; after span. Lederman (S9) quotes a close 'contagious mental disease' line with 'confirmed atheist' label."
    - text: >-
        [Pascal] said if I don't believe in God, then I'm doomed. If I believe that God
        can make me immortal, … I can't lose. … But I'm claiming that he got it exactly
        wrong. Believing in God is why we're all going to die. If we had promoted science
        instead, we would all be immortal now.
      cites: [{source: S7, locator: "EXISTENCE OF GOD / Pascal"}]
      context: "Closer To Truth 'Do Science and Religion Conflict?' exchange, printed by Kuhn (HuffPost)."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-10-24
      note: "P8; after span."
    - text: >-
        Now, if somebody comes along and says some 'creator' gave you this ability [via
        a 'soul'], well, that's very demeaning. … I don't want to be dissed by saying my
        virtues come from a soul.
      cites: [{source: S6, locator: "An AI pioneer explores consciousness"}]
      context: "Closer To Truth MIT interview (~2006–07), printed by Kuhn."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-10-24
      note: "P8; after span. Agrees with Society of Mind Soul (S8)."
    - text: >-
        In most religions, there are certain questions we can't decide that way, so it's
        important, [religions say], to have faith. And if you're very good at having
        faith, then it means you're not very good at critical thinking.
      cites: [{source: S6, locator: "faith and critical thinking"}]
      context: "Closer To Truth 1999 panel / related CTT, printed by Kuhn."
      axes: [D_authority]
      kind: "recorded interview"
      verified_against: "primary transcription"
      verified_on: 2026-10-24
      note: "P8; after span."
  changes_over_life: []
  coder_notes: "D1 2026-10-24: No first-person 'I am an atheist' found; ATHE/A4 rest on CTT own words + Kuhn/Lederman atheist labels, capped 0.5. Society of Mind Soul is in-span anti-soul, not a God-denial sentence. B stays UNKNOWN — do not force from AI/Society of Mind (P16; RQ-AA3-1). Chart-moving NO. No fallacy_catalog; figures/ untouched."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Jewish (New York)", certainty: 0.7, cites: [{source: S5, locator: "Early life and education"}], how_known: "Wikipedia EN."}
  religious_heritage_by_birth: {value: "Jewish", certainty: 0.7, cites: [{source: S5, locator: "Early life and education"}], how_known: "Wikipedia: born into a Jewish family. Heritage only — never a worldview code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated in sources read."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated; Ethical Culture Fieldston noted as school only (S5)."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1959–1985", certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "AI Laboratory (1959) to The Society of Mind (1985), the first and last listed lasting items (P29, P30)."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "1959 − 1927 = 32 (P30 year difference)."}
  first_evidence_of_lio_type_views: {value: "1985", certainty: 0.5, cites: [{source: S8, locator: "§4.3 The Soul"}], how_known: "Earliest dated anti-soul/essence own words in lasting work Society of Mind. CTT God lines are 1999+. Earlier works not fully read for God (P30)."}
  lio_views_relative_to_major_work: {value: "after major work", certainty: 0.5, cites: [{source: S6, locator: "CTT 1999/2007"}, {source: S8, locator: "1985 Soul"}], how_known: "Scored ATHE/A rest on after-span CTT (1999+). Society of Mind Soul (1985) is in-span anti-soul support only."}
  worldview_during_major_work: {value: "Anti-soul/essence in Society of Mind (1985); no in-span 'I am an atheist' found. Post-span CTT applied to span under P31 (no sourced theistic reconversion).", certainty: 0.5, cites: [{source: S8, locator: "§4.3"}, {source: S6, locator: "CTT"}], how_known: "Adult-life evidence rule; no changes_over_life sourced."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "AI, frames, Society of Mind agents — cognitive architecture, not a cosmology of nature (S1, S8).", certainty: 0.5, cites: [{source: S1, locator: "text"}, {source: S8, locator: "§4.3"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "Not applicable as a scored nature model."}
  circle_present: {value: "no", rationale: "No Deus sive Natura identification; anti-soul naturalism.", certainty: 0.5, cites: [{source: S6, locator: "strong atheist"}, {source: S8, locator: "§4.3"}], how_known: "Coder's reading of Lane B labels."}
  reading: "Do not invent B from Society of Mind or frames. RQ-AA3-1 scientist-as-listed remains open; B stays UNKNOWN."
  notes: "P16: no nature-order line opened for B."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "Interviews reject God as an explanation and call religion an infectious idea. No first-person atheist, agnostic, or no-religion sentence is in the file."
    cites: [{source: S6, locator: "The Minsky way of thinking"}]
  conformity_pressure:
    level: unknown
    evidence: "No documented sanction against religious dissent in the sources read."
  practice_gap:
    gap: unknown
    evidence: "No stated affiliation to compare."
institutions:
  - {value: "Massachusetts Institute of Technology", role: "professor; co-founder of the AI Laboratory; founding member of the Media Lab", years: "1958–2016", kind: "university", certainty: 0.7, cites: [{source: S1, locator: "text"}, {source: S5, locator: "Career"}], how_known: "MIT News + Wikipedia."}
collaborators:
  - {value: "John McCarthy", relation: "collaborator", note: "co-founded the AI Laboratory", certainty: 0.7, cites: [{source: S2, locator: "text"}, {source: S5, locator: "Career"}], how_known: "Winston + Wikipedia."}
  - {value: "Seymour Papert", relation: "collaborator", note: "Perceptrons; Society of Mind theory", certainty: 0.7, cites: [{source: S2, locator: "text"}, {source: S5, locator: "Contributions"}], how_known: "Winston + Wikipedia."}

review:
  roster_status_reason: {value: "Core in v8 (F 3).", certainty: 0.7, cites: [{source: S3, locator: "roster.csv, rank 204"}], how_known: "Study roster."}
  controversies:
    - {value: "RQ-AA3-1: whether Minsky (like McCarthy) counts as a scientist under P30 for scoring B — left open; B stays UNKNOWN.", certainty: 0.5, cites: [{source: S1, locator: "career summary"}], how_known: "Create-time / AA6 ruling; deepen does not resolve it."}
  data_quality_flags:
    - "ATHE/A4 rest on after-span CTT interviews (1999, ~2006–07) plus no first-person 'I am an atheist'; P8/P20 → 0.5 with BELOW alts."
    - "Society of Mind Soul is in-span anti-soul, not a God-denial sentence."
    - "Kuhn 'strong atheist' and Lederman 'confirmed atheist' are secondary characterizations supporting, not alone scoring, ATHE."
  open_questions:
    - "RQ-AA3-1 scientist status for P30/B."
    - "Any 1959–1985 interview or letter with first-person atheist self-label (none found this pass)."
    - "Full Emotion Machine (2006) chapter-check for God/nature lines (post-span)."

sources:
  - id: S1
    type: secondary
    kind: "institutional page"
    author: "MIT News Office"
    citation: "'Marvin Minsky, \"father of artificial intelligence,\" dies at 88.' MIT News, 25 January 2016. https://news.mit.edu/2016/marvin-minsky-obituary-0125"
    url: "https://news.mit.edu/2016/marvin-minsky-obituary-0125"
    accessed: 2026-10-24
    reliability_note: "Institutional obituary, read in full at create; re-used D1 for bio."
    source_quality: "other"
    used_for: [identity, basics, contribution, timing, institutions]
  - id: S2
    type: secondary
    kind: "other"
    author: "Patrick H. Winston"
    citation: "Winston, Patrick H. 'Marvin Minsky' (obituary). MIT CSAIL. https://people.csail.mit.edu/phw/obituary.html"
    url: "https://people.csail.mit.edu/phw/obituary.html"
    accessed: 2026-10-19
    reliability_note: "Obituary by a colleague and former student, read in full."
    source_quality: "other"
    used_for: [contribution, childhood, collaborators]
  - id: S3
    type: secondary
    kind: "database"
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-10-19
    reliability_note: "Study's own roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "Marvin Minsky"
    citation: "Minsky, Marvin. 'A Framework for Representing Knowledge.' MIT AI Laboratory Memo 306, 1 June 1974. DSpace@MIT. http://hdl.handle.net/1721.1/6089"
    url: "http://hdl.handle.net/1721.1/6089"
    accessed: 2026-10-19
    reliability_note: "Repository record and abstract read; memo title page checked (bitsavers scan)."
    source_quality: "primary / own words"
    used_for: [contribution]
  - id: S5
    type: tertiary
    kind: "encyclopedia"
    author: "Wikipedia contributors"
    citation: "'Marvin Minsky.' Wikipedia (English). https://en.wikipedia.org/wiki/Marvin_Minsky"
    url: "https://en.wikipedia.org/wiki/Marvin_Minsky"
    accessed: 2026-10-24
    reliability_note: "P50 dual bio with S1. Early life (Jewish family), career, Opinions ('Minsky was an atheist' citing Lederman S9), death. Epstein association noted but not used for worldview."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, institutions, collaborators, review]
  - id: S6
    type: primary
    kind: "published work by the subject"
    author: "Marvin Minsky; interviewer/host Robert Lawrence Kuhn"
    citation: "Kuhn, Robert Lawrence. 'Brains, Minds, AI, God: Marvin Minsky Thought Like No One Else (Tribute).' Space.com, 4 March 2016. Quotes stated as from Minsky's Closer To Truth appearances (1999 panel; ~2006–07 MIT one-on-one). https://www.space.com/32153-god-artificial-intelligence-and-the-passing-of-marvin-minsky.html"
    url: "https://www.space.com/32153-god-artificial-intelligence-and-the-passing-of-marvin-minsky.html"
    accessed: 2026-10-24
    reliability_note: "Host's published transcription of recorded interviews (P8). Includes Kuhn's 'strong atheist' characterization. Read in full."
    source_quality: "newspaper interview"
    used_for: [worldview]
  - id: S7
    type: primary
    kind: "published work by the subject"
    author: "Marvin Minsky; interviewer/host Robert Lawrence Kuhn"
    citation: "Kuhn, Robert Lawrence. '10 Marvin Minsky Quotes That Reflect What a Visionary He Was.' HuffPost, 29 January 2016. CTT quote set including Pascal inversion and God-works line. https://www.huffpost.com/entry/marvin-minsky-quotes-visionary_b_9094928"
    url: "https://www.huffpost.com/entry/marvin-minsky-quotes-visionary_b_9094928"
    accessed: 2026-10-24
    reliability_note: "Same host's CTT quote compilation; corroborates S6 God/religion lines (P48)."
    source_quality: "newspaper interview"
    used_for: [worldview]
  - id: S8
    type: primary
    kind: "published work by the subject"
    author: "Marvin Minsky"
    citation: "Minsky, Marvin. The Society of Mind. New York: Simon & Schuster, copyright 1985, 1986. §4.3 'The Soul.' Text checked via aurellem Society of Mind archive (http://www.aurellem.org/society-of-mind/som-4.3.html)."
    url: "http://www.aurellem.org/society-of-mind/som-4.3.html"
    accessed: 2026-10-24
    reliability_note: "Own book; §4.3 read in full on archive mirror. Lasting-item year 1985 (create record / MIT News)."
    source_quality: "primary / own words"
    used_for: [worldview, timing, lane_b]
  - id: S9
    type: secondary
    kind: "book chapter"
    author: "Leon M. Lederman; Judith A. Scheppler"
    citation: "Lederman, Leon M., and Judith A. Scheppler. 'Marvin Minsky: Mind Maker.' In Portraits of Great American Scientists. Prometheus Books, 2001, p. 74. Cited via Wikipedia EN Opinions for 'confirmed atheist' and religion 'contagious mental disease' quote."
    url: "https://en.wikipedia.org/wiki/Marvin_Minsky"
    accessed: 2026-10-24
    reliability_note: "Secondary profile; print page not opened this pass — quote and 'confirmed atheist' label taken from Wikipedia's citation of p. 74. Supports ATHE characterization; does not alone score (P8)."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
---

## Summary

Marvin Minsky (1927–2016), AI pioneer [S1, S2, S5]. Deepen D1: ATHE @0.5 (interview; alt BELOW); A 4 @0.5 (interview; alt BELOW); B UNKNOWN; D 4 @0.5 (interview). mid BELOW. Not plotted.

## Life and work

New York Jewish family; Fieldston / Bronx Science / Andover; Harvard; Princeton; MIT from 1958 [S1, S2, S5]. Died Boston 2016-01-24 [S1, S5].

## Contribution and impact

AI Lab 1959; frames 1974; Society of Mind 1985; Turing Award 1969 [S1, S2, S5].

## Childhood and education

Jewish household (mother Zionist activist; father eye surgeon); Ethical Culture Fieldston; Bronx Science; Phillips Academy; Harvard AB; Princeton PhD [S5, S2].

## Adult working worldview

Society of Mind §4.3 rejects spirits/souls/essences (in-span) [S8]. Closer To Truth (1999, ~2006–07): God-exists explains nothing unless how God works; religion as infectious mental disease; Pascal wager inverted; faith vs critical thinking; creator-via-soul demeaning [S6, S7]. No first-person 'I am an atheist' found; Kuhn/Lederman label him strong/confirmed atheist [S6, S9]. P8/P20 keep ATHE and A at 0.5. B not opened.

## Heritage (context only)

Jewish [S5]. Context only.

## Timing

1959–1985, age 32 [S1]. First LIO-type evidence 1985 Soul chapter; densest God lines after span.

## Lane B notes (labeled belief model)

Everything in this section is Lane B: labeled belief, not a finding. AI/mind architecture ≠ nature cosmology. RQ-AA3-1 open. B UNKNOWN.

## Open questions

- RQ-AA3-1 scientist status.
- In-span first-person atheist self-label (none found).
- Emotion Machine full God/nature check.

## Research log

- 2026-10-24 (D1): Society of Mind §4.3 (S8); Kuhn Space.com + HuffPost CTT quotes (S6, S7); Wikipedia EN (S5); Lederman via Wikipedia (S9); searches for 'I am an atheist' negative. ATHE/A4/D4 @0.5 interview; B UNKNOWN; mid BELOW. Chart-moving NO. No fallacy_catalog; no figures/.
- 2026-10-19: Read MIT News and Winston obituaries.
- 2026-12-31: Re-read Kuhn's interview account. B stays unknown. He would not plot.
