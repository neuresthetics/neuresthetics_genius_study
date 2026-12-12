# Coding guide

How to fill person and system records consistently. Part 1 covers people, Part 2 belief systems. The v7.1 coding rules are quoted verbatim. Rules that v8 added were decided by Jason on 2026-10-01 and 2026-10-02, or decided as v8's picks on 2026-10-02 where Jason delegated the method detail (P9, P11–P31, S7), or on 2026-10-08 (P32, P33) and 2026-10-15 (P38–P42); P43 was decided by Jason on 2026-10-15, and P44–P45 as v8's picks on 2026-10-15; all are tagged with their item in [OPEN_DECISIONS.md](OPEN_DECISIONS.md) (P1, P4, S6 and so on). Field definitions are in [DATA_DICTIONARY.md](DATA_DICTIONARY.md), and the research procedure is in [RUNBOOK.md](RUNBOOK.md).

---

# Part 1: People

## 1. The v7.1 coding rules (verbatim)

From the v7.1 data book, section 5 "Coding rules" (`tables[3]` in the combined JSON). These are binding.

| Rule | Content |
|---|---|
| Unit of coding | Avowed or reconstructable worldview of the adult working years, not childhood religion and not ethnic heritage. |
| Heritage column | Separate. Einstein is PANT + Jewish heritage. Mixing these is what made the published Judaism rate incomparable. |
| Split theisms | CLASS_THEISM (Aristotelian-Thomistic-Falsafa) is not CLTHEI (popular interventionist personal God) and not generic CHRIST/ISLAM/JUDA. |
| Pantheism | Use PANT only for the circle: Deus sive Natura, entity-in-Nature and Nature-in-entity. Not atheism-plus-poetry. Not every nature-mystic. |
| Atheism vs Agnosticism | ATHE = positive naturalism. AGNOS = explicit suspension. SECHUM if the public identity is humanist movement rather than metaphysics. |
| Certainty | 1.0 written profession; 0.7 consistent private letters; 0.5 scholarly reconstruction; <0.5 leave blank and exclude from primary per-capita table. |
| Multiple systems | Primary = dominant working metaphysics. Secondary only if they published in two systems. |
| Founders | Code the system they founded (Buddha → BUDDH) even if later scholastic versions diverge. |
| Scientists with church membership | Church tax / baptism ≠ ideology. Need writings. Faraday and Maxwell pass; many 19th-c names will be CHRIST-nominal / AGNOS-working. |
| Do not code yet | Anyone with certainty <0.5 stays in the roster but drops out of the ideology×rate table, and out of the denominator of any analysis that needs that field; it is reported as not scorable (P34). |
| Frequency cut | Primary LIO composition on frequency ≥ 3; sensitivity on ≥ 4 and ≥ 2. Frequency 1 stays on roster, out of primary table. |
| First pool | Physical science 1600–1950; mid-basin theists coded first (Faraday, Maxwell, Newton, Aquinas, Ibn Sina, Gödel). |
| No G/P_2025 | No present-day religion stock as a denominator. |

How the rules map onto fields:

