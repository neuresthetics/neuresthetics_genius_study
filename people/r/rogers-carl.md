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
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the opening chapter of On Becoming a Person in a web PDF. He says neither the revelations of God nor man can take precedence over his own direct experience. That ranks authority. It does not place God, and it does not deny God. A stays below the bar. D moves from unknown to 4 at 0.7. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Britannica scholars and Encyclopedia.com. In a 1975 workshop answer he says a force is in us, not somewhere up there, and that he prefers to call it lawful rather than religious. A stays below the bar. B 3 at 0.5 from the counseling studies. Would not plot. Draft, not reviewed."}

identity:
  id: rogers-carl
  display_name: "Carl Rogers"
  roster:
    canonical_name: "Carl Rogers"
    rank: 259
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: psychology
    field_bucket: psychology / neuroscience
  full_name: {value: "Carl Ransom Rogers", certainty: 1.0, cites: [{source: S1, locator: "Carl Ransom Rogers"}, {source: S2, locator: "Carl Ransom Rogers"}], how_known: "Britannica and Encyclopedia.com."}
  native_name: {value: UNKNOWN, how_known: "The pages read use the name in Latin letters."}
  aliases: []

basics:
  birth:
    date: {value: "1902-01-08", certainty: 1.0, cites: [{source: S1, locator: "January 8, 1902"}, {source: S2, locator: "January 8, 1902"}], how_known: "Britannica and Encyclopedia.com."}
    place: {value: "Oak Park, Illinois, U.S.", modern_name: "Oak Park, United States", polity_then: "United States", certainty: 1.0, cites: [{source: S1, locator: "Oak Park, Illinois"}, {source: S2, locator: "Oak Park, Illinois"}], how_known: "Two sources."}
  death:
    date: {value: "1987-02-04", certainty: 0.7, cites: [{source: S1, locator: "February 4, 1987"}, {source: S2, locator: "1987"}], how_known: "Britannica gives the day. Encyclopedia.com gives 1987. The day rests on one source, so 0.7."}
    place: {value: "La Jolla, California", certainty: 0.7, cites: [{source: S1, locator: "La Jolla, California"}], how_known: "Britannica. One source."}
  first_lasting_contribution_year: {value: 1942, certainty: 0.7, cites: [{source: S1, locator: "Counseling and Psychotherapy (1942)"}], how_known: "Britannica. One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1942"}], how_known: "1942 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 1.0, cites: [{source: S1, locator: "Illinois, U.S."}, {source: S2, locator: "Illinois"}], how_known: "The United States is North America."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Ohio State"}, {source: S2, locator: "University of Chicago"}], how_known: "Rochester, Ohio, Chicago, Wisconsin, and La Jolla. The United States is North America."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Britannica uses he."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S3, locator: "the transcript"}], how_known: "The 1975 answers are in English."}
  occupations: {value: ["psychologist", "psychotherapist", "professor"], certainty: 1.0, cites: [{source: S1, locator: "psychologist"}, {source: S2, locator: "psychotherapist"}], how_known: "Britannica and Encyclopedia.com."}

