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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the English PDF and a fuller Russian transcript of the 1983 interview. The Russian says faith in immortality is not necessary for a positive human philosophy. The English says faith in the eternal. Neither sentence denies God or places God. A stays below the bar. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from MacTutor. A stays below the bar: the 1983 interview says faith in the eternal is not necessary for a positive human philosophy, and it does not deny God. B 3 at 0.5 from the turbulence papers and the planetary work (P35). Would not plot. Draft, not reviewed."}

identity:
  id: kolmogorov-andrei
  display_name: "Andrei Kolmogorov"
  roster:
    canonical_name: "Andrei Kolmogorov"
    rank: 244
    F: 2
    models: [Gemini, Grok]
    band: "extended (2)"
    status: core
    field: mathematics
    field_bucket: mathematics
  full_name: {value: "Andrei Nikolaevich Kolmogorov", certainty: 0.7, cites: [{source: S1, locator: "Andrei Nikolaevich Kolmogorov"}], how_known: "MacTutor. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Andrey Kolmogorov", kind: other}

basics:
  birth:
    date: {value: "1903-04-25", certainty: 0.7, cites: [{source: S1, locator: "25 April 1903"}], how_known: "MacTutor. One source."}
    place: {value: "Tambov, Russia", modern_name: "Tambov, Russia", polity_then: "Russian Empire", certainty: 0.7, cites: [{source: S1, locator: "Tambov"}], how_known: "MacTutor. One source."}
  death:
    date: {value: "1987-10-20", certainty: 0.7, cites: [{source: S1, locator: "20 October 1987"}], how_known: "MacTutor. One source."}
    place: {value: "Moscow, Russia", modern_name: "Moscow, Russia", certainty: 0.7, cites: [{source: S1, locator: "Moscow, Russia"}], how_known: "MacTutor. One source."}
  first_lasting_contribution_year: {value: 1925, certainty: 0.7, cites: [{source: S1, locator: "1925"}], how_known: "MacTutor says his first paper on probability appeared in 1925, with Khinchin."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1925"}], how_known: "1925 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S1, locator: "Russia"}], how_known: "Russia is Eastern Europe in the region list."}
  region_of_work: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S1, locator: "Moscow University"}], how_known: "Moscow. Russia is Eastern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "MacTutor uses he."}
  languages_of_work: {value: [Russian, German], certainty: 0.5, cites: [{source: S1, locator: "Grundbegriffe der Wahrscheinlichkeitsrechnung"}], how_known: "The 1933 monograph title is German. The Moscow work is Russian. Inferred from the titles MacTutor gives."}
  occupations: {value: ["mathematician", "professor"], certainty: 0.7, cites: [{source: S1, locator: "professor at Moscow University"}], how_known: "MacTutor."}