- **Unit of coding** → `worldview.*` describes the adult working years (`worldview.working_years`). The working years run from the first to the last listed lasting contribution (P29), dated as in §8, and never end after the person's death (P30). That span is `timing.major_work_period`, the authoritative field, and `worldview.working_years` must equal it (P30 addendum; the validator warns when they differ). Childhood religion goes in `childhood.family_religion`, and ethnic or communal background goes in `heritage.*`. Neither may decide a worldview code.
- **Heritage column** → `heritage.*`, with the fixed reminder "context only — never an outcome and never a worldview code". Einstein would be coded PANT, with Jewish heritage recorded in `heritage`, not in `worldview`.
- **Split theisms** → choose among `CLASS_THEISM`, `CLTHEI`, and `CHRIST`/`ISLAM`/`JUDA` explicitly, and list the ones you rejected in `worldview.candidate_codes_considered` with reasons.
- **Pantheism** → `PANT` only for the circle (see §5).
- **Certainty** → `certainty` together with `basis` on every worldview code and LIO axis score (see §3).
- **Multiple systems** → `primary_system` is the dominant working metaphysics. `secondary_system` is used only if the person published in two systems. Otherwise it is `UNKNOWN` with how_known "no second system" (P29; `TODO` only before research), and any evidence for a second system stays in the notes.
- **Founders** → code the system they founded.
- **Church membership** → membership goes in `worldview.nominal_affiliations`. It is never enough on its own for a code. You need the person's writings.
- **Do not code yet / below 0.5** → `BELOW_THRESHOLD`. The person stays on the roster.
- **Frequency cut, first pool, no G/P_2025** → analysis rules. They govern which people are coded first ([RUNBOOK.md](RUNBOOK.md#1-pick-the-person)) and forbid adherent counts as denominators (systems `adherents.use`).

## 2. Lanes

- **Lane A** (descriptive): `basics`, `contribution`, `childhood`, `worldview`, `timing`, `religion_conformity`, `institutions` and `collaborators` hold facts with sources. Write them so that someone who rejects Lane B can still use them. `religion_conformity` is public record only (schema 1.4, §8). It does not feed Lane B.
- **Lane B** (labeled belief model): only `lane_b.*` and the body section "Lane B notes (labeled belief model)". Lane B language stays out of Lane A fields. Write "geometric form present: yes, because ...". Don't write "this explains the genius". The fear-of-conformity hypothesis below is Lane B. It is not a finding, and a Lane A frequency does not confirm it.
- **Heritage** is context only.

**Lane B hypothesis (religion conformity; can fail).** People stated a public religious affiliation because violence or ostracism made dissent costly, and their documented words or acts diverged from that affiliation where the cost was high. This is a belief model, not a result. Lane A does not test it. What would falsify it: among people with documented `high` or `severe` conformity pressure, `practice_gap` is not more often `mixed` or `divergent` than among people with documented `low` pressure; or the documented gaps sit mainly where dissent was safe; or people under documented severe pressure are `aligned`, with no contrary document in the file. A thin record (`unknown`) does not count for or against the hypothesis. Do not write this hypothesis into `religion_conformity` or into any LIO score.

Glossary (v7.1 data book, section 3 "Dictionary", verbatim):

| Term | Meaning | Lane |
|---|---|---|
| Genius | Lasting original impact on stated achievement criteria. Not an IQ score. | A |
| Frequency | Inter-model consensus after alias merge. Not intensity. | A |
| Core / provisional / review | Definition-fit tags. Review = paradigm-shift bar is arguable. | A |
| Coherence rubric | Five 0–10 axes on official schemas. Authorial. Not hidden IQ. | shared |
| LIO | Lawful immanent order: regular, non-intervening, no personal moral ledger. Pantheism is the circle — entity applied to Nature and Nature rendered in entity. The work is reducing dissonance between mapping and mapped. | shared |
| Heritage | Ethnicity, baptism, childhood catechism. Off the outcome. | shared |
| Working ontology | Adult reconstructable metaphysics of the work. | A/B |
| H1 Cultivation | Early circle (map of out-there, mapping in-there) plus geometric form reduces split-model load. Lane B model. | B |
| H2 Selection | Integrative intelligence independently drops petitionary gods. | open |
| H3 Attractor | World is approximately Spinoza-shaped: one order, modeled out-there, rendered in-there. Accurate maps converge. | open |
| Exception prior | High-precision reserved exemption (miracle, petition). Functionally a second map of the same mapped. | B-N |
| Bottleneck | Scarce integration channel. PCC and callosum are instances. | B-N |
| Geometric method | Definition → consequence, no reserved clause. Makes a mismatch between mapping and mapped expensive. | B |
| Lane A | Public descriptive track. No fertility table. | A |
| Lane B | Belief/cultivation model: the circle, labeled so it can fail. | B |

## 3. Certainty

Every filled claim carries one of three certainty values. Anything below 0.5 is withheld.

**Worldview claims.** This covers `worldview.primary_system`, `secondary_system`, the LIO axes, and statements used as evidence. It uses the v7.1 scale. The `basis` records the evidence type and sets the highest certainty allowed:

| certainty | `basis` | meaning |
|---|---|---|
| 1.0 | `written_profession` | The person stated it in writing for others: a published work, public lecture text, or formal statement of faith. |
| 0.7 | `consistent_private_letters` | Private letters or notebooks, consistent across more than one document. |
| 0.7 | `recorded_interview` | The person's own first-person words in a recorded or transcribed interview (decision P8; see §7). |
| 0.5 | `scholarly_reconstruction` | A scholar's reconstruction from indirect evidence. |
| 0.5 | `inference_from_work` | Inferred from the person's work or conduct, with no direct statement (decision P24): for example B from a scientist's working science, which is B 3 with 4 as the named alternative, never 4 (P35). Say in `how_known` what it is inferred from. |
| <0.5 | value = `BELOW_THRESHOLD` | Leave the value blank. The person drops out of the ideology × rate table and of the denominator of any analysis that needs the field (reported as not scorable, P34). |

A single private letter is not "consistent private letters". Use 0.5 if a scholar backs the reading. Otherwise use `BELOW_THRESHOLD`. The kind of text does not change this table (decision P18): an unpublished or private document (a manuscript, notebook, prayer or form in the person's hand) takes the private ceiling, 0.7 with more than one document; a published letter or an autobiography the person published counts as `written_profession` (§7).

**Contested readings** (lens audit, 2026-10-02). If the record itself names a plausible alternative score or code (in a rationale, how_known, candidate list or coder note), certainty is at most 0.7, whatever the source type. Name the alternative in the rationale. Certainty may also sit below the basis ceiling when the evidence speaks to the axis only indirectly; say why in `how_known`. Certainty never goes above the ceiling. This applies to person and system LIO axes and to `primary_system`. `mid_basin` certainty is at most the lower certainty of the axes its branch uses (decision P10): `false` via A_locus ≥ 3 uses A_locus only; `true`, and `false` via A_locus ≤ 1 with B_cause ≤ 1, use both. Apply the scale the same way across files: the same pattern of evidence gets the same score (for example, two domains each with its own authority is D 2 for every person).

Rules for worldview evidence (decisions P29 and P30, v8's picks, 2026-10-02):

- **Same evidence, same certainty** (P29) applies only when the same passage bears on the same point (P30). Each axis is still scored on its own (§6), so atheism alone does not settle A: Turing's ATHE at 0.5 with A `BELOW_THRESHOLD` is consistent.
- **mid_basin with alternatives** (P30). The P10 cap uses the certainty that the tested condition holds. If the axis value and every named alternative meet the condition (B 3 with alternative B 4, both B ≥ 3), use the certainty of the evidence for the condition itself (for Darwin, his published lawfulness, never disowned), not the certainty of the exact value.
- **Hedged self-reports** (P29). A self-report hedged in its own words ("as far as I can remember") stays at 0.5 and does not reach the 0.7 cap for retrospective self-reports (§5).
- **Later disavowal** (P29). Public wording the person later disowned supports at most 0.5. Cite the disavowal.
- **Tense in retrospective narrative** (P30). Present tense describes the time of writing, and past tense describes the past. Read a sentence the same way on every axis: if a sentence is time-of-writing for B, it is for C too.
- **Antinomy layouts** (P29). A Thesis column is not the person's own view unless the text endorses it. Discount it the same way on every axis.

**Other facts** (dates, places, schooling, contributions):

| certainty | meaning | typical evidence |
|---|---|---|
| 1.0 | established | Two independent reliable sources that agree, with no known dispute, or a primary document (a birth, baptism or death record, or the person's own text) (decision P15). |
| 0.7 | probable | One reliable source, or sources that agree but depend on each other, or sources that differ only on name order or name form (P15). |
| 0.5 | contested, or inferred | Reliable sources disagree (a real dispute, below): put the competitors in `alternatives`, each with its own cite, and name the alternative (P25). Or the value is inferred from the person's work or conduct with no direct statement, and `how_known` says so and from what (P24). |

Rules for the table (decisions P15, P24, P25, v8's picks, 2026-10-02):

- One reliable source gives at most 0.7, however well known the fact. A primary document read as printed in a secondary work (a parish register entry in a biography's appendix) counts as primary; `how_known` says "primary document printed in S#".
- When a 1.0 value rests on two sources but a detail in it rests on one, put the detail in its own note at 0.7, or cap the whole field at 0.7.
- **A real dispute** (P30) is when reliable sources give different values for the same event and both can't be true. That gives 0.5, with the alternative named. If the values may refer to different events (two sources naming different tutors), it is not a dispute: record each as its own entry at its own certainty (0.7 for one source each; P29).
- A source that draws on another (MacTutor's Riemann biography on Dedekind's Lebenslauf) is not independent of it, so the pair gives 0.7 (P29). A friend's memoir is not a primary document.
- Derived fields take the lowest certainty of their inputs: `basics.era_bucket` from `first_lasting_contribution_year` (unless every candidate year falls in the same bucket), `timing.age_at_first_lasting_contribution` from the birth date and that year, `region_of_birth` from the birth place. `contribution.era_bucket` is not one of these: it is a plain label, with no certainty.
- **Ages** (P30). Every age field is event year − birth year, with no month adjustment. `python3 scripts/recompute_ages.py --check` lists any age that differs.
- The validator warns on a non-worldview 1.0 that cites one non-primary source.

Certainty is about the claim, not the source. A primary letter can support only 0.7 for a worldview, because it is private.

- **Single sources count** (P48, decided by Jason, 2026-10-21; amended 11:52 the same day by Jason). A score backed by one audited, passing source is legitimate; do not set it back to UNKNOWN or BELOW_THRESHOLD for want of a second source. Its certainty still follows P15 and the basis ceilings. The chart shows two separate cues. Darkness shows certainty, as before: dark at ≥ 0.7, faded below, using the lower of A and B. Fill shows corroboration: each scored LIO axis carries `support`, `corroborated` (two or more independent agreeing sources) or `single` (one source); a person's dot is filled only if both A and B are corroborated, and a hollow ring otherwise. `support_level()` in `scripts/lib/records.py` computes it.
- **Source quality** (P47, decided by Jason, 2026-10-21). Label every source with `source_quality`: primary / own words, scholarly edition or monograph, scholarly reconstruction, reference entry, unofficial web copy, archive scan (OCR only), newspaper interview, study roster, or other.
- **Scholars' reconstructions** (P49, decided by Jason, 2026-10-21; RQ-AA8-1). A scholar's reconstruction of a person's view, including a non-scientist's account of nature for B, scores at most 0.5 with basis `scholarly_reconstruction`.
- **Roster frozen, then lifted** (P50). On 2026-10-21 Jason froze the roster: no new people, deepen the 215 coded records. On 2026-12-06, 7:09 PM Pacific, Jason lifted that freeze. Uncoded core people may be coded again. The 2026-10-21 text stays in OPEN_DECISIONS as the decision it was.

## 4. Sentinels and empty values

- Never leave a value blank and never write "n/a". Use one of:
  - `TODO`: not researched.
  - `UNKNOWN`: researched, and the sources read say nothing on the point. Items that were checked and found off-point count as nothing. `how_known` lists what was checked (decision P19).
  - `BELOW_THRESHOLD`: some evidence bears on the point but is too weak or indirect to reach 0.5: reported speech, a single letter, a paraphrase, an implication, an ambiguous text, or working science that covers only part of the axis. `note` or `how_known` names it (P19).
- For lists with nothing in them after research (e.g. no known childhood mentors), use `UNKNOWN` with a how_known note, not an empty list.
- `TODO` is fine in a committed file. The record is honest about what is missing, and the coverage report counts it.

## 5. Choosing a worldview code

1. Read the person's own words first (`worldview.statements`). Quote verbatim, with a cite and the context.
2. Fill `worldview.self_described_science_religion_relation` in their words.
3. List every plausible code in `worldview.candidate_codes_considered`, with the reasons for and against each. Do this even if the final code stays `TODO`.
4. Use each candidate system's `coding_guidance` (`systems/<CODE>.md`): `use_when`, `do_not_use_when`, neighbors.
5. Pick `primary_system`. Set `basis` and `certainty` together, and write a `rationale` in terms of the coding guidance.

A stub system file does not block a code (decision P14). Code the person at the certainty the evidence supports, say in the rationale that the system file is a stub, and add the system to the sourcing backlog in [`systems/README.md`](../systems/README.md) if it is not there.

Hard cases:

- **PANT vs ATHE** (two-part test, decision S6, 2026-10-01). PANT needs the circle: the person identifies God and Nature (Deus sive Natura), with entity in Nature and Nature in entity. ("Not atheism-plus-poetry. Not every nature-mystic.") Code PANT only if the person's own writing
  1. identifies God or the divine with Nature as a whole, as a claim about what exists, not as a figure of speech, **and**
  2. gives the whole at least one mark beyond feeling: unity as one substance or order, necessity or eternity, something mind-like, or value (SEP "Pantheism", §5, §10, §12, §13).

  Reverent language that meets neither part is ATHE (positive naturalism), or SECHUM if the person's public identity is the humanist movement. Explicit suspension is AGNOS. Einstein-style "Spinoza's God" statements pass part 1 and still need part 2; "nature is awe-inspiring" alone fails both.
- **Advaita Vedanta and some Kabbalah** (decision S6). By default code the host tradition (HINDU, JUDA) as primary ("Primary = dominant working metaphysics"). Use PANENT when the person's writing keeps a divine reality that includes the world but exceeds it, which is how v7.1 labels these forms. Use PANT only if the person passes the two-part test above. Belonging to the tradition is never enough for PANT.
- **Stoics** (decision S6). Code STOIC for ancient Stoics and for anyone whose avowed school is Stoicism (founders rule and "Primary = dominant working metaphysics"). The Stoic God is argued to be personal and providential, one "to whom we might approach in prayer" (SEP "Pantheism", citing Baltzly 2003), which is not the PANT circle. Use PANT for a later thinker who takes the Stoic or Spinozist identity of God and Nature without the providential, prayer-hearing deity, and who passes the two-part test.
- **CLASS_THEISM vs CLTHEI vs CHRIST/ISLAM/JUDA.**
  - CLASS_THEISM is the Aristotelian-Thomistic-Falsafa God: simple, immutable, known through reason.
  - Its use_when asks that the person "argues to God from the world by reason". That means an a posteriori argument: first cause, contingency or necessary existent, design (decision P22). Ontological and idea-based arguments do not count. A rationalist whose route to God is the idea of God or reason alone is RATN under its one-line use_when (v8's pick, P22). Code to what the system files say.
  - CLTHEI (display label "Interventionist personal theism", approved S1) is the popular interventionist personal God who answers petition and works miracles. The two codes are neighbors that are easily confused (S5), not two forms of one tradition.
  - CHRIST/ISLAM/JUDA are for when the person's working worldview is the religion as practised and confessed, and neither theism split fits better.
  - Write down why the others were rejected.
- **DEISM needs the rejection of revelation** (decision P27). DEISM's use_when asks for a creator known by reason and the rejection of revelation, miracles and church authority as sources of religious knowledge. Someone who does not reject revelation as a source of truth (who accepts it, or declines to contest it) is not DEISM, however rational their theology.
- **Nominal vs working.** Many 19th-century scientists are "CHRIST-nominal / AGNOS-working" (v7.1). Code the working worldview, and record the nominal one in `nominal_affiliations`.
- **Changes over life.** Code the worldview of the working years, and list documented shifts in `worldview.changes_over_life`. If the major work falls in a different phase from later life, say so in `timing.worldview_during_major_work`. `primary_system` and the LIO axes describe the same period: the worldview during the major work, that is, the working years (decision P20). Later shifts go in `worldview.changes_over_life`, not in the code or the scores. A retrospective self-report about an earlier period (an autobiography or late letter describing what the person believed decades before) is capped at 0.7 for that period, or 0.5 if hedged (P29). There is one period per record (P29): the working years, from the first to the last listed lasting contribution, never past death (P30). `primary_system` and every axis use that span. Evidence from any year of the person's adult life counts for the span at its normal certainty, unless the record documents a change of view between the span and the evidence: a sourced entry in `changes_over_life`. After such a change the evidence counts only as a retrospective self-report (0.7 cap, or 0.5 if hedged) or goes in `changes_over_life` (P31, replacing P29's out-of-span clause). When a documented change of view falls inside the span, `primary_system` and the axes follow the phase that covers the most listed lasting contributions (a tie goes to the later phase); the other phase goes in `changes_over_life`, plus a one-line `coder_notes` delta saying what would change. Kant is coded KANT from the critical works, with CLASS_THEISM noted as the earlier-phase alternative (P31). A change splits the span only if it bears on `primary_system` or A–E; a change in a doctrine none of them depends on (Newton's antitrinitarianism, about 1672) goes in `changes_over_life` and does not split it. When phases are counted, date the items by the P30 #1 rules (P31, Newton ruling). Childhood evidence stays off-point (P29).
- **Founders.** Code the founded system, even where later scholastic versions diverge.

## 6. The LIO axes

Axis poles from the v7.1 data book, section 4 "LIO axes (person-level)", verbatim:

| Axis | Interventionist pole | LIO pole |
|---|---|---|
| A Locus | Transcendent person outside the world | Immanent in or identical with the world |
| B Cause | Miracle, petition, reserved exemption | Law, regularity, no special cases |
| C Ledger | Reward and punishment of persons | Impersonal consequence, or none |
| D Authority | Revelation outranks observation | Observation and reason outrank revelation |
| E Scope | Hidden exceptions for an in-group | Same rules for stars, insects, humans |

**Scale: 0–4** (decision P1, 2026-10-01). Certainty is recorded separately from the score:

| score | meaning |
|---|---|
| 0 | at the interventionist pole |
| 1 | leans interventionist: the pole's features are present but limited |
| 2 | mixed, or the person holds both in different domains |
| 3 | leans LIO: the LIO pole with a stated, limited exception |
| 4 | at the LIO pole |

Rules:

- Score each axis separately from the person's own words. A code does not set the axes: two CHRIST people can differ on B. The same-evidence rule (§3) does not change this: one passage gets one certainty only on the same point (P30).
- Every score needs `basis` and `certainty` (same scale as worldview codes), at least one cite, and a `rationale` that names the pole features present.
- If the evidence does not reach 0.5, use `BELOW_THRESHOLD`. If the sources read say nothing on the axis, use `UNKNOWN` (P19, §4).
- **Who is a scientist** (P30, replacing P29's list of names). Anyone with a listed lasting contribution that is a theory or result about physical or natural systems. Noether's theorem (symmetries and conservation laws in physics) qualifies, so Noether is a scientist, as Gauss and von Neumann are. A device or invention is not a theory or result (P33): an inventor is a scientist only if a listed lasting contribution is a theory or result. A theory of mind or behaviour counts as science about natural systems under P35 when it makes testable, empirical claims about organisms (Skinner's lab work qualifies); interpretive theories of the psyche don't (Jung's archetypes and types) (P35 addendum, v8's pick on the auditor's advice, 2026-10-17). Being a scientist matters for B only: B follows P24 and E follows P19 (P30 addendum, which narrows P29's "same for B and E").
- **Working science and the axes** (P19). A scientist's working science bears on E's first question (the same laws everywhere), so E with no statement stays `BELOW_THRESHOLD`: "not scored from working science alone". It does not bear on D (revelation against observation), so D with no statement is `UNKNOWN`. P29 and P30 do not change this (confirmed by the P30 addendum): for a scientist, working science supports B only, at 0.5 (`inference_from_work`, P24). E needs a statement. No E sweep was made.
- **A_locus when belief changed** (P20). Score A, like `primary_system` and the other axes, for the worldview during the major work (the working years; §5, Changes over life), and record the change in notes and `changes_over_life`. A retrospective self-report about an earlier period is capped at 0.7. An agnostic with no stated locus view gets A `BELOW_THRESHOLD`; an explicit denial of a personal, intervening God is scored. A published statement of disbelief in God ("I do not believe in God") from someone who also calls himself agnostic is A 4 at most 0.5, with BELOW_THRESHOLD as the named alternative (P38, v8's pick, 2026-10-15).
- **Anchor sentences** (v8's picks, decision P27). The scale says 2 is "mixed, or the person holds both in different domains" and 3 is "leans LIO: the LIO pole with a stated, limited exception". §3 adds that "two domains each with its own authority is D 2 for every person". Where that left the line unclear:
  - **D 2** means two domains, each with its own authority. Observation and reason decide questions of fact about nature. Revelation, faith or religious tradition has the final say in another domain (doctrine, the divine, or the ends of action and ethics). Neither may overrule the other. If religion's say shrinks to one stated dogma or point, that is a stated, limited exception: D 3. If religion keeps no say in any domain of its own, D is 4.
  - **B 3** means a stated general lawfulness of nature with one stated, limited exception (for example, accepted miracles as rare past events, or a creation act). The exception may be a free will not bound by natural law, whether it is placed in nature or outside it (P30): Descartes' free mind and Kant's noumenal freedom both give B 3 as the value, not as an alternative. A scholar's reconstruction of the person's view of free will or contingency triggers this rule the same way as the person's own statement, capped at 0.5 (P36, v8's pick, 2026-10-08; al-Farabi).
  - **Conceded miracles** (P27 addendum, v8's call on the auditor's advice, 2026-10-19, T1; Euler): a conceded but unasserted possibility of rare miracles, beside an explicit denial that miracles are part of the ordinary course, is not a second exception; B stays 3, with B 2 as the named alternative.
  - **Necessity without "laws"** (P40, v8's pick, 2026-10-15): a stated strict necessity that explicitly rules out exceptions or chance is B 4, even if the person rejects the word "law"; at most 0.7, with BELOW_THRESHOLD as the named alternative. It does not apply to every use of the word "necessity".
  - **Lawgiver denial without a no-exception claim** (P41, v8's pick, 2026-10-15): a non-scientist who denies a lawgiver (laws as mere descriptions) but does not state that nature is exceptionless is B 3 at 0.5 with 4 as the named alternative, never 4, as for working science under P35. P41 also covers non-scientists who reject miracles or intervention without stating an exceptionless order: B 3 at 0.5, alternative 4. (extension, 2026-10-15, batch H audit RQ1; Tolstoy)
  - **B 2** means lawfulness with exceptions that are not limited (miracles or special providence as a live, recurring part of how events go), or lawfulness that covers only part of nature.
- Put quotations that bear on an axis in `worldview.statements` and tag them with `axes`.
- **E_scope is scored on the world's order** (decision P7, 2026-10-02). E asks two things about this world:
  1. Do the same rules govern every kind of being and event, from stars to insects to humans?
  2. Does the person's account of what happens keep hidden exceptions for an in-group: fortune, protection, healing, answered petition or miracles for the favoured, or favour in nature or providence?

  Salvation, election, the afterlife, reward and punishment, and the scope of the moral community are **not** scored on E. They belong on `C_ledger`, so the same feature is not counted twice. This matches P6, where B is scored on the person's account of nature. Say in the E rationale that it is scored on the world's order. If the record has a salvation or moral-community reading, note in one clause that it is scored on C.
  - *Counts on E:* a God who sends rain, victory or healing to his own people and not to others, or who changes events in answer to believers' petitions, lowers E (CLTHEI is 1). Newton's "to the same natural effects we must, as far as possible, assign the same causes", for "respiration in a man and in a beast" and "the light of our culinary fire and of the sun", is evidence for the LIO pole (4).
  - *Goes to C, not E:* "God does reprobate some" (Aquinas, ST I q. 23 a. 3), salvation needing revealed truths, a chosen people's covenant obligations, membership of "a very small & despised sect" (Faraday), or animals standing outside the moral community (the Stoics). Score these on C or record them in the C rationale. They do not lower E.

**Mid-basin** (`worldview.mid_basin`, true/false). The v7.1 papers use "mid-basin theists" for first-rank theists whose work runs on lawful order. They name Faraday, Maxwell, Newton, Aquinas, Ibn Sina and Gödel as the first pool, "coded first as a stress test". The test (decision P4, 2026-10-01) uses the LIO axes only:

- `true` when `A_locus` ≤ 1 (God is a transcendent person, not the world) **and** `B_cause` ≥ 3 (law and regularity, no special cases), with B scored on the person's account of nature (decision P6, 2026-10-02), both at certainty ≥ 0.7;
- `false` when `A_locus` ≥ 3, or `A_locus` ≤ 1 with `B_cause` ≤ 1; the A ≥ 3 branch reads A only, so B's certainty does not cap it (P10, §3);
- otherwise:
  - `TODO`, with a note, if a needed axis is still `TODO`, or if both axes are scored at ≥ 0.7 but fall between the branches (A_locus = 2, or A_locus ≤ 1 with B_cause = 2); the note says the test has no branch for the case;
  - `UNKNOWN` if any needed axis is `UNKNOWN` (the sources read say nothing on it), keeping the meaning of §4; this takes precedence (P19);
  - otherwise `BELOW_THRESHOLD` if a needed axis is `BELOW_THRESHOLD` or scored only at 0.5, under the test's 0.7 bar; the note says which.

Notes:
- Score `B_cause` on the person's account of nature (P6), and say so in its `rationale`. B needs a statement about nature or the physical world (decision P16). For a scientist (P30, above) that is their working science (at 0.5, basis `inference_from_work`, when there is no statement; P24). B inferred only from working science, with no statement of the person's own on law and exception, is B 3 at 0.5 with 4 as the named alternative, never 4 (P35, v8's pick, 2026-10-08): working science cannot tell a lawful nature with one stated exception from one with none. This holds whether the inference is the coder's or a scholar's reconstruction of the working science. A mathematician with no listed lasting contribution about physical or natural systems needs a statement about nature: pure-mathematics Platonism or a view on mathematical truth alone gives `BELOW_THRESHOLD`, and other physics-facing work counts only with an explicit remark on nature. An explicit remark that states a lawful order of nature, with no stated no-exception claim, gives B 3 at 0.5 with 4 as the alternative (P16 addendum, v8's pick on the auditor's advice, 2026-10-17; Hilbert). For a theologian or philosopher it is their account of the natural order: miracles and grace count against B only where they reach into it. If a theology-wide reading would differ, give it in the rationale. Someone may accept scriptural miracles and still allow no exemptions in nature.
- **Own petitionary prayer** (P16 addendum, v8's call on the auditor's advice, 2026-10-19, RQ-AU1; Austen): a person's own prayer for physical protection or healing is not a statement about nature; B is `BELOW_THRESHOLD`, with 1 at 0.5 as the named reading.
- "First-rank" is not part of the test. Apply F ≥ 3 alongside it.
- The scale has only 1.0 / 0.7 / 0.5, so v7.1's "certainty ≥ 0.6" means ≥ 0.7.
- Deists (DEISM) usually pass. This is a stated consequence of the test, not an exception (see METHOD §1.1).
- When a named alternative is on the same side of the test as the value, the cap uses the certainty of the condition, not of the exact value (P30; §3).
- Leave `mid_basin` as `TODO` until both axes are scored. Being in the first pool is not evidence of mid-basin status.

## 7. Quotations

- Copy quotations verbatim, with original spelling. Mark cuts with `[...]`. Don't modernize or correct.
- Each quote needs:
  - `cites` (source and locator: letter number, page, paragraph);
  - `context` (addressee, occasion, what the passage answers);
  - `kind`: written profession (public), published letter, autobiography, private letter, notebook or diary, unpublished manuscript, document in own hand, recorded interview, reported speech, other (decisions P18, P28; see below);
  - `verified_against`: primary transcription, primary facsimile, scholarly edition, secondary quotation (defined below, P21);
  - `verified_on`.
- Prefer a primary transcription or scholarly edition. A quote known only from a secondary source is marked `secondary quotation` and cannot by itself support certainty 1.0. A field that rests on an unofficial web copy of a published primary text (any axis or field, including the self-described relation) is capped at 0.7, unless its wording has been checked against an authoritative edition (a publisher's text, a scholarly edition, a library or archive scan, or the official site of the estate or institution) and that edition is cited.
- **Text Creation Partnership transcriptions** (decision P11, v8's pick, 2026-10-02). EEBO-TCP, ECCO-TCP and Evans-TCP texts are scholarly keyed transcriptions of a named printed edition, tied to its page images, so they count as authoritative copies under the rule above and the 0.7 cap does not apply. Mark quotes read in them `primary transcription`. Cite the TCP id (for example TCP A28982) together with the original edition (printer, place, year), use the printed page numbers the TCP records, keep its spelling, and do not quote across a gap the TCP marks.
- Reported speech (someone else's memory of what the person said) is never a written profession.
- **Kinds of text** (decisions P18, P28, schema 1.3). The kind does not change the basis table (§3).
  - `published letter`: a letter printed in the person's lifetime, or written for circulation, as shown by the person's own statement or by copies circulated in their lifetime (Leibniz to Clarke; P28, P30). It counts like a published work (`written_profession`).
  - `autobiography`: a life the person wrote. One the person published counts as `written_profession`; an unpublished one takes the private ceiling.
  - `unpublished manuscript`: a finished or draft text the person did not publish (Newton's Keynes manuscripts, the Monadology, the Pensées, which are notes, not letters). Private ceiling.
  - `document in own hand`: a form, questionnaire, prayer or note in the person's hand that is neither a letter nor a manuscript work. Private ceiling.
  - `reported speech`: a contemporary's account or summary of what the person said (Sartorius on Gauss). It cannot score an axis on its own (§1).
- **What the quote was checked against** (decision P21).
  - `primary facsimile`: page images of the document itself (a manuscript, a letter, or a printing of the work as issued), with no editor in between.
  - `primary transcription`: a keyed transcription of the original (TCP, Newton Project, Darwin Online).
  - `scholarly edition`: a text an editor prepared (collected works such as Riemann's Werke, edited letters, a Life-and-letters, a posthumous collection), even when read as a library scan.
  - `secondary quotation`: quoted in a secondary or tertiary source.
- **Source rules** (decision P26, v8's picks, 2026-10-02):
  - A quote reached through SEP or any other secondary source must be checked against the primary text before it is cited as the person's words. Until then it is marked `secondary quotation`, its note says "primary check pending", and it cannot support 1.0.
  - Britannica's AI-generated "Top Questions" boxes cannot be cited. Cite the signed article body instead, or another source.
  - Spinoza's Ethics: the project standard is the Cambridge edition edited by Matthew J. Kisner. A field that rests on another translation or a web copy stays capped at 0.7 under the web-copy rule above until it has been checked against Kisner. Its how_known (or note) says "Kisner check pending" until then, and the note is removed when the check is done. The cap covers quotations and locators from the Ethics, not bibliographic facts confirmed in the Latin original: SEP plus the Latin Gutenberg title page can give 1.0 (P30).
  - Spinoza's Theological-Political Treatise (TTP): locators give the chapter and the standard (Bruder) section numbers, for example "TTP ch. 15, §§ 5–6 (Bruder)". This is preferred to the sentence numbers of a Gutenberg copy.
  - Gutenberg locators may be used only with a "Gutenberg" label (for example "Gutenberg ch. 6 (40)") and a TODO in the note to map them to a printed edition (for the TTP, Bruder sections are preferred). Every field that cites a Gutenberg locator carries its own TODO, so a sweep can find each one (P30).
  - When a secondary source mislabels a primary locator (SEP's "Pr II 62" for Principles II.42), cite the primary locator and note the error.
  - Long s (ſ) is normalised to "s" silently, with one coder_notes line saying so.
- **Recorded interviews** (decision P8, 2026-10-02). A recorded or transcribed interview in the person's own words counts as their own words, with basis `recorded_interview` and a ceiling of 0.7; quote it with kind `recorded interview`. One interview is enough: the single-letter rule does not apply, and a remark made in passing gets no further cap as long as it is in the first person. The usual caps still apply on top (a named alternative, §3; indirect evidence). What other people say in an interview about the person (a widow, a colleague) is reported speech, not the person's words. If only a paraphrase can be published (for example under an AIP no-quotation notice), the interview cannot score an axis or code on its own; it may support a score that already rests on other evidence.
- **Interview flag** (P8, signed off by Jason, 2026-10-02). Every field with basis `recorded_interview` starts its `how_known` with "(interview)"; the validator rejects one that does not. Use the same flag on a field whose main evidence is an interview under another basis (for example a paraphrase-only interview at 0.5). Wherever the record lists scores (Summary, score lines in the body), write "interview" next to that score, for example "A 4 at 0.5 (interview)". The person chart and `reports/coverage.md` show the flag automatically.
- **Interview books of disputed wording** (P43, Jason, 2026-10-15). First-person statements in interview books whose wording is disputed (Stravinsky's books with Robert Craft) score with basis `recorded_interview` and the "(interview)" flag, capped at 0.5; they go no higher without a document in the person's own hand that confirms the view. A plotted person resting on them is drawn faded and named in the chart caption.
- **Texts of unknown or disputed authorship** (P42, v8's pick, 2026-10-15). A text handed down under a person's name (a corpus, an oral epic) is the person's own words only if a source read attributes that specific text to them (scholarly agreement on who wrote a text counts as 'a source attributes' it); otherwise it is context only and scores nothing. A later writer's summary of the person's doctrine (doxography) is reported speech. A character's words, and the events of a narrative, are not the author's view, unless a text in the author's own voice adopts them; then they count at the certainty of the adopting text (P42 addendum, v8's call on the auditor's advice, 2026-10-19; Rousseau's Vicar). A will's formulaic religious preamble is the drafting lawyer's set form, not the testator's statement: context under `nominal_affiliations` only (P42 addendum, v8's pick on the auditor's advice, 2026-10-17). A record of sayings compiled by disciples or followers (the Analects) is reported speech; the scholarly-agreement clause covers who wrote a text, not such a record (P42 addendum, v8's pick on the auditor's advice, 2026-10-17; Confucius).
- Never paraphrase inside quotation marks.

## 8. Other sections

**Identity.** `identity.roster` is a copy of the roster row, and the validator checks it. If the roster looks wrong, raise it in `review.data_quality_flags` and fix it through `curated_aliases.csv`, not in the person file.

**Basics.**
- Dates follow the conventions in [DATA_DICTIONARY.md](DATA_DICTIONARY.md#1-conventions). When sources disagree, give the best-supported value, put the others in `alternatives`, and set certainty 0.5 if the dispute is real (the test is in §3, P30).
- `first_lasting_contribution_year` (decisions P13 and P23, v8's picks, 2026-10-02): P13 is the rule, and no coder-chosen "defining work" is allowed. The year is the year of the earliest listed item in `contribution.lasting_original_contributions` that is itself a lasting contribution. Don't prune the list to move the year. An item can be removed only if it isn't lasting, and the record states the reason. Early work that is not listed (a doctoral thesis, early papers) can set the year only if it is added to the list with a source and is itself lasting (see **Contribution** below).
- The list need not be complete, but it must include the earliest lasting contribution that the sources read name (decision P17), and the latest one (P30 addendum). A published letter can be such a work (the Leibniz–Clarke correspondence, 1715–16). The period end can't leave out a major late public work just because it wasn't listed.
- When an item is dated as a range, use the range's **start** year (decision P12, v8's pick, 2026-10-02): penicillin "1942–1945" gives 1942. For the period end, a range gives its end year (P30 addendum): Kant's period ends in 1788. If the sources do not date the start (a decade such as "1920s", or a cumulative "by 1921"), do not guess: write the item's `year` as the sources give it; the item sets the first-lasting year only once a source dates its start, and the how_known says the year might be earlier. Recompute `basics.era_bucket` and `timing.age_at_first_lasting_contribution` whenever the year changes. Recompute `contribution.era_bucket` from the rules under Contribution, not from the P2 table.
- **Dating a contribution** (P30, replacing P29's "first publication"). Use the year of the person's earliest documented public statement of the result: in print (the full work, a printed abstract, or a printed notice that states the result, such as Gauss's 17-gon notice of 1796), a documented public lecture or reading, or a formal submission. Darwin's coral-reef theory is 1837 (read to the Geological Society on 31 May 1837).
  - Classified work kept out of print by secrecy (von Neumann's implosion work, Turing at Bletchley) is dated by its documented work years. This is the only exception; other unpublished work is dated by the rule above.
  - Posthumous publication: date the item by its last documented act in life (a submission, a lecture, a dated manuscript), or by the death year if there is none. Riemann's 1854 Habilitation lecture is 1854.
  - No documented public statement in life: date the item by its documented composition date, and say so in the note. The death cap still applies (P30 addendum).
  - The period never runs past death: Pascal's period ends in 1662 at the latest, Hume's in 1776 at the latest (P30 addendum). As evidence for the worldview, a late private writing published after death counts like any other adult evidence (P31, replacing the addendum's restriction).
- **Undated works** (P39, v8's pick, 2026-10-15). If no listed lasting contribution can be dated, the first-lasting year, the span, working_years and the first-lasting age are UNKNOWN; `basics.era_bucket` is still filled when every adult year falls in one bucket, at the certainty of the life dates.
- `basics.era_bucket` (decision P2) follows from that year. A year on an edge goes to the later bucket: 1600 is `1600 to 1749`, 1950 is `1950 on`. Birth year stays in `basics.birth.date`, so a birth-year version can be computed for a sensitivity check. This claim is not `contribution.era_bucket`:

  | bucket | years |
  |---|---|
  | before -500 | before 500 BCE |
  | -500 to 499 | 500 BCE to 499 CE |
  | 500 to 1399 | |
  | 1400 to 1599 | |
  | 1600 to 1749 | |
  | 1750 to 1849 | |
  | 1850 to 1949 | |
  | 1950 on | |

- `region_of_birth` / `region_of_work` (decision P3): Northern Europe, Western Europe, Southern Europe, Eastern Europe, Middle East and North Africa, Sub-Saharan Africa, Central Asia, South Asia, East Asia, Southeast Asia, North America, Latin America and Caribbean, Oceania. Find the place's modern country and look it up in [`data/reference/regions.csv`](../data/reference/regions.csv) (UN M49 sub-regions; MENA = Northern Africa + Western Asia + Iran; Afghanistan stays South Asia). Record the historical polity in `place.polity_then`.
- `sex_as_recorded` is descriptive, for baseline matching only.

**Contribution.**
- List only original contributions that are still used or built on, with `lasting` saying what rests on them.
- `evidence_of_impact` uses concrete markers: named laws or units, textbook canon, assessments by later major figures, honours.
- `definition_fit` is `clearly meets`, `arguable` or `does not meet` against the Lane A definition (lasting original impact; not collectives, transient fame, or mastery without originality). It feeds roster status decisions, which are Jason's.
- **`primary_domain`** (schema 1.4, 2026-10-27). One short label for the person's main craft. Lane A metadata for later slices and queues. It is not a claim: no certainty, no cites, no alternatives. It is not an LIO axis, and it does not change A–E, `mid_basin`, or `primary_system`. It is not `identity.roster.field` or `field_bucket` (those stay a checked copy of the roster row). There is no `secondary_domain`. `worldview.secondary_system` is a required scored claim with a sentinel, not a pattern for an optional second craft.
  - Fill it from the public record already in the file (`lasting_original_contributions`, `contribution.fields`, occupations). Use a well-known public identity only when that record is thin. Pick the domain of the lasting contribution, not every office the person held. A polymath gets the one domain most central to that contribution.
  - A coded person file uses an allowlist value. `TODO` is only for the uncoded template. Do not use `UNKNOWN` or `BELOW_THRESHOLD`.
  - Allowlist (lowercase snake_case). Add a value only when none of these fits, and add it in `schema/person.schema.json` in the same edit:

    | label | use for |
    |---|---|
    | `mathematics` | mathematics, including logic and mathematical physics when the lasting work is the mathematics |
    | `physics` | physics, including theoretical astrophysics when the craft is theoretical physics |
    | `chemistry` | chemistry, including structural chemistry of biomolecules when that is the craft |
    | `biology` | biology and the life sciences, including genetics, natural history, and ethology |
    | `medicine` | medicine, anatomy, surgery, and clinical discovery |
    | `astronomy` | observational astronomy, celestial mechanics as astronomy, and cosmology when the craft is astronomy |
    | `philosophy` | philosophy, including political philosophy |
    | `theology` | theology and religious systems as the main craft |
    | `literature` | poetry, fiction, and drama |
    | `music` | composition and musical performance as the lasting work |
    | `visual_arts` | painting, sculpture, and cinema |
    | `history` | history and historiography |
    | `politics_statecraft` | statecraft, political leadership, and military strategy |
    | `economics` | economics and political economy |
    | `psychology` | psychology, including psychiatry when the lasting work is a theory of mind |
    | `computer_science` | computer science and artificial intelligence, including the founding of programmable computing and information theory |
    | `engineering` | engineering of systems and production, when that rather than a device patent is the lasting work |
    | `invention` | devices and practical inventions |
    | `linguistics` | linguistics |
    | `law` | law as the lasting work |
    | `education` | education as the lasting work |
    | `anthropology` | anthropology |
    | `sociology` | sociology, when the lasting work is a theory of social facts rather than anthropology, economics, or philosophy |
    | `geology` | geology |
    | `geography` | geography and travel writing whose lasting work is geographical |
    | `architecture` | architecture |

    Merges, so the list does not grow by near-duplicates: cinema is `visual_arts`; military strategy is `politics_statecraft`; a chemist who determined a biological structure stays `chemistry` when that is the craft. `law`, `education`, and `geology` are on the list for later records; none of the coded people uses them yet.
- **`era_bucket`** (schema 1.4, 2026-10-27). One coarse band for when the person's main work landed. Lane A metadata for later slices. It is not a claim: no certainty, no cites, no alternatives. It is not an LIO axis, and it does not change A–E, `mid_basin`, or `primary_system`. It is not `basics.era_bucket` (decision P2). That field stays the fine year-range claim derived from `first_lasting_contribution_year`. There is no second coarse band. Do not recode the P2 claim when filling this label.
  - A coded person file uses an allowlist value. `TODO` is only for the uncoded template. Do not use `UNKNOWN` or `BELOW_THRESHOLD`.
  - Take the dates already in the file. Do not add a person, and do not look up a new year, to fill it.
  - **Dated window.** Use `timing.major_work_period` when it has a year or a year span (`42–19 BCE` is −42 through −19). A single year is a window of that year. If the period is `UNKNOWN`, use the earliest through the latest year on `contribution.lasting_original_contributions`. If none of those is dated, use the years on `contribution.major_works`. If those are undated too and both a birth year and a death year are in the file, use adult life: birth year + 20 through the death year (or birth through death if death is earlier). If only a birth year is in the file and the person is not living, use birth year + 40. A death value of `UNKNOWN` whose `how_known` says the person is living is not a death year.
  - **Band of a window.** Count every year from the start through the end, inclusive. The label is the band with the most years. A tie goes to the later band. A year on a cutoff belongs to the later band, because each lower bound below is inclusive and each upper bound is exclusive.
  - **`living_or_recent`.** This is the band for a year of 2000 or later. A person who is still living stays in the earlier band when most of the dated window is before 2000. Late-career peak means at least half the window's years are 2000 or later. A span that merely continues past 2000 does not by itself move the label.
  - **No dated window.** If the file states no year under the rules above, but every candidate year it does state (a floruit, a traditional century, a P2 bucket that sits wholly inside one band) is before 500 CE, use `ancient`.
  - Allowlist. Add a value only when none of these fits, and add it in `schema/person.schema.json` in the same edit:

    | label | years of the main work |
    |---|---|
    | `ancient` | through 499 CE (year < 500), including every BCE year |
    | `medieval` | 500–1499 |
    | `early_modern` | 1500–1699 |
    | `18c` | 1700–1799 |
    | `19c` | 1800–1899 |
    | `20c_early` | 1900–1949 |
    | `20c_late` | 1950–1999 |
    | `living_or_recent` | 2000 and after |

    Year 500 is `medieval`, not `ancient`. Year 1500 is `early_modern`. Year 1700 is `18c`. Year 1800 is `19c`. Year 1900 is `20c_early`. Year 1950 is `20c_late`. Year 2000 is `living_or_recent`.

**Childhood.**
- Record facts only. `early_mathematics` is the highest level reached before about 18.
- Childhood religious schooling is evidence for the family and heritage fields only. It is off-point for the person's own axes A–E (P29).
- `early_geometric_style_reasoning` records documented exposure to definition-to-consequence reasoning (Euclid, formal logic, proof). It does not record whether this "worked". That is Lane B.

**Timing.**
- `timing.major_work_period` is the record's one span, from the first to the last listed lasting contribution (P29), never past death (P30). It is the authoritative field. `worldview.working_years` must equal it, and "working years" in these docs means that span (P30 addendum). The start is a range's start year (P12). The end is the latest year the sources allow: the end of a range (1927–1933 gives 1933), or one year inside an exclusive bound ("before 1831" gives 1830). Note the bound (P30).
- `lio_views_relative_to_major_work` is one of: `held from childhood`, `before major work`, `during major work`, `after major work`, `no LIO-type views found`, `unclear`.
- Base it on dated evidence (`first_evidence_of_lio_type_views` with year and age).
- An **LIO-type view** (anchor, v8's pick, P27) is a dated statement of the person's own that is scored, or used as evidence for a score, at 3 or 4 on any LIO axis. A score inferred from working science with no statement is not an LIO-type view, so `first_evidence_of_lio_type_views` stays `UNKNOWN` for it.
- Before setting the year of `first_evidence_of_lio_type_views`, check the person's earliest major works up to the first quote found (P30). A quote found in a secondary source counts once its locator is checked against the primary. If the earlier works weren't read, cap the year's certainty at 0.5 and add the note "earlier works not read".

**Lane B.**
- `geometric_form_present` and `circle_present` are `yes` / `partly` / `no` / `unclear`. `form_acquired` is `childhood or adolescence` / `adulthood, before major work` / `through the profession` / `unclear`.
- Each needs cites like any claim.
- `reading` states what the case means for H1, *as belief*. A case that cuts against H1 should be recorded just as carefully as one that fits.
- The religion-conformity fear hypothesis is stated in §2. It lives here, not in `religion_conformity`. Do not add a per-person verdict that someone conformed out of fear. A person file's Lane B notes may say the case is compatible with the hypothesis or cuts against it only by pointing at the Lane A fields, and must name the falsifier in §2. Absence of a gap is not evidence of courage, and presence of a gap is not evidence of fear.

**Religion conformity** (schema 1.4, 2026-11-05). Three small Lane A fields under `religion_conformity`. They do not change A–E, `mid_basin`, `primary_system`, `basics.era_bucket`, or the charts. They are not claims with certainty: a controlled value, one line, and a source. `unknown` is the default when the sources read are thin. Do not pad.

Do not label anyone a secret unbeliever, and do not guess inner belief. Record a public statement, a public office, or a documented text or act. Banned in the one-line fields: "unbeliever", "hypocrisy", "really believed", "secretly", and the same idea in other words. The validator rejects those phrases.

`primary_system` is not a stated affiliation. A CHRIST or ATHE code does not set the label. `family_religion`, infant baptism, childhood catechism, and `religious_heritage_by_birth` do not set it. A formulaic will preamble does not (P42). Fiction and a character's words do not (P42). A disciples' compilation is not the person's statement unless the file already treats a sentence as their own voice.

- **`stated_affiliation`**. The adult public affiliation or stance.
  - `christian_catholic`, `christian_protestant` (Anglican, Lutheran, Reformed, Methodist, Baptist, Congregational, Presbyterian, Quaker), `christian_orthodox`, `christian_other` (publicly Christian and the denomination is not in the file, or a Unitarian or other non-Nicene statement that still says Christian).
  - `jewish`, `muslim`, `hindu`, `buddhist`, `confucian`, `daoist`.
  - `other_stated`: a public stance outside that list (a civic cult they stated, a published metaphysical theology they claimed and no church).
  - `secular`: their own words say atheist, agnostic, freethinker, humanist, no religion, or that they do not practice. A scholar's adjective is not enough. If the words are a private letter or a posthumous memoir, the detail says so.
  - `mixed`: two public affiliations, or an explicit combination, in the same adult period.
  - `none_stated`: the adult record was checked and no affiliation was stated. Say what was checked. Use this only when the check is real; otherwise `unknown`.
  - `unknown`: the file does not settle it.
  - A non-`unknown` label needs a cite already in the file, or a well-known scholarly or primary source added to `sources`. The detail is one line.

- **`conformity_pressure`**. Documented risk for religious dissent in that place and working years. Do not infer the level from the century or the region alone. One line of evidence and a cite, unless `unknown`.
  - `severe`: death, torture, or the same kind of destruction was a used sanction against religious dissent (a working capital inquisition, an execution for impiety, blasphemy, or apostasy, a camp or execution for religion).
  - `high`: prison, exile, legal incapacitation, or a formal heresy or blasphemy prosecution was a used sanction, short of that capital apparatus.
  - `moderate`: censorship, loss of post, excommunication, a professional bar, or a civic disability (a test act, recusancy fines), without a working capital apparatus in their immediate setting.
  - `low`: the sources document that religious dissent was legally protected or openly unpunished.
  - `unknown`: the sources read do not document the setting's risk.

- **`practice_gap`**. Whether documented adult letters, published work, or behavior diverged from the stated affiliation. Observable comparison only.
  - `aligned`: at least one documented adult act or text matches the stated affiliation, and the file has no documented adult act or text that contradicts a core public claim of it.
  - `mixed`: both a documented match and a documented contradiction (a public office in one church, and letters or manuscripts that reject a core doctrine of that church).
  - `divergent`: a documented contradiction, and no remaining documented adult endorsement of the stated affiliation.
  - `unknown`: stated affiliation is `unknown` or `none_stated` (nothing to compare), or the sources do not contain a comparison.
  - No contradiction found is not `aligned`. Alignment needs a positive documented match.
  - The validator requires `unknown` when the label is `unknown` or `none_stated`.

Prefer a source already in the person file. Add a scholarly or primary source only when the file does not already document a point you can actually cite. Do not add a source in order to upgrade `unknown`.
**Institutions and collaborators.** Use `roster_id` when the other person is on the roster (the validator checks it). Use institution kind `research institute` for a body that exists mainly for research outside a university's teaching (IAS, the Kaiser Wilhelm and Max Planck institutes, Dublin IAS, Institut Pasteur, the Royal Institution) (P21).

**Schooling** (P21, schema 1.3). `stage` is the level: home, elementary school, grammar or secondary school, apprenticeship, tutor, university, self-directed, other. Who ran the school goes in the optional `run_by` field: religious body, state or municipal, private, charity, family, other. The old stages `religious school` and `dame or charity school` mixed the two and are valid only in schema 1.2 files.

**Review.**
- `data_quality_flags` lists every source conflict you found, even small ones.
- `open_questions` lists what the next run should do.
- **Ruling questions** (P30). Send a question to v8 only if the answer could change the record's `primary_system`, A, B or `mid_basin` value (not just a certainty) or the 8 passes. Decide everything else yourself: take the more conservative option (the lower certainty, or `UNKNOWN` over a guess), log it in `worldview.coder_notes` as "coder's call", and list it in the handoff. Lens reports such items as notes, not ruling questions. Each batch gets one blind lens run on the changed claims, and a second only if the first finds a FAIL.

## 9. Writing style

- Plain, short sentences. No hype, no "genius of geniuses".
- Facts in front matter. The body explains and connects them, with inline cites `[S2, §3]`.
- Don't put a fact in the body that isn't backed by a cited source.

---

# Part 2: Belief systems

## 10. What a system record is for

Each of the 77 v7.1 belief systems has a file `systems/<CODE>.md`. It serves two purposes:

1. It is the reference coders use to decide whether a person gets the code (`coding_guidance`).
2. It is a sourced description of the system's metaphysics and its position on the LIO axes. Revised rubric scores can later be argued from it.

The 77 codes (display labels; two differ from v7.1, both approved: CLTHEI by S1, PANT by S2):

| # | code | display label | v7.1 total |
|---|---|---|---|
| 1 | [`ATHE`](../systems/ATHE.md) | Atheism (naturalistic/materialistic – no gods + philosophical naturalism) | 50 |
| 2 | [`AGNOS`](../systems/AGNOS.md) | Agnosticism | 49 |
| 3 | [`BRGHTS`](../systems/BRGHTS.md) | Brights (The Brights Movement) | 49 |
| 4 | [`EMPIR`](../systems/EMPIR.md) | Empiricism | 49 |
| 5 | [`ETHCUL`](../systems/ETHCUL.md) | Ethical Culture (Ethical Humanism) | 49 |
| 6 | [`PANT`](../systems/PANT.md) | Pantheism (Spinozistic/naturalistic 'God = Universe') | 49 |
| 7 | [`RATN`](../systems/RATN.md) | Rationalism | 49 |
| 8 | [`SECHUM`](../systems/SECHUM.md) | Secular Humanism | 49 |
| 9 | [`SUNASM`](../systems/SUNASM.md) | Sunday Assembly | 49 |
| 10 | [`PRAG`](../systems/PRAG.md) | Pragmatism | 48 |
| 11 | [`ARIST`](../systems/ARIST.md) | Aristotelianism | 47 |
| 12 | [`EFFALT`](../systems/EFFALT.md) | Effective Altruism | 47 |
| 13 | [`TRNSHM`](../systems/TRNSHM.md) | Transhumanism | 47 |
| 14 | [`ABSURD`](../systems/ABSURD.md) | Absurdism | 46 |
| 15 | [`CYNIC`](../systems/CYNIC.md) | Cynicism | 46 |
| 16 | [`EPICUR`](../systems/EPICUR.md) | Epicureanism | 46 |
| 17 | [`EXIST`](../systems/EXIST.md) | Existentialism | 46 |
| 18 | [`NIHIL`](../systems/NIHIL.md) | Nihilism | 46 |
| 19 | [`OBJCT`](../systems/OBJCT.md) | Objectivism (Ayn Rand's philosophy) | 46 |
| 20 | [`SCEPT`](../systems/SCEPT.md) | Scepticism (Skepticism) | 46 |
| 21 | [`STOIC`](../systems/STOIC.md) | Stoicism | 46 |
| 22 | [`KANT`](../systems/KANT.md) | Kantianism | 45 |
| 23 | [`PHENOM`](../systems/PHENOM.md) | Phenomenology | 45 |
| 24 | [`UTIL`](../systems/UTIL.md) | Utilitarianism | 45 |
| 25 | [`PANDEI`](../systems/PANDEI.md) | Pandeism | 44 |
| 26 | [`PANEND`](../systems/PANEND.md) | Panendeism | 44 |
| 27 | [`CLASS_THEISM`](../systems/CLASS_THEISM.md) | Classical Theism (Aristotelian-Thomistic-Islamic Peripatetic) | 43 |
| 28 | [`DETERM`](../systems/DETERM.md) | Determinism | 43 |
| 29 | [`LVSAT`](../systems/LVSAT.md) | LaVeyan Satanism (Church of Satan) | 43 |
| 30 | [`PANENT`](../systems/PANENT.md) | Panentheism (Process Theology, some Kabbalah/Advaita forms) | 42 |
| 31 | [`DEISM`](../systems/DEISM.md) | Deism | 41 |
| 32 | [`HEDON`](../systems/HEDON.md) | Hedonism | 41 |
| 33 | [`PANPSY`](../systems/PANPSY.md) | Panpsychism (consciousness inherent in matter) | 39 |
| 34 | [`IDEAL`](../systems/IDEAL.md) | Idealism | 38 |
| 35 | [`BUDDH`](../systems/BUDDH.md) | Buddhism | 37 |
| 36 | [`PLATO`](../systems/PLATO.md) | Platonism | 37 |
| 37 | [`JAIN`](../systems/JAIN.md) | Jainism | 36 |
| 38 | [`SOLIP`](../systems/SOLIP.md) | Solipsism | 35 |
| 39 | [`BAHAI`](../systems/BAHAI.md) | Bahá’í Faith | 34 |
| 40 | [`ANIM`](../systems/ANIM.md) | Animism | 32 |
| 41 | [`CAODAI`](../systems/CAODAI.md) | Caodaism | 32 |
| 42 | [`CHNFOLK`](../systems/CHNFOLK.md) | Chinese Folk Religion (Shenism) | 32 |
| 43 | [`HYLO`](../systems/HYLO.md) | Hylozoism | 32 |
| 44 | [`CONFUC`](../systems/CONFUC.md) | Philosophical Confucianism | 32 |
| 45 | [`SHINTO`](../systems/SHINTO.md) | Shinto | 32 |
| 46 | [`TAO`](../systems/TAO.md) | Taoism (Daoism) | 32 |
| 47 | [`HINDU`](../systems/HINDU.md) | Hinduism (Sanatana Dharma) | 28 |
| 48 | [`HEATH`](../systems/HEATH.md) | Heathenry (Ásatrú/Norse-Germanic Paganism) | 27 |
| 49 | [`HELLEN`](../systems/HELLEN.md) | Hellenismos (Greek Reconstructionist Paganism) | 27 |
| 50 | [`KEMET`](../systems/KEMET.md) | Kemetism (Kemetic Orthodoxy/Egyptian Reconstructionism) | 27 |
| 51 | [`RODNOV`](../systems/RODNOV.md) | Rodnovery (Slavic Native Faith) | 27 |
| 52 | [`WICCA`](../systems/WICCA.md) | Wicca | 27 |
| 53 | [`ABORIG`](../systems/ABORIG.md) | Aboriginal Traditions (Australian Aboriginal Dreamtime) | 26 |
| 54 | [`BON`](../systems/BON.md) | Bön (Tibetan indigenous religion) | 26 |
| 55 | [`NATAM`](../systems/NATAM.md) | Native American Traditions | 26 |
| 56 | [`SANTER`](../systems/SANTER.md) | Santería (Lucumí/Regla de Ocha) | 26 |
| 57 | [`VODUN`](../systems/VODUN.md) | Vodun (Voodoo/West African Vodun) | 26 |
| 58 | [`ANTHRO`](../systems/ANTHRO.md) | Anthroposophy | 25 |
| 59 | [`CHAOSM`](../systems/CHAOSM.md) | Chaos Magick | 25 |
| 60 | [`4THWAY`](../systems/4THWAY.md) | Fourth Way (Gurdjieff's teachings) | 25 |
| 61 | [`HERMET`](../systems/HERMET.md) | Hermeticism | 25 |
| 62 | [`SIKH`](../systems/SIKH.md) | Sikhism | 25 |
| 63 | [`THEOS`](../systems/THEOS.md) | Theosophy | 25 |
| 64 | [`DRUZE`](../systems/DRUZE.md) | Druze Faith | 23 |
| 65 | [`MANDAE`](../systems/MANDAE.md) | Mandaeism | 23 |
| 66 | [`YAZID`](../systems/YAZID.md) | Yazidism (Yezidism) | 23 |
| 67 | [`ZORO`](../systems/ZORO.md) | Zoroastrianism (Mazdayasna) | 23 |
| 68 | [`CHRIST`](../systems/CHRIST.md) | Christianity | 22 |
| 69 | [`ISLAM`](../systems/ISLAM.md) | Islam | 22 |
| 70 | [`JUDA`](../systems/JUDA.md) | Judaism | 22 |
| 71 | [`MORMON`](../systems/MORMON.md) | Mormonism (The Church of Jesus Christ of Latter-day Saints) | 21 |
| 72 | [`CLTHEI`](../systems/CLTHEI.md) | Interventionist personal theism | 20 |
| 73 | [`THSAT`](../systems/THSAT.md) | Theistic Satanism (Joy of Satan or similar) | 20 |
| 74 | [`THELEM`](../systems/THELEM.md) | Thelema (Crowley/Ordo Templi Orientis) | 20 |
| 75 | [`FALUNG`](../systems/FALUNG.md) | Falun Gong (Falun Dafa) | 17 |
| 76 | [`RAEL`](../systems/RAEL.md) | Raëlism (Raëlian Movement) | 17 |
| 77 | [`SCIENT`](../systems/SCIENT.md) | Scientology | 17 |

## 11. Rules for system records

- **v7.1 scores are frozen.** `v7_1_rubric` (L, P, E, V, X, total, scoring note) is copied from the data book and labelled "authorial v7.1 scores". The validator checks it character for character. Don't fix typos or totals there. Raise problems in `review.data_quality_flags`.
- **Revised scores** go in `revised_rubric` (decision S3). Its `status` stays `not started` until the first coding pool is done and Jason opens the revision. Then each axis score needs a rationale and a cite, two scorers score a sample independently and report agreement before the rest are scored, and Jason approves the final numbers. Revised scores sit beside the v7.1 scores and never overwrite them.
- **The code list is closed** for v8 (decision S4). Propose a new code, or a split of an existing one, in a list with the code, why, example people and (for a split) the people it would move. New codes are added in one batch with one schema bump and Jason's approval.
- **Labels.** `identity.v7_1_label` is verbatim from v7.1. `display_label` is what v8 tables show. A change needs `label_status: proposed — pending Jason's OK` and an entry in OPEN_DECISIONS.
- **Describe the official or scholarly form.** Metaphysics and LIO axes describe the system as its authoritative texts or leading scholars present it. Popular forms, regional forms and schools go in `schools_and_variants`, each with `form` and `lio_difference`. If the popular form differs enough to have its own code (CLASS_THEISM vs CLTHEI), link the two in `related_codes` as `neighbor (easily confused)` (S5).
- **Stance labels.** Each metaphysics item has a sentence `value` and a short `stance` from a fixed list. Use `varies by school` when there is no single answer, and explain in `value`:

  | item | allowed stances |
  |---|---|
  | god_nature_relation | identity · God in Nature and beyond it · creator distinct from creation · separate first cause, not creator (eternal world) · many gods within nature · no God · not addressed · varies by school |
  | deity_personal | personal · impersonal · both / disputed · no deity · not addressed · varies by school |
  | intervention | none · rare · regular · not addressed · varies by school |
  | miracles | denied · reinterpreted as natural · affirmed · not addressed · varies by school |
  | petition_and_prayer | no petition · contemplative only · petition answered · not addressed · varies by school |
  | afterlife | none · impersonal survival or eternity · personal afterlife · rebirth · not addressed · varies by school |
  | moral_ledger | none · impersonal consequence · personal reward and punishment · karma-type law · varies by school |
  | authority | observation and reason · both, reason first · both, revelation first · revelation · tradition or ancestors · founder · varies by school |
  | reserved_exemptions | none · some · central · varies by school |
  | teleology_in_nature | none · immanent ends · designer's purposes · varies by school |

- **LIO axes** use the same 0–4 scale as people (P1), scored for the official or scholarly form, with a `rationale`. System records have no `basis` field. Use certainty 1.0 for positions the sources state directly, 0.7 for a coder's reading of what they say, and 0.5 where scholars disagree.
- **When to score a system axis** (P44, v8's pick, 2026-10-15). (a) A system with no God or spiritual being gets A_locus 4 (extends P38). (b) Give a value only where the system's stance itself fixes it; use `UNKNOWN` where the sources read are silent and `BELOW_THRESHOLD`, with the alternative named, where members or schools differ.
- **Naturalism fixes C and E** (P44(c), v8's pick, 2026-10-15). In a system whose stance is that nature is all there is, C_ledger and E_scope are 4: certainty 0.5 when only implied, 0.7 when the system states it in words. A direct statement in the sources on the axis itself is scored as usual.
- **Karma rule** (P44(d), v8’s pick, 2026-10-15, from the S6 audit). An impersonal moral ledger (karma-type law, no judging person) is C_ledger 3 at certainty 0.5, with alternative 4. Applies to BUDDH, JAIN, CAODAI and, when sourced, HINDU. Only where a source states a karma-type law (S7 audit).
- **Wayback rule** (P44(e), v8’s pick, 2026-10-15, from the S7 audit). A Wayback Machine copy of a Britannica article counts as the full article (no P45 cap). Cite the snapshot URL and timestamp in the source, compare against the live page when reachable, and record both bylines if they differ.
- **Stance 'separate first cause, not creator (eternal world)'** (ruled 2026-10-15, S2 audit RQ1): for a supra-physical first cause of an eternal world that does not create it (Aristotle's unmoved mover).
- **Lower source tier** (P45, v8's pick, 2026-10-15). With no encyclopedia entry, use the movement's own published statement, or peer-reviewed scholarship or a signed, editor-commissioned scholarly reference entry defining the term (P45(b) as amended 2026-10-15; describe such an entry as commissioned and edited, not peer-reviewed); cap such claims at 0.5 and flag "P45 lower tier" in `reliability_note`. Never Wikipedia, wikis, unsigned pages or self-published books. If neither exists, keep the stub.
- **When a system counts as sourced** (P46(a), v8's pick, 2026-10-15, from the S9 audit). Only with at least one LIO value or a quote-backed BELOW_THRESHOLD. All-UNKNOWN records count as stubs in the headline and are reported as "sourced, unscored".
- **One organization's statement** (P46(b), same date). It stands only for that organization: name it in `how_known` and `reliability_note`, keep the 0.5 cap, note plurality, use BELOW_THRESHOLD where organizations disagree, and let a peer-reviewed source on the whole movement take precedence.
- **Adherents** are context only. Give year and scope, and cite a demographic source. Never use them as a denominator.
- **Science stance**: historical (in the periods the roster covers) and current (official bodies or leading scholars). Cite both, and keep them separate.
- **Coding guidance**: `use_when` quotes the v7.1 rule verbatim where one names the code, then adds detail. `do_not_use_when` names the usual mistakes and the code to use instead. `neighbors` lists codes that are easily confused with this one.
- **Certainty and cites** follow the same claim rules as person records.

## 12. Worked example

`systems/PANT.md` shows a filled record. Everything in it is from two Stanford Encyclopedia of Philosophy entries. Things the sources don't give stay `TODO`. Contested points, such as Spinoza on the eternity of the mind, use certainty 0.5 with an `alternatives` entry.