contribution:
  primary_domain: psychology
  era_bucket: 20c_late
  fields: {value: ["psychotherapy", "counseling"], certainty: 0.7, cites: [{source: S1, locator: "client-centred"}, {source: S2, locator: "person-centered"}], how_known: "The dated window used is 1942 to 1961. More of those years fall in 1950-1999, so the coarse band is 20c_late."}
  lasting_original_contributions:
    - {value: "Counseling and Psychotherapy, the nondirective approach", year: 1942, kind: work, lasting: "Britannica says that in it he suggested that clients, with an understanding and accepting therapist, can resolve difficulties and restructure their lives.", certainty: 0.7, cites: [{source: S1, locator: "1942"}], how_known: "Britannica."}
    - {value: "Client-Centered Therapy, and the Chicago studies of the method", year: 1951, kind: work, lasting: "Britannica says that at Chicago he conducted studies of the effectiveness of his methods, and that the findings appeared in Client-Centered Therapy (1951).", certainty: 0.7, cites: [{source: S1, locator: "1951"}], how_known: "Britannica."}
    - {value: "On Becoming a Person", year: 1961, kind: work, lasting: "Britannica calls it one of his best-known books.", certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "Britannica. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Encyclopedia.com: the only psychologist to receive both the Distinguished Professional Contribution award and the Distinguished Scientific Contribution award of the American Psychological Association", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "Distinguished Scientific Contribution"}], how_known: "Encyclopedia.com. One source."}
  major_works:
    - {value: "Counseling and Psychotherapy", year: 1942, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1942"}], how_known: "Britannica."}
    - {value: "On Becoming a Person", year: 1961, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1961"}], how_known: "Britannica."}
  honours:
    - {value: "President of the American Psychological Association", year: 1946, certainty: 0.7, cites: [{source: S2, locator: "1946"}], how_known: "Encyclopedia.com."}
  definition_fit: {value: "clearly meets", rationale: "The client-centered approach is lasting original work. Britannica treats it as the work he originated.", certainty: 0.7, cites: [{source: S1, locator: "originated"}], how_known: "Britannica."}

childhood:
  family_religion: {value: "Encyclopedia.com says his mother had strong fundamentalist religious convictions.", certainty: 0.7, cites: [{source: S2, locator: "fundamentalist"}], how_known: "Encyclopedia.com. Childhood, off the adult score (P29)."}
  family_religious_practice: {value: "Drinking, smoking, dancing, and playing cards were treated as sinful in the home.", certainty: 0.7, cites: [{source: S2, locator: "sinful"}], how_known: "Encyclopedia.com."}
  parents_and_household:
    - {value: "Fourth of six children of Walter and Julia (Cushing) Rogers. The father was a contractor, engineer, and farmer.", certainty: 0.7, cites: [{source: S2, locator: "Walter and Julia"}], how_known: "Encyclopedia.com."}
  household_circumstances: {value: "Raised in Oak Park, then with farm chores.", certainty: 0.7, cites: [{source: S2, locator: "farm chores"}], how_known: "Encyclopedia.com."}
  schooling:
    - {value: "University of Wisconsin, then Union Theological Seminary, then Teachers College, Columbia. M.A. 1928 and Ph.D. 1931, in Britannica's dating.", stage: university, years: "to 1931", certainty: 0.7, cites: [{source: S1, locator: "1931"}, {source: S2, locator: "Teachers College"}], how_known: "Britannica and Encyclopedia.com. Encyclopedia.com dates the master's degree to 1926. The doctorate year used is Britannica's 1931."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "He read his father's books on scientific farming and studied the life cycle of moths.", certainty: 0.7, cites: [{source: S2, locator: "moths"}], how_known: "Encyclopedia.com."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "A six-month trip to China with other Christian students, in his junior year.", certainty: 0.7, cites: [{source: S2, locator: "China"}], how_known: "Encyclopedia.com. This is late adolescence."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1942-1961", certainty: 0.7, cites: [{source: S1, locator: "1942"}, {source: S1, locator: "1961"}], how_known: "From Counseling and Psychotherapy to On Becoming a Person."}
  nominal_affiliations:
    - {value: "He left Union Theological Seminary. Encyclopedia.com quotes his later account that he could not work where he would be required to believe in some specific religious doctrines.", certainty: 0.7, cites: [{source: S2, locator: "specific religious doctrines"}], how_known: "Encyclopedia.com, quoting his 1967 autobiography. The autobiography page was not opened. Membership and departure are not the code."}
  self_described_science_religion_relation: {value: "In the 1975 answer he says that if he has any religious point of view, it is a force in the universe that can be released, a force in us, not somewhere up there. He then says he prefers to call it lawful rather than religious.", certainty: 0.7, cites: [{source: S3, locator: "not a force somewhere up there"}], how_known: "(interview) The Person-Centered Journal transcript of the 1975 workshop."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The 1975 answer offers a force in us and then refuses the word religious. He does not say there is no God, and he does not confess a God. ATHE and CHRIST were considered and not coded.", note: "The force sentence is quoted. It does not settle a code."}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Against: he does not deny God in the answer read. He refuses the word religious for the force."}
    - {code: CHRIST, reason: "The seminary years and the China trip. Against: he left the seminary, and the 1975 answer does not confess Christ."}
    - {code: SECHUM, reason: "The humanistic movement is in the question put to him. He does not take humanist as his public identity in the answer read."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "(interview) Scored on the locus. He says the force is in us, not somewhere up there, and not in the past. He also says he does not like to call that point of view religious, and that he would prefer to call it lawful. A force he will not call religious is not a stated place of God, and it is not a denial that God exists. Alternative 3 if the force he offers as his religious point of view is an immanent sacred force. He refuses that label in the next answer.", note: "The 1975 answer was the passage checked. A stays below the bar.", cites: [{source: S3, locator: "force in us"}, {source: S3, locator: "lawful"}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, support: single, cites: [{source: S1, locator: "studies to determine the effectiveness"}], how_known: "Scored on the account of nature (P6). He is a scientist under P35: Britannica says he conducted studies of the effectiveness of the method, and those studies are testable claims about persons. No sentence of his was scored that says the order of events has no exceptions. The 1975 'lawfulness' is about the process of change in a group, not a law of physical events. P35: the work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the counseling studies are read as an exceptionless account, B is 4. Britannica does not say that.", cites: [{source: S1, locator: "studies"}]}, {value: BELOW_THRESHOLD, note: "If the therapy is read as interpretive work rather than a testable theory of organisms, B stays below the bar. Britannica says he conducted studies of effectiveness.", cites: [{source: S1, locator: "effectiveness"}]}], rationale: "Leans LIO, from the work alone: the Chicago studies treat the counseling method as something whose effectiveness can be tested. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "No sentence on reward or punishment was scored."}
    D_authority: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S5, locator: "revelations of God nor man"}], how_known: "The 1961 chapter says experience is the highest authority, and that neither the revelations of God nor man can take precedence over his own direct experience. That puts his experience above revelation. Certainty 0.7 because the page is a web PDF. Alternative 3 if the sentence ranks authority only inside therapy and leaves revelation a say in another domain. He says nothing can take precedence.", alternatives: [{value: 3, note: "If the sentence is only about how he tests a theory of therapy, D is 3. He says experience is the highest authority, and that revelations of God cannot take precedence.", cites: [{source: S5, locator: "highest authority"}]}], rationale: "At the LIO pole on authority: his own experience outranks revelation. He does not keep a domain in which revelation has the final say."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The counseling studies are one domain. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test needs A (P4).", note: "He would not plot."}
  statements:
    - text: "if I have any religious point of view, it is that whatever is going on here at the best moments in our small groups, or at the best moments in our community groups, is some sort of a force in the universe that can be released. I think it is a force in us, not a force somewhere up there, not a force in the past."
      cites: [{source: S3, locator: "force in us"}]
      date: "1975-08"
      context: "Answer at the Mills College workshop, transcribed by Kim C. Francis. Asked about Christianity and the humanistic movement."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The next answer says he does not like to call the point of view religious. A stays below the bar."
    - text: "No, I don't like to call it religious because I would prefer to call it lawful. There is something lawful about the fact that a spirit of that kind exists and can be released."
      cites: [{source: S3, locator: "lawful"}]
      date: "1975-08"
      context: "The follow-up, when asked whether that point of view is a religious point."
      axes: [A_locus, B_cause]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The lawfulness here is the release of that spirit in a group. It was not scored as B."
    - text: "Neither the Bible nor the prophets — neither Freud nor research — neither the revelations of God nor man — can take precedence over my own direct experience."
      cites: [{source: S5, locator: "revelations of God nor man"}]
      date: "1961"
      context: "On Becoming a Person, the opening chapter. He has said experience is the highest authority."
      axes: [D_authority, A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Read in a web PDF of the chapter. The sentence ranks authority. It does not place or deny God."
  changes_over_life:
    - {value: "Encyclopedia.com says the college years brought a break with his parents' orientation, and that at Union he concluded he could not work where a specific doctrine was required.", certainty: 0.7, cites: [{source: S2, locator: "Union Theological Seminary"}], how_known: "Encyclopedia.com. The adult score uses the 1975 answer."}
  coder_notes: "Coder's call: A stays below the bar. The force is in us, and he will not call it religious. B is 3 at 0.5 from the counseling studies. He would not plot. The 1975 answers are after the 1942-1961 span. No change of view is documented, so they count (P31), and the interview ceiling still applies. They did not clear A."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Born in Oak Park, Illinois.", certainty: 1.0, cites: [{source: S1, locator: "Oak Park"}, {source: S2, locator: "Oak Park"}], how_known: "Two sources. Context only."}
  religious_heritage_by_birth: {value: "Fundamentalist household, in Encyclopedia.com's account of the mother.", certainty: 0.7, cites: [{source: S2, locator: "fundamentalist"}], how_known: "Encyclopedia.com. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1942-1961", certainty: 0.7, cites: [{source: S1, locator: "1942"}, {source: S1, locator: "1961"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 40, certainty: 0.7, cites: [{source: S1, locator: "1902"}, {source: S1, locator: "1942"}], how_known: "1942 minus 1902 (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work. A is below the bar."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No statement was scored at 3 or 4.", certainty: 0.7, cites: [{source: S3, locator: "lawful"}], how_known: "The 1975 answer."}
  worldview_during_major_work: {value: "The 1975 answer is after the span. No change of view is documented, so it counts for the span (P31). It did not settle A.", certainty: 0.5, cites: [{source: S3, locator: "1975"}], how_known: "The workshop transcript."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The work includes outcome studies. It is not a formal system.", certainty: 0.5, cites: [{source: S1, locator: "studies"}], how_known: "Britannica. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.5, cites: [{source: S1, locator: "Teachers College"}], how_known: "Lane B only."}
  circle_present: {value: "unclear", rationale: "The force sentence was not scored as a locus.", certainty: 0.5, cites: [{source: S3, locator: "force in us"}], how_known: "Lane B only."}
  reading: "Lane B, as belief, not a finding. A force he will not call religious, with no scored locus, is not the mid-basin shape."
  notes: "The transcript is Lane A. This block does not change the chart image."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "In 1975 he says he does not like to call his view religious. No adult church membership was stated in the pages used."
    cites: [{source: S3, locator: "lawful"}]
  conformity_pressure:
    level: unknown
    evidence: "The fundamentalist household is childhood. The pages read do not document an adult sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No adult stated affiliation was settled, so there is nothing to compare."

institutions:
  - {value: "Ohio State University", role: "professor of clinical psychology", years: "1940-1945", kind: university, certainty: 1.0, cites: [{source: S1, locator: "1940"}, {source: S2, locator: "Ohio State (1940-1945)"}], how_known: "Britannica and Encyclopedia.com."}
  - {value: "University of Chicago", role: "professor of psychology", years: "1945-1957", kind: university, certainty: 1.0, cites: [{source: S1, locator: "1945–57"}, {source: S2, locator: "University of Chicago (1945-1957)"}], how_known: "Britannica and Encyclopedia.com."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 259"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "Britannica dates the master's degree to 1928. Encyclopedia.com dates it to 1926."
    - "The 1975 answers were read in the Person-Centered Journal PDF. The tape was not heard."
    - "The 1967 autobiography sentence on doctrine is Encyclopedia.com's quotation. The autobiography was not opened."
    - "The 1961 chapter was read in a web PDF. A publisher's text was not compared."
  open_questions:
    - "A sentence of his that denies God, or that places a God. That would move A."
    - "A sentence of his that says events have no exceptions."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Britannica Editors"
    citation: "Carl Rogers. Britannica Kids, Scholars. Born 8 January 1902, Oak Park. Died 4 February 1987, La Jolla. Counseling and Psychotherapy, 1942. Client-Centered Therapy, 1951. On Becoming a Person, 1961. https://kids.britannica.com/scholars/article/Carl-Rogers/83732"
    url: "https://kids.britannica.com/scholars/article/Carl-Rogers/83732"
    accessed: 2026-12-26
    reliability_note: "The Britannica scholars article."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, timing, institutions]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Encyclopedia.com"
    citation: "Carl Ransom Rogers. Encyclopedia.com. Born 8 January 1902, Oak Park, Illinois. Fundamentalist household. Union Theological Seminary. Died 1987. https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/carl-ransom-rogers"
    url: "https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/carl-ransom-rogers"
    accessed: 2026-12-26
    reliability_note: "A Gale biography on Encyclopedia.com."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, religion_conformity]
  - id: S3
    type: primary
    kind: "journal article"
    author: "Carl Rogers, speaker; Kim C. Francis, transcriber"
    year: 2009
    citation: "Francis, Kim C. 'Questions and Answers: Two Hours with Carl Rogers.' The Person-Centered Journal, vol. 16, 2009. Workshop at Mills College, August 1975. 'a force in us, not a force somewhere up there.' 'I would prefer to call it lawful.' https://adpca.org/wp-content/uploads/2020/12/16_3.pdf"
    url: "https://adpca.org/wp-content/uploads/2020/12/16_3.pdf"
    accessed: 2026-12-26
    reliability_note: "A published transcript of a workshop recording. The transcriber says he edited speech fillers and did not alter the meaning."
    source_quality: "primary / own words"
    used_for: [worldview, timing, religion_conformity]
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "Carl R. Rogers"
    year: 1961
    citation: "Rogers, Carl R. On Becoming a Person. Boston: Houghton Mifflin, 1961. Opening chapter, 'This is Me.' 'neither the revelations of God nor man — can take precedence over my own direct experience.' Web PDF. https://psy-akademie.at/fileadmin/Media/WPA/Ausbildungen/PSYCHOTHERAPEUTISCHES_PROPAEDEUTIKUM_A-PP/Unterlagen/A.2/Carl_Rogers_On_Becoming_a_Person_Chapter_1_this_is_me.pdf"
    url: "https://psy-akademie.at/fileadmin/Media/WPA/Ausbildungen/PSYCHOTHERAPEUTISCHES_PROPAEDEUTIKUM_A-PP/Unterlagen/A.2/Carl_Rogers_On_Becoming_a_Person_Chapter_1_this_is_me.pdf"
    accessed: 2026-12-31
    reliability_note: "His chapter, read as a web PDF. Used for the authority sentence. Not used to score A."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S4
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

# Carl Rogers

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Carl Rogers was born on 8 January 1902 in Oak Park and died on 4 February 1987 in La Jolla [S1] [S2]. He wrote Counseling and Psychotherapy in 1942 [S1]. In 1975 he said a force is in us, not somewhere up there, and that he preferred to call that lawful rather than religious [S3]. A stays below the bar. B is 3 at 0.5 from the counseling studies. He would not plot. The chart image was not redrawn.

## Life and work

Oak Park, the seminary he left, and the universities [S1] [S2].

## Contribution and impact

The span used is 1942 to 1961. The coarse band is 20c_late.

## Childhood and education

A fundamentalist household, in Encyclopedia.com's account [S2]. Wisconsin, Union, and Teachers College [S1] [S2].

## Adult working worldview

The 1975 answer does not place a God and does not deny one [S3]. The 1961 chapter says revelations of God cannot take precedence over his experience [S5]. A stays below the bar. D is 4 at 0.7. B is 3 at 0.5. He would not plot.

## Heritage (context only)

The household faith is context only [S2].

## Timing

He was 40 in 1942 [S1].

## Lane B notes (labeled belief model)

The work includes outcome studies [S1]. No circle was scored. Belief, not a finding.

## Open questions

A sentence that denies God, or that places a God.

## Research log

- 2026-12-31: Read the opening chapter of On Becoming a Person in a web PDF. The revelations sentence ranks authority and does not settle A. D is 4 at 0.7.
- 2026-12-26: Read Britannica scholars, Encyclopedia.com, and the 1975 workshop transcript. The force sentence was checked and did not settle A, because he refuses the word religious. B is 3 at 0.5 from the studies. The chart image was not redrawn.
