---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-12
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the November 1999 Linux Journal interview and the Britannica article body. primary_system ATHE at 0.7. A 4 at 0.7. B 3 at 0.5 under P41 (alt 4). C, D, E UNKNOWN. mid_basin false at 0.7. Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: torvalds-linus
  display_name: "Linus Torvalds"
  roster:
    canonical_name: "Linus Torvalds"
    rank: 345
    F: 2
    models: [Gemini, GPT]
    band: "extended (2)"
    status: core
    field: computer-science
    field_bucket: computer science / AI
  full_name: {value: "Linus Torvalds", certainty: 1.0, cites: [{source: S1, locator: "title and his answers"}, {source: S2, locator: "lede"}], how_known: "The interview prints his name, and he answers in the first person. The Britannica article body uses the same name."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English. No other form of the name is given."}
  aliases: []

basics:
  birth:
    date: {value: "1969-12-28", certainty: 1.0, cites: [{source: S1, locator: "December 28, 1969"}, {source: S2, locator: "lede"}], how_known: "He states the day in the interview. The Britannica article body gives the same day. The Top Questions box on that page was not used."}
    place: {value: "Helsinki, Finland", modern_name: "Helsinki, Finland", polity_then: "Finland", certainty: 1.0, cites: [{source: S1, locator: "Helsinki, Finland"}, {source: S2, locator: "lede"}], how_known: "He says Helsinki, Finland. The article body agrees. Finland is the country both name."}
  death:
    date: {value: UNKNOWN, how_known: "The 1999 interview and the Britannica article treat him as living. No death date was in the pages read."}
    place: {value: UNKNOWN, how_known: "No death place was in the pages read."}
  first_lasting_contribution_year: {value: 1991, certainty: 1.0, cites: [{source: S1, locator: "Spring of 1991"}, {source: S2, locator: "In 1991"}], how_known: "He dates the start of Linux to the spring of 1991. The article body says that in 1991 he posted the system and released the source. Kernel 1.0 in 1994 is later."}
  era_bucket: {value: "1950 on", certainty: 1.0, cites: [{source: S1, locator: "1991"}, {source: S2, locator: "1994"}], how_known: "1991 and 1994 are both in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 1.0, cites: [{source: S1, locator: "Finland"}, {source: S2, locator: "Finland"}], how_known: "Finland is Northern Europe in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Helsinki University"}, {source: S2, locator: "University of Helsinki"}], how_known: "Linux in 1991-1994 is the Helsinki work. He moved to California for Transmeta in 1997, after that span. The later place is not the span."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "he"}], how_known: "The article body uses he. He does not state a label in the interview."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the interview"}, {source: S2, locator: "the article"}], how_known: "The interview is English, and the article describes the public release in that language. A Finnish text of the kernel notes was not opened."}
  occupations: {value: ["computer scientist", "software engineer"], certainty: 0.7, cites: [{source: S2, locator: "computer scientist"}, {source: S1, locator: "I'm just an engineer"}], how_known: "The article body calls him a computer scientist. In the interview he calls himself an engineer."}

