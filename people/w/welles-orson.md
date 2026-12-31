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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the web reprint of the March 1967 Playboy interview. Asked whether he believes in God, he says the subject is an unresolved interior dialog, that he may not be a believer but is religious, and that if asked whether the crucified rabbi was God the answer is no. He does not say where God is. A stays below the bar. Scores unchanged. Would not plot."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from the Britannica Kids scholars article by Michael Barson. A stays below the bar: in the 1967 Playboy interview he says he may not be a believer, and that the crucified rabbi was not God, and he also says he is religious. B UNKNOWN. Would not plot. Draft, not reviewed."}

identity:
  id: welles-orson
  display_name: "Orson Welles"
  roster:
    canonical_name: "Orson Welles"
    rank: 369
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: film
    field_bucket: arts
  full_name: {value: "George Orson Welles", certainty: 0.7, cites: [{source: S1, locator: "George Orson Welles"}], how_known: "The Britannica Kids scholars article. One source."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases: []

basics:
  birth:
    date: {value: "1915-05-06", certainty: 0.7, cites: [{source: S1, locator: "May 6, 1915"}], how_known: "The Britannica Kids article. One source."}
    place: {value: "Kenosha, Wisconsin", modern_name: "Kenosha, Wisconsin, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Kenosha, Wisconsin"}], how_known: "The article. One source."}
  death:
    date: {value: "1985-10-10", certainty: 0.7, cites: [{source: S1, locator: "October 10, 1985"}], how_known: "The article. One source."}
    place: {value: "Los Angeles, California", modern_name: "Los Angeles, California, United States", certainty: 0.7, cites: [{source: S1, locator: "Los Angeles, California"}], how_known: "The article. One source."}
  first_lasting_contribution_year: {value: 1941, certainty: 0.7, cites: [{source: S1, locator: "1941"}], how_known: "The article calls Citizen Kane one of the most influential films in the history of the art. Earlier theater and radio work is named, and the film is the lasting contribution the article leads with."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1941"}], how_known: "1941 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Wisconsin"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.5, cites: [{source: S1, locator: "Hollywood"}, {source: S1, locator: "Europe"}], how_known: "Citizen Kane was made in Hollywood. The article says he spent much of the next 25 years after 1949 in Europe. The region is held at 0.5 because the span crosses both.", alternatives: [{value: "Western Europe", note: "If the European years carry the region of work, the value is Western Europe. The first lasting film is American.", cites: [{source: S1, locator: "Europe"}]}]}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The article uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "Citizen Kane"}], how_known: "The films named are English-language."}
  occupations: {value: ["film director", "actor", "producer", "writer"], certainty: 0.7, cites: [{source: S1, locator: "actor, director, producer, and writer"}], how_known: "The article."}

contribution:
  primary_domain: visual_arts
  era_bucket: 20c_late
  fields: {value: ["film", "theater", "radio"], certainty: 0.7, cites: [{source: S1, locator: "1941"}, {source: S1, locator: "1973"}], how_known: "From Citizen Kane in 1941 to F for Fake in 1973. Most years of 1941-1973 fall in 1950-1999, so the coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Citizen Kane", year: 1941, kind: work, lasting: "The article calls it one of the most influential films in the history of the art, and arguably the greatest movie to come out of Hollywood.", certainty: 0.7, cites: [{source: S1, locator: "Citizen Kane"}], how_known: "The article. He is not a scientist under P30."}
    - {value: "The Magnificent Ambersons", year: 1942, kind: work, lasting: "The article says some critics treat it as the peak of his artistry, even after the studio recut.", certainty: 0.7, cites: [{source: S1, locator: "1942"}], how_known: "The article."}
    - {value: "Touch of Evil", year: 1958, kind: work, lasting: "The article calls it one of his finest and most personal films, and his last Hollywood film.", certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "The article."}
    - {value: "F for Fake", year: 1973, kind: work, lasting: "The article calls it probably his most intricate film, an essay on truth in art.", certainty: 0.7, cites: [{source: S1, locator: "1973"}], how_known: "The article."}
  evidence_of_impact:
    - {value: "The article says Citizen Kane is one of the most influential films in the history of the art.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "most-influential"}], how_known: "The article."}
  major_works:
    - {value: "Citizen Kane", year: 1941, kind: artwork, certainty: 0.7, cites: [{source: S1, locator: "1941"}], how_known: "The article."}
    - {value: "Touch of Evil", year: 1958, kind: artwork, certainty: 0.7, cites: [{source: S1, locator: "1958"}], how_known: "The article."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Citizen Kane is lasting original work in film. The article marks the influence.", certainty: 0.7, cites: [{source: S1, locator: "most-influential"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The Britannica article does not name the household religion. The Playboy interview says his mother was born a Catholic and later studied Oriental religions, and that his father was a total agnostic. That is his account of the parents, not a household creed scored here."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated on the Britannica page."}
  parents_and_household:
    - {value: "Mother Beatrice Ives, a concert pianist. Father Richard Welles, an inventor and businessman. The parents separated when he was four. The mother died when he was nine. The father died in 1930.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "Beatrice Ives"}], how_known: "The article."}
  household_circumstances: {value: "After the father's death in 1930 he became the ward of Maurice Bernstein, a Chicago doctor.", certainty: 0.7, cites: [{source: S1, locator: "Maurice Bernstein"}], how_known: "The article."}
  schooling:
    - {value: "Todd School, Woodstock, Illinois, entered 1926, graduated 1931.", stage: "grammar or secondary school", years: "1926-1931", certainty: 0.7, cites: [{source: S1, locator: "Todd School"}], how_known: "The article."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "Wisconsin"}], how_known: "Inferred. Not named."}
  notable_events:
    - {value: "The mother died when he was nine. The father died in 1930.", certainty: 0.7, cites: [{source: S1, locator: "when he was nine"}], how_known: "The article."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1941-1973", certainty: 0.7, cites: [{source: S1, locator: "1941"}, {source: S1, locator: "1973"}], how_known: "From Citizen Kane to F for Fake. He died in 1985. Later unfinished projects were not used to extend the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The interview does not say how science stands to religion."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "(interview) In 1967 he says he may not be a believer, that he is certainly religious, and that the crucified rabbi was not God. He also says he accepts the divinity of Christ in a strange way, and that the myth is true as a drama of human uniqueness. The sentences pull apart. CHRIST and ATHE are both live, and neither is scored.", note: "The interview is the evidence, and it does not settle a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "He says he accepts the divinity of Christ in a strange way. He also says the crucified rabbi was not God. Not scored."}
    - {code: ATHE, reason: "He says he may not be a believer. The may is a hedge, and he says he is religious. Not scored."}
    - {code: AGNOS, reason: "He says the question is a constant interior dialog he has not resolved. That is close to suspension, and he also says he is religious. Not scored."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) He says he may not be a believer, and that the crucified rabbi was not God. He also says he is religious and that he accepts the divinity of Christ in a strange way. He does not say where God is, and the denial is limited to that identification.", note: "The interview does not settle a locus."}
    B_cause: {value: UNKNOWN, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). The interview does not say whether physical events have exceptions."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was read."}
    D_authority: {value: UNKNOWN, how_known: "He says the accumulation of faith creates its own veracity, in a Jungian sense. That is about myth, not a ranking of revelation against observation on facts of nature."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar, and B is unknown. The test cannot come out true or false (P4).", note: "He would not plot."}
  statements:
    - text: "I may not be a believer, but I'm certainly religious. In a strange way, I even accept the divinity of Christ. [...] If you ask me whether the rabbi who was crucified was God, the answer is no."
      cites: [{source: S2, locator: "may not be a believer"}]
      date: "1967"
      context: "Playboy interview with Kenneth Tynan, March 1967, answering whether he believes in God. He has just said the subject is a constant interior dialog he has not resolved enough to communicate."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "(interview) Read on a web reprint of the Playboy interview. The magazine was not in hand. The cuts are marked. The sentences do not settle a locus."
  changes_over_life: []
  coder_notes: "Coder's call: A and the code stay below the bar. The 1967 answers pull apart. B stays unknown. He would not plot. A later reported remark that he was an atheist was not used: it is reported speech. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The interview describes the parents. A heritage label of birth was not scored from that."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1941-1973", certainty: 0.7, cites: [{source: S1, locator: "1941"}, {source: S1, locator: "1973"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 26, certainty: 0.7, cites: [{source: S1, locator: "1915"}, {source: S1, locator: "1941"}], how_known: "1941 minus 1915, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is below the bar. B is unknown.", certainty: 0.7, cites: [{source: S2, locator: "1967"}], how_known: "The interview."}
  worldview_during_major_work: {value: "The 1967 interview, inside the span, does not settle a locus.", certainty: 0.7, cites: [{source: S2, locator: "1967"}], how_known: "The interview."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is film. No geometric form was scored.", certainty: 0.7, cites: [{source: S1, locator: "Citizen Kane"}], how_known: "The article. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was scored. Lane B only."}
  circle_present: {value: "unclear", rationale: "No sentence was scored that identifies a God with the world, or that denies one.", certainty: 0.5, cites: [{source: S2, locator: "may not be a believer"}], how_known: "The interview. Lane B only."}
  reading: "Lane B, as belief, not a finding. A locus below the bar is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The interview is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: mixed
    detail: "In 1967 he says he may not be a believer and that he is certainly religious, and that he accepts the divinity of Christ in a strange way."
    cites: [{source: S2, locator: "certainly religious"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent."
  practice_gap:
    gap: mixed
    evidence: "He says he is religious and also that he may not be a believer. No church practice of his own was stated on the pages used."
    cites: [{source: S2, locator: "may not be a believer"}]

institutions:
  - {value: "Todd School", role: "student, 1926-1931", kind: other, years: "1926-1931", certainty: 0.7, cites: [{source: S1, locator: "Todd School"}], how_known: "The article."}
  - {value: "Mercury Theatre", role: "cofounder, 1937", kind: other, years: "1937", certainty: 0.7, cites: [{source: S1, locator: "Mercury Theatre"}], how_known: "The article."}
  - {value: "RKO", role: "contract from 1939", kind: commercial, years: "from 1939", certainty: 0.7, cites: [{source: S1, locator: "RKO"}], how_known: "The article."}
collaborators:
  - {value: "Herman J. Mankiewicz, coscriptwriter of Citizen Kane", relation: collaborator, certainty: 0.7, cites: [{source: S1, locator: "Herman J. Mankiewicz"}], how_known: "The article. No roster id."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 369"}], how_known: "The study roster."}
  controversies:
    - {value: "The article records the Hearst campaign against Citizen Kane and the studio recuts of later films. That is not a worldview score.", certainty: 0.7, cites: [{source: S1, locator: "Hearst"}], how_known: "The article."}
  data_quality_flags:
    - "Life facts rest on one Britannica article by Michael Barson."
    - "The Playboy interview was read on a web reprint. The magazine was not in hand."
  open_questions:
    - "A sentence that settles whether he believes in God. The 1967 interview does not."
    - "A sentence on whether events have exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Michael Barson"
    citation: "Barson, Michael. 'Orson Welles.' Britannica Kids, Scholars. Born 6 May 1915, Kenosha. Died 10 October 1985, Los Angeles. Citizen Kane, 1941. The Magnificent Ambersons, 1942. Touch of Evil, 1958. F for Fake, 1973. https://kids.britannica.com/scholars/article/Orson-Welles/76493"
    url: "https://kids.britannica.com/scholars/article/Orson-Welles/76493"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. One source for the life facts, so those stay at 0.7."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions, collaborators]
  - id: S2
    type: primary
    kind: other
    author: "Orson Welles"
    year: 1967
    citation: "Welles, Orson. Interview with Kenneth Tynan. Playboy, March 1967. Web reprint, Scraps from the Loft. https://scrapsfromtheloft.com/movies/orson-welles-playboy-interview/"
    url: "https://scrapsfromtheloft.com/movies/orson-welles-playboy-interview/"
    accessed: 2026-12-26
    reliability_note: "A web reprint of the interview. Used for the God answers. Not used to settle A."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity, timing]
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

# Orson Welles

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Orson Welles was born on 6 May 1915 in Kenosha and died on 10 October 1985 in Los Angeles [S1]. Citizen Kane is 1941 [S1]. In 1967 he said he may not be a believer, and that the crucified rabbi was not God, and he also said he was religious [S2]. A stays below the bar. B is unknown. He would not plot. The chart image was not redrawn.

## Life and work

Kenosha, Todd School, the Mercury Theatre, and Hollywood [S1].

## Contribution and impact

The span used is 1941 to 1973. The coarse band is 20c_late.

## Childhood and education

Todd School [S1]. The household religion was not scored from the Britannica page.

## Adult working worldview

The 1967 interview does not settle a locus [S2]. B is unknown. He would not plot.

## Heritage (context only)

No heritage line was taken from the pages used.

## Timing

He was 26 in 1941 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is film [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that settles the God question. A sentence on physical events.

## Research log

- 2026-12-26: Read the Britannica Kids scholars article and a web reprint of the 1967 Playboy interview. A later reported atheist remark was not used.
- 2026-12-31: Re-read the Playboy interview. The crucified rabbi was not God. A stays below the bar.