contribution:
  primary_domain: mathematics
  era_bucket: 20c_early
  fields: {value: ["probability", "turbulence", "dynamical systems"], certainty: 0.7, cites: [{source: S1, locator: "1933"}, {source: S1, locator: "1957"}], how_known: "From the 1925 probability paper and the 1933 monograph to the 1957 solution of Hilbert's thirteenth problem. Counting 1925 through 1957, more years fall in 1900-1949, so the coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "The first probability paper, with Khinchin, including the three-series theorem", year: 1925, kind: work, lasting: "MacTutor says the inequalities in that paper became a basis for later martingale inequalities.", certainty: 0.7, cites: [{source: S1, locator: "1925"}], how_known: "MacTutor. The paper was not opened."}
    - {value: "Grundbegriffe der Wahrscheinlichkeitsrechnung, an axiomatic treatment of probability", year: 1933, kind: work, lasting: "MacTutor says the monograph built probability from axioms and defined conditional expectation.", certainty: 0.7, cites: [{source: S1, locator: "1933"}], how_known: "MacTutor. The book was not opened."}
    - {value: "Papers of 1941 on turbulence, and papers of 1953-54 on dynamical systems and planetary motion", year: 1941, kind: theory, lasting: "MacTutor says the turbulence papers are of fundamental importance, and that the dynamical-systems papers begin KAM theory.", certainty: 0.7, cites: [{source: S1, locator: "1941"}, {source: S1, locator: "1954"}], how_known: "MacTutor. These are theories of physical systems, so he is a scientist under P30. The papers were not opened."}
    - {value: "Solution of Hilbert's thirteenth problem", year: 1957, kind: work, lasting: "MacTutor says he showed that continuous functions of three variables can be represented by continuous functions of two.", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "MacTutor. The paper was not opened."}
  evidence_of_impact:
    - {value: "Elected to the USSR Academy of Sciences in 1939. Balzan Prize, 1962. Foreign member of the Royal Society, 1964.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "1939"}, {source: S1, locator: "1964"}], how_known: "MacTutor."}
  major_works:
    - {value: "Grundbegriffe der Wahrscheinlichkeitsrechnung", year: 1933, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1933"}], how_known: "MacTutor. Not opened."}
  honours:
    - {value: "Balzan Prize", year: 1962, certainty: 0.7, cites: [{source: S1, locator: "1962"}], how_known: "MacTutor."}
  definition_fit: {value: "clearly meets", rationale: "The axiomatic probability, the turbulence papers, and the Hilbert solution are lasting original work.", certainty: 0.7, cites: [{source: S1, locator: "1933"}], how_known: "MacTutor."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "MacTutor says the father was the son of a priest. That is the father's family, not a household practice stated for Kolmogorov's childhood. He was brought up by his mother's sister."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Mother died in childbirth. Brought up by his mother's sister, Vera Yakovlena, in the house of his maternal grandfather in Tunoshna.", role: household, certainty: 0.7, cites: [{source: S1, locator: "Vera Yakovlena"}], how_known: "MacTutor."}
  household_circumstances: {value: "Born in Tambov while his mother was travelling. Youth in Tunoshna, near Yaroslavl.", certainty: 0.7, cites: [{source: S1, locator: "Tunoshna"}], how_known: "MacTutor."}
  schooling:
    - {value: "Moscow State University from 1920. Graduated 1925.", stage: university, years: "1920-1925", certainty: 0.7, cites: [{source: S1, locator: "1920"}], how_known: "MacTutor."}
  early_mathematics: {value: UNKNOWN, how_known: "The university work is adulthood. Nothing earlier is dated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1925-1957", certainty: 0.7, cites: [{source: S1, locator: "1925"}, {source: S1, locator: "1957"}], how_known: "From the first probability paper to the Hilbert solution. Later teaching and the school for gifted children were not listed as a lasting contribution that extends the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The interview passage used here is about humanism and faith in the eternal. It does not say how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "In the 1983 interview he says he tried to prove to an archbishop that faith in the eternal is not necessary for a positive human philosophy. That denies a necessity. It does not say there is no God, and it does not suspend judgment in so many words. ATHE is the candidate. It is not scored from this sentence alone.", note: "The interview is after the 1925-1957 span. No change of view is documented, so the sentence still bears on the span, and it is too weak for a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "The interview argues that faith in the eternal is not necessary. He does not deny God. Not scored."}
    - {code: SECHUM, reason: "The conversation is about non-religious humanism. He does not name a humanist movement as his identity. Not scored."}
    - {code: CHRIST, reason: "Against: the interview argues against the archbishop's claim. The old churches he visited are described as a journey, not a confession."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) The 1983 interview, re-read in the English PDF and in a fuller Russian transcript, says faith in immortality, or in the eternal, is not necessary for a positive human philosophy. It does not say where God is, or that there is no God. One interview, and the sentence is about necessity.", note: "The necessity sentence is the evidence, and it is not a denial."}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "1941"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30): the turbulence papers and the planetary work are theories of physical systems. No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: that work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the turbulence papers are read as an exceptionless account of that flow, B is 4. MacTutor does not say that, and the papers were not opened.", cites: [{source: S1, locator: "1941"}]}], rationale: "Leans LIO, from the work alone: turbulence and planetary motion are accounts of how physical systems move. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "The interview says truth is sacred and should be defended. A ledger of reward or punishment is not stated."}
    D_authority: {value: UNKNOWN, how_known: "The interview does not rank revelation against observation."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test cannot come out true or false (P4).", note: "He would not plot."}
  statements:
    - text: "I, naturally, set about trying to prove to him that on the contrary, faith in the eternal is not necessary for a positive human philosophy"
      cites: [{source: S2, locator: "faith in the eternal"}]
      date: "1983"
      context: "The last interview, recorded in 1983. He is recalling a conversation in German with an archbishop on a train from Rome, after the Balzan prize. The English is Khimchenko's translation."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read in an English PDF of the interview. The Russian transcript was also seen and agrees on the point. The sentence does not deny God."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay below the bar. Faith in the eternal is not necessary is not a denial of God. Coder's call: B 3 at 0.5 from the physical papers. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "The name came from his maternal grandfather, of the nobility.", certainty: 0.7, cites: [{source: S1, locator: "nobility"}], how_known: "MacTutor. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The father's father was a priest. Kolmogorov's own household practice was not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1925-1957", certainty: 0.7, cites: [{source: S1, locator: "1925"}, {source: S1, locator: "1957"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 22, certainty: 0.7, cites: [{source: S1, locator: "1903"}, {source: S1, locator: "1925"}], how_known: "1925 minus 1903, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work, which is not an LIO-type view. A is below the bar."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored B is an inference. A is below the bar.", certainty: 0.7, cites: [{source: S2, locator: "1983"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The interview is 1983, after the span used. No change of view is documented.", certainty: 0.5, cites: [{source: S2, locator: "1983"}], how_known: "The interview date."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "The lasting work is axiomatic probability and mathematical physics.", certainty: 0.7, cites: [{source: S1, locator: "1933"}], how_known: "MacTutor. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "1920"}], how_known: "The university is adulthood. Lane B only."}
  circle_present: {value: "unclear", rationale: "The interview does not identify a God with the world, and it does not deny one.", certainty: 0.5, cites: [{source: S2, locator: "faith in the eternal"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. Mathematical physics with the locus below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The interview is Lane A only as a reason the axis stays below the bar."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "The interview argues that faith in the eternal is not necessary. It does not say atheist, agnostic, or no religion in those words."
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."

institutions:
  - {value: "Moscow State University", role: "student from 1920, professor from 1931", kind: university, years: "from 1920", certainty: 0.7, cites: [{source: S1, locator: "1931"}], how_known: "MacTutor."}
  - {value: "Steklov Mathematical Institute", role: "head of the Department of Probability and Statistics, from 1938-1939", kind: "research institute", years: "from 1938", certainty: 0.7, cites: [{source: S1, locator: "Steklov"}], how_known: "MacTutor."}
collaborators:
  - {value: "A. Ya. Khinchin, coauthor of the 1925 probability paper", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Khinchin"}], how_known: "MacTutor."}
  - {value: "P. S. Aleksandrov, friend and co-owner of the Komarovka house", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Aleksandrov"}], how_known: "MacTutor."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 244"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Life facts rest on MacTutor alone."
    - "The interview was read in an English PDF and a Russian web transcript. A scholarly edition was not opened."
    - "The probability papers and the turbulence papers were not opened."
  open_questions:
    - "A sentence of his that denies God, or that places God. That could score A."
    - "Open the turbulence papers for a sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "J. J. O'Connor and E. F. Robertson"
    citation: "O'Connor, J. J., and E. F. Robertson. 'Andrei Nikolaevich Kolmogorov.' MacTutor History of Mathematics. Born 25 April 1903, Tambov. Died 20 October 1987, Moscow. Probability paper 1925. Grundbegriffe 1933. Turbulence 1941. Hilbert's thirteenth problem 1957. https://mathshistory.st-andrews.ac.uk/Biographies/Kolmogorov/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Kolmogorov/"
    accessed: 2026-12-26
    reliability_note: "A signed MacTutor biography. One source for the life facts, so those stay at 0.7."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, collaborators]
  - id: S2
    type: primary
    kind: other
    author: "A. N. Kolmogorov"
    year: 1983
    citation: "Kolmogorov, A. N. Last interview, recorded 1983 by A. N. Marutyan, transcribed and translated by N. G. Khimchenko. English PDF. https://www.ocf.berkeley.edu/~lekheng/interviews/ANKolmogorov.pdf"
    url: "https://www.ocf.berkeley.edu/~lekheng/interviews/ANKolmogorov.pdf"
    accessed: 2026-12-26
    reliability_note: "His interview words, in an English translation read as a web PDF. Used for the sentence on faith in the eternal. Not used to score A."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Andrei Kolmogorov

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Andrei Kolmogorov was born on 25 April 1903 in Tambov and died on 20 October 1987 in Moscow [S1]. The first probability paper is 1925, and the axiomatic monograph is 1933 [S1]. In a 1983 interview he says faith in the eternal is not necessary for a positive human philosophy [S2]. That sentence does not deny God. A stays below the bar. B is 3 at 0.5 from the turbulence and planetary work. He would not plot. The chart image was not redrawn.

## Life and work

Tunoshna, Moscow University, and the Steklov Institute [S1].

## Contribution and impact

The span used is 1925 to 1957. The coarse band is 20c_early. The turbulence papers are 1941 [S1].

## Childhood and education

Brought up by his mother's sister after his mother died at his birth [S1].

## Adult working worldview

The interview denies a necessity of faith in the eternal [S2]. It does not deny God. A stays below the bar. The physical papers support B 3 at 0.5. He would not plot.

## Heritage (context only)

The grandfather's nobility is context only [S1].

## Timing

He was 22 in 1925 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is mathematics [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that denies or places God. The turbulence papers.

## Research log

- 2026-12-31: Re-read the English PDF and the Vivos Voco Russian transcript of the 1983 interview. The Russian says faith in immortality is not necessary. A stays below the bar.
- 2026-12-26: Read MacTutor and the English PDF of the 1983 interview. A Russian web transcript of the same interview was seen and agrees on the necessity sentence. The papers were not opened.