contribution:
  primary_domain: computer_science
  era_bucket: 20c_late
  fields: {value: ["computer science", "operating systems"], certainty: 0.7, cites: [{source: S1, locator: "computer sciences"}, {source: S2, locator: "Linux"}], how_known: "The dated window is 1991 through the 1994 kernel 1.0. Both years are in 20c_late. Git is named only in the page's Top Questions box, which was not used."}
  lasting_original_contributions:
    - {value: "Linux, a free Unix-like operating system kernel whose source he released for others to change", year: 1991, kind: invention, lasting: "The article body says kernel 1.0 was out in 1994, and that Linux, with Apache, accounts for most of the servers on the Internet, and that Android and Chrome OS use a Linux kernel.", certainty: 1.0, cites: [{source: S1, locator: "Spring of 1991"}, {source: S2, locator: "In 1991"}], how_known: "His date and the article body's account of the 1991 release. Not a theory of a physical system, so he is not a scientist for B (P30)."}
    - {value: "Linux kernel version 1.0", year: 1994, kind: work, lasting: "The article body treats 1.0 as the release after other programmers had helped retool the code.", certainty: 0.7, cites: [{source: S2, locator: "by 1994"}], how_known: "The article body. The interview does not give 1994. This is the latest dated result in the pages read."}
  evidence_of_impact:
    - {value: "Linux became the kernel under Android and Chrome OS, and, with Apache, accounts for most Internet servers", kind: "institutional or technological lineage", certainty: 0.7, cites: [{source: S2, locator: "Android"}], how_known: "The article body. The company announcements were not opened."}
    - {value: "Millennium Technology Prize, 2012, from Technology Academy Finland", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "2012"}], how_known: "The article body."}
  major_works:
    - {value: "Linux kernel", year: 1991, kind: other, certainty: 1.0, cites: [{source: S1, locator: "Spring of 1991"}, {source: S2, locator: "In 1991"}], how_known: "The operating system, not a separate book."}
  honours:
    - {value: "Millennium Technology Prize", year: 2012, certainty: 0.7, cites: [{source: S2, locator: "2012"}], how_known: "The article body."}
  definition_fit: {value: "clearly meets", rationale: "Linux is a lasting original operating-system kernel, still in use, and he released it.", certainty: 0.7, cites: [{source: S2, locator: "Linux"}], how_known: "The article body."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "He describes Finland's church tax and says many people there are religious. He does not state his parents' religion or his own childhood church."}
  family_religious_practice: {value: UNKNOWN, how_known: "No family practice is described. The church-tax sentences are about the country."}
  parents_and_household:
    - {value: "His parents divorced when he was small. He lived with his mother and also his grandparents. His mother worked as a translator for a Finnish newspaper. His father was a radio journalist.", role: parents, certainty: 0.7, cites: [{source: S1, locator: "parents got divorced"}], how_known: "The interview. The parents' names are not given."}
    - {value: "One sister, sixteen months younger. He also names a half brother nine years younger, and two further half brothers younger than his older daughter.", role: siblings, certainty: 0.7, cites: [{source: S1, locator: "one sister"}], how_known: "The interview. Names are not given."}
    - {value: "His mother's father was a professor of statistics at the University of Helsinki. He owned a home computer, had Linus type programs, and died when Linus was 15.", role: "maternal grandfather", certainty: 0.7, cites: [{source: S1, locator: "grandfather"}, {source: S2, locator: "age 10"}], how_known: "The interview names the post and the death at 15. The article body says that at age 10 he programmed on his grandfather's Commodore VIC-20. He says ten or eleven. The machine name is only in the article."}
  household_circumstances: {value: "He grew up in central Helsinki. His mother worked, so he spent a large part of the time at his grandparents' house. The family treated reading, and knowing English, as important.", certainty: 0.7, cites: [{source: S1, locator: "central parts of Helsinki"}], how_known: "The interview."}
  schooling:
    - {value: "University of Helsinki, computer science, master's degree in 1996. He says the degree took him about eight years, and that he also taught there.", stage: university, run_by: "state or municipal", years: "to 1996", certainty: 0.7, cites: [{source: S1, locator: "Helsinki University"}, {source: S2, locator: "M.S., 1996"}], how_known: "He distinguishes the University of Helsinki from the Helsinki University of Technology and says he went to the former. The article body dates the master's to 1996. The start year is not printed."}
  early_mathematics: {value: "other", certainty: 0.7, cites: [{source: S1, locator: "ten or eleven"}, {source: S2, locator: "age 10"}], how_known: "Before university he programmed on his grandfather's computer. That is not a school course in Euclid or algebra. University complexity analysis is after that."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Definition-to-consequence work before about 18 is not described. The complexity course is at the university."}
  early_science_exposure:
    - {value: "He says that when he was small he thought quantum physics was the most interesting thing, and that the interest was not tied to one person. Einstein is the scientist he names.", certainty: 0.7, cites: [{source: S1, locator: "quantum physics"}], how_known: "The interview. No age, no course, and no book title."}
  key_early_reading: []
  childhood_mentors:
    - {value: "His maternal grandfather, professor of statistics at the University of Helsinki, who had him type programs on a home computer", certainty: 0.7, cites: [{source: S1, locator: "granddad"}], how_known: "He says that if he had to pick anyone it would be his grandfather, and that the grandfather got him into math and computers. The name is not given."}
  languages_in_childhood: {value: UNKNOWN, how_known: "He says the family thought it good to know English. He does not name the language of the home. Helsinki schooling is not used here as a guess."}
  notable_events:
    - {value: "His parents divorced when he was small, and his grandfather died when he was 15", certainty: 0.7, cites: [{source: S1, locator: "died when I was 15"}], how_known: "The interview."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1991-1994", certainty: 0.7, cites: [{source: S1, locator: "Spring of 1991"}, {source: S2, locator: "by 1994"}], how_known: "From the start of Linux to kernel 1.0, the latest dated result in the pages read. He is living. Later maintenance is not given a year here."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "In the 1999 interview he says he is completely a-religious, an atheist, and that treating the creation of nature as a miracle gives people an excuse and takes away from seeing that it is incredible the thing happened at all.", certainty: 0.7, cites: [{source: S1, locator: "a-religious"}], how_known: "(interview) One printed interview. A 1999 San Jose Mercury News line that quote sites render as agnostic was not opened."}
  primary_system: {value: ATHE, basis: recorded_interview, certainty: 0.7, cites: [{source: S1, locator: "atheist"}], how_known: "(interview) He says atheist, and he rejects a miraculous creation in favor of the fact that nature happened. That is positive naturalism, not a suspension and not a humanist-movement label. The two-part PANT test is not met: he does not identify a God with nature. A reported agnostic sentence was not opened and is not an alternative here."}
  secondary_system: {value: UNKNOWN, how_known: "No second system. He does not describe an earlier creed he kept."}
  candidate_codes_considered:
    - {code: ATHE, reason: "He says atheist, and he treats a miraculous creation as the wrong account of nature."}
    - {code: AGNOS, reason: "Not in the interview that was read. A reported 'agnostic' sentence was not opened, so it stays the alternative, not the value."}
    - {code: PANT, reason: "Against: wonder at the fact that nature happened is not an identity of God and nature, and he does not use a God-word for the world."}
    - {code: SECHUM, reason: "Against: he speaks of morals without religion, and he does not name a humanist movement as his public identity."}
    - {code: CHRIST, reason: "Against: he says atheist, and he uses Catholicism as an example of rules he finds distasteful."}
  lio_axes:
    A_locus: {value: 4, basis: recorded_interview, certainty: 0.7, cites: [{source: S1, locator: "atheist"}], how_known: "(interview) He says atheist, and he rejects a creator whose act is a miracle. The interview does not also call him agnostic, so the P38 cap is not applied. The unread Mercury News line is the reason AGNOS is named on the code, not a second score here.", alternatives: [{value: 3, note: "If 'incredible that something like this could have happened' keeps a remainder that is not the world itself, A is 3. He does not name that remainder as a God.", cites: [{source: S1, locator: "in the first place"}]}], rationale: "LIO pole: no transcendent maker. He refuses the picture in which nature was just created and the creation is a miracle. What he keeps is that it is incredible the thing happened."}
    B_cause: {value: 3, basis: recorded_interview, certainty: 0.5, cites: [{source: S1, locator: "nature was just created"}], how_known: "(interview) Scored on his account of nature (P6). He is not a scientist (P30): Linux is not a theory of a physical system. P41: a non-scientist who rejects a miraculous creation, and does not say the later course of nature has no exceptions, is B 3 at 0.5, with 4 as the alternative.", alternatives: [{value: 4, note: "If rejecting a miraculous creation is read as an exceptionless natural history, B is 4. He does not say that later events have no exemptions.", cites: [{source: S1, locator: "miraculous"}]}], rationale: "Leans LIO: the miraculous-creation account is, in his sentence, an excuse, and the thing he wants kept is that nature happened. He does not say the ordinary course is without exceptions. Not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "He says morals do not need religion, and that organized religion misuses power. That is not a ledger of reward, punishment, or impersonal consequence."}
    D_authority: {value: UNKNOWN, how_known: "He objects to religions that tell people what they may do, and he fears organized religion's power. He does not rank revelation against observation on questions of fact."}
    E_scope: {value: UNKNOWN, how_known: "Nothing in the interview is a statement that the same rules cover every kind of being, or that an in-group is exempt. Scored on the world's order only when there is a statement (P7, P19)."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S1, locator: "atheist"}], how_known: "A is 4 at 0.7, and the named alternative 3 is also at least 3. The false branch uses A only (P10). B is not the branch.", rationale: "Not a mid-basin theist. The view he states is not a transcendent person over a lawful world."}
  statements:
    - text: "Hmmm, completely a-religious—atheist. I find that people seem to think religion brings morals and appreciation of nature. I actually think it detracts from both. It gives people the excuse to say, \"Oh, nature was just created\", and so the act of creation is seen to be something miraculous. I appreciate the fact that, \"Wow, it's incredible that something like this could have happened in the first place.\""
      cites: [{source: S1, locator: "How about religion?"}]
      date: "1999-08-11"
      context: "Lunch interview with Marjorie Richardson at LinuxWorld Expo in San Jose. She asked, How about religion? Printed in Linux Journal, 1 November 1999."
      axes: [A_locus, B_cause]
      kind: "recorded interview"
      verified_against: "newspaper interview"
      verified_on: 2026-12-12
      note: "(interview) Read on the Linux Journal page. The em dash in a-religious—atheist is the page's. Straight quotes here stand for the page's quotation marks around the two short sentences he imitates."
  changes_over_life: []
  coder_notes: "Coder's call: ATHE, not AGNOS, because the interview that was read says atheist. The Mercury News line was not opened and is not a score. Coder's call: B 3 at 0.5 under P41, not from working science. Coder's call: the 1999 sentence counts for the 1991-1994 span under P31. No change of view is documented. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "He describes a Finnish family of journalists in Helsinki. He does not give a further ethnic label.", certainty: 0.7, cites: [{source: S1, locator: "whole family is journalists"}], how_known: "The interview. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Childhood church is not stated. Not inferred from Finland."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1991-1994", certainty: 0.7, cites: [{source: S1, locator: "1991"}, {source: S2, locator: "1994"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 22, certainty: 1.0, cites: [{source: S1, locator: "1969"}, {source: S1, locator: "1991"}], how_known: "1991 minus 1969, no month adjustment (P30). He was born in December, and the rule does not use the month."}
  first_evidence_of_lio_type_views: {value: "1999: Linux Journal interview (age 30)", certainty: 0.5, cites: [{source: S1, locator: "atheist"}], how_known: "The interview is the earliest text read that scores an axis at 3 or 4. The 1991 kernel notes were not read for this. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "after major work", rationale: "1999 is after 1994.", certainty: 0.7, cites: [{source: S1, locator: "1999"}, {source: S2, locator: "1994"}], how_known: "The dates as used. P31 still lets the sentence count for the span."}
  worldview_during_major_work: {value: "The scored sentence is from 1999. No earlier creed, and no later reversal, was in the pages read.", certainty: 0.5, cites: [{source: S1, locator: "atheist"}], how_known: "The kernel announcements were not read. The interview is the only worldview text."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The university course he names is complexity analysis. Linux is an engineered kernel, not a proof from definitions about nature.", certainty: 0.7, cites: [{source: S1, locator: "complexity analysis"}], how_known: "The interview. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "Helsinki University"}], how_known: "The complexity course and Linux are the university years, not a childhood Euclid."}
  circle_present: {value: "no", rationale: "He does not identify a God with nature. He refuses a miraculous creation.", certainty: 0.7, cites: [{source: S1, locator: "atheist"}], how_known: "His sentence. Lane B only."}
  reading: "Lane B, as belief, not a finding. An atheist account of nature, with no transcendent maker, is not the mid-basin shape. The fear hypothesis is not applied."
  notes: "The church-tax description is about Finland, not a score."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: secular
    detail: "1999 interview: he says he is completely a-religious, an atheist."
    cites: [{source: S1, locator: "atheist"}]
  conformity_pressure:
    level: unknown
    evidence: "He says that in Finland religion is not a political issue, and that a church member pays a church tax. He does not document a sanction for dissent."
  practice_gap:
    gap: aligned
    evidence: "The same interview states the atheist label and rejects a miraculous creation. No adult text in the pages read joins him to a church. He also says he did not want his child in a school tied to Scientology."
    cites: [{source: S1, locator: "Scientology"}]

institutions:
  - {value: "University of Helsinki", role: "student, then teaching assistant and junior research assistant; master's in computer science, 1996", kind: university, years: "to 1996", certainty: 0.7, cites: [{source: S1, locator: "T.A."}, {source: S2, locator: "M.S., 1996"}], how_known: "The interview and the article body."}
  - {value: "Transmeta", role: "employee", kind: commercial, years: "from 1997", certainty: 0.7, cites: [{source: S1, locator: "Transmeta"}, {source: S2, locator: "1997"}], how_known: "The interview describes taking the job. The article body dates the move to 1997. The work itself was under a non-disclosure agreement and is not described."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 345"}], how_known: "The study roster."}
  controversies:
    - {value: "The article body says that in 2018 he stepped down as lead developer after a history of abusive email, and that he said he had never been a people person.", certainty: 0.7, cites: [{source: S2, locator: "2018"}], how_known: "The article body. The mailing-list post was not opened. It is not a worldview score."}
  data_quality_flags:
    - "He says he started programming at ten or eleven. The article body says age 10, on a Commodore VIC-20. The machine name is only in the article."
    - "Git is only in the Britannica Top Questions box. That box was not cited."
    - "A 1999 Mercury News profile is quoted elsewhere as 'I'm agnostic.' The profile was not opened. The code uses the Linux Journal sentence."
    - "The 1991 kernel announcement was not opened."
  open_questions:
    - "The San Jose Mercury News profile, if it has him say agnostic in his own words. That would move the code and cap A under P38."
    - "A no-exception sentence about later events in nature, if one exists, would move B off P41."
    - "The year Git was released, from a page that is not the Britannica Top Questions box, if it is a second lasting work. It would extend the span."

sources:
  - id: S1
    type: primary
    kind: other
    author: "Marjorie Richardson"
    citation: "Richardson, Marjorie. 'Interview: Linus Torvalds.' Linux Journal, 1 November 1999. Lunch at LinuxWorld Expo, San Jose, 11 August 1999. https://www.linuxjournal.com/article/3655"
    url: "https://www.linuxjournal.com/article/3655"
    accessed: 2026-12-12
    reliability_note: "The magazine's own text of an interview. Used for the life and for the religion answer. Interview (P8)."
    source_quality: "newspaper interview"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, institutions, timing, religion_conformity]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Britannica Editors"
    citation: "Britannica Editors. 'Linus Torvalds.' Encyclopaedia Britannica. Article body, not the Top Questions box. https://www.britannica.com/biography/Linus-Torvalds"
    url: "https://www.britannica.com/biography/Linus-Torvalds"
    accessed: 2026-12-12
    reliability_note: "The article body, bylined Britannica Editors. The Top Questions boxes on the page are marked as made from Britannica articles by AI and were not cited (P26)."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-12
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Linus Torvalds

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Linus Torvalds was born in Helsinki on 28 December 1969 [S1, S2]. In the spring of 1991, while a student at the University of Helsinki, he began Linux, and he released the source [S1, S2]. In a 1999 interview he says he is an atheist, and that calling the creation of nature a miracle is an excuse [S1]. primary_system ATHE at 0.7. A 4 at 0.7. B 3 at 0.5 (alternative 4). mid_basin false. He would plot, faded and hollow. The chart image was not redrawn.

## Life and work

He grew up in central Helsinki, with his mother and his grandparents after his parents divorced [S1]. The master's degree is 1996 [S2]. He took a job at Transmeta and moved to California in 1997 [S1, S2]. The pages read treat him as living.

## Contribution and impact

The first dated result is Linux in 1991 [S1, S2]. Kernel 1.0 is 1994 [S2]. The coarse band for that window is 20c_late. The article body credits Linux, with Apache, for most Internet servers, and names Android and Chrome OS as users of a Linux kernel [S2]. Git is not in the article body.

## Childhood and education

Programming started on his grandfather's computer, at about ten or eleven [S1, S2]. The university was Helsinki, not the technical university [S1]. No childhood church is stated [S1].

## Adult working worldview

Asked about religion, he says he is completely a-religious, an atheist. He says that religion is supposed to bring an appreciation of nature and instead lets people treat creation as a miracle. What he keeps is that it is incredible the thing happened at all [S1]. That is a refusal of a transcendent maker, and a rejection of a miraculous origin, without a sentence that later events have no exceptions. B is the P41 reading. The score rests on this interview alone.

## Heritage (context only)

The journalist family in Helsinki is his account [S1]. It does not set the code.

## Timing

The span used is 1991 to 1994. He was 22 in 1991 [S1]. The interview is 1999, after the span. No earlier worldview text was read, and no reversal after 1999 was in the pages read.

## Lane B notes (labeled belief model)

Complexity analysis and the kernel are the formal work [S1]. He does not identify a God with nature [S1]. Not the mid-basin shape. Belief, not a finding.

## Open questions

The Mercury News profile, if the agnostic sentence is his. A no-exception sentence about later nature. Git, from a page that is not the Top Questions box.

## Research log

- 2026-12-12: Read the Linux Journal interview of 1 November 1999 and the Britannica article body. Did not use the Top Questions box. Did not open the 1991 announcement, the 2018 mailing-list post, or the Mercury News profile.
