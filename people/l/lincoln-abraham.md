---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 3
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-08)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-08
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-08, by: "Grok Bot", summary: "Record created. Life from the 1911 Britannica and the National Park Service page. The Second Inaugural of 4 March 1865 read in the Lapsley Papers, Gutenberg eBook 2659. primary_system CHRIST at 0.7. A 0 at 0.7 (alt 1). B UNKNOWN: the speech is about the war, not the order of nature. C and E not scored from the supposition. D 2 at 0.7. mid_basin UNKNOWN. He would not plot. Draft, not reviewed."}
    - {date: 2026-12-31, by: "Grok Bot", summary: "The 31 July 1846 handbill was read. He says that in early life he was inclined to the Doctrine of Necessity, and that he has left off arguing it for more than five years. That is not scored as the working view. The Collected Works text of the 1862 reply agrees on the miracle sentence. B stays 3 at 0.5 under P41. He would plot faded and hollow."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "B moved from unknown to 3 at 0.5. The 13 September 1862 reply says these are not the days of miracles, and that he must study the plain physical facts. He does not say nature has no exceptions, so P41, alternative 4. The Second Inaugural supposition that God gives the war is the alternative 2. mid_basin stays below the bar because B is at 0.5. Would plot faded and hollow."}

identity:
  id: lincoln-abraham
  display_name: "Abraham Lincoln"
  roster:
    canonical_name: "Abraham Lincoln"
    rank: 232
    F: 2
    models: [DeepSeek, GPT]
    band: "extended (2)"
    status: core
    field: politics
    field_bucket: "politics / law / military"
  full_name: {value: "Abraham Lincoln", certainty: 0.7, cites: [{source: S2, locator: "title"}, {source: S3, locator: "title"}], how_known: "The 1911 Britannica and the National Park Service page."}
  native_name: {value: "Abraham Lincoln", certainty: 0.7, cites: [{source: S2, locator: "title"}], how_known: "The English name in the 1911 article."}
  aliases: []

basics:
  birth:
    date: {value: "1809-02-12", certainty: 0.7, cites: [{source: S2, locator: "12th of February 1809"}, {source: S3, locator: "February 12, 1809"}], how_known: "The 1911 Britannica and the National Park Service agree."}
    place: {value: "Rock Spring farm, near Hodgenville, Hardin (now Larue) county, Kentucky", modern_name: "near Hodgenville, Kentucky, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S2, locator: "Rock Spring farm"}, {source: S3, locator: "Hodgenville, KY"}], how_known: "1911: Rock Spring farm, 3 miles from Hodgenville. The Park Service: Hodgenville, Kentucky."}
  death:
    date: {value: "1865-04-15", certainty: 0.7, cites: [{source: S2, locator: "15th of April 1865"}, {source: S3, locator: "April 15, 1865"}], how_known: "1911: he died at 7 a.m. on 15 April 1865, the morning after he was shot at Ford's Theatre. The Park Service gives the same day."}
    place: {value: "Washington", modern_name: "Washington, D.C., United States", certainty: 0.7, cites: [{source: S2, locator: "Ford's theatre in Washington"}, {source: S3, locator: "Washington, DC"}], how_known: "Both sources place the death in Washington."}
  first_lasting_contribution_year: {value: 1863, certainty: 0.7, cites: [{source: S2, locator: "Gettysburg, November 1863"}], how_known: "The 1911 article prints the Gettysburg Address and says it has taken a permanent place. The Emancipation policy is earlier in that article. Coder's call: 1863, that address, not the 1832 start in Illinois politics."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1863"}], how_known: "1863 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Kentucky"}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Washington, March 4, 1865"}, {source: S3, locator: "Washington, DC"}], how_known: "The inaugural was given in Washington. The wartime work was in the United States."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "he"}], how_known: "The 1911 article's grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the address"}], how_known: "The address read is English."}
  occupations: {value: ["president", "lawyer"], certainty: 0.7, cites: [{source: S2, locator: "sixteenth president"}, {source: S2, locator: "began to read law"}], how_known: "The 1911 article. He began to read law at New Salem."}

contribution:
  primary_domain: politics_statecraft
  era_bucket: 19c
  fields: {value: ["presidency", "the Civil War", "emancipation"], certainty: 0.7, cites: [{source: S2, locator: "Civil War"}, {source: S3, locator: "16th President"}], how_known: "The dated public work used here runs from the Gettysburg Address (1863) through the Second Inaugural (1865). Both years are inside 1800-1899."}
  lasting_original_contributions:
    - {value: "The Gettysburg Address", year: 1863, kind: work, lasting: "The 1911 Britannica prints it and says it has taken a permanent place as a classic.", certainty: 0.7, cites: [{source: S2, locator: "November 1863"}], how_known: "Printed in the 1911 article. Not the text scored for the axes."}
    - {value: "The Second Inaugural Address", year: 1865, kind: work, lasting: "The National Park Service quotes its closing as the policy for rebuilding the Union.", certainty: 0.7, cites: [{source: S1, locator: "March 4, 1865"}, {source: S3, locator: "March 1865"}], how_known: "Read in the Lapsley Papers."}
  evidence_of_impact:
    - {value: "The 1911 Britannica calls the Gettysburg Address a classic of American literature", kind: "assessment by a later major figure", certainty: 0.7, cites: [{source: S2, locator: "permanent place"}], how_known: "The 1911 article."}
  major_works:
    - {value: "Gettysburg Address", year: 1863, kind: other, certainty: 0.7, cites: [{source: S2, locator: "November 1863"}], how_known: "Printed in the 1911 article."}
    - {value: "Second Inaugural Address", year: 1865, kind: other, certainty: 0.7, cites: [{source: S1, locator: "March 4, 1865"}], how_known: "Gutenberg eBook 2659, Lapsley edition."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The wartime addresses and the presidency are lasting public work.", certainty: 0.7, cites: [{source: S2, locator: "sixteenth president"}, {source: S3, locator: "16th President"}], how_known: "The 1911 article and the Park Service name the office. The 1911 article treats the Gettysburg Address as a classic."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The 1911 article names the parents and does not name a church. The inaugural is not read back onto the household."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not described in the pages read."}
  parents_and_household:
    - {value: "Thomas Lincoln, father", certainty: 0.7, cites: [{source: S2, locator: "His father, Thomas"}], how_known: "1911: Thomas (1778-1851), married Nancy Hanks on 12 June 1806."}
    - {value: "Nancy Hanks Lincoln, mother", certainty: 0.7, cites: [{source: S2, locator: "Nancy Hanks"}], how_known: "1911: Nancy Hanks (1783-1818)."}
  household_circumstances: {value: "His father worked as a carpenter and as a farmer. The family had moved to the Rock Spring farm shortly before the birth.", certainty: 0.7, cites: [{source: S2, locator: "Thomas"}, {source: S2, locator: "Rock Spring farm"}], how_known: "The 1911 article."}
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
  working_years: {value: "1863-1865", certainty: 0.7, cites: [{source: S2, locator: "November 1863"}, {source: S1, locator: "March 4, 1865"}], how_known: "From the Gettysburg Address to the Second Inaugural. He died the next month. The presidency began earlier. This span is the wartime addresses treated as lasting."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The inaugural does not speak of science."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "a living God"}, {source: S1, locator: "let us pray"}], how_known: "A public address, read in a web copy of the Lapsley Papers, so not 1.0. Alternative below the bar if the God-language is the nation's rhetoric and not his confession.", alternatives: [{value: BELOW_THRESHOLD, note: "He speaks of both sides reading the same Bible and of believers in a living God. If that describes the country and not a confession of his own, the code stays below the bar.", cites: [{source: S1, locator: "Both read the same Bible"}]}], rationale: "In his own voice he prays that the war may pass, speaks of God giving us to see the right, and measures the war against the attributes which believers in a living God ascribe to him. He quotes the Bible as the frame. He does not name a denomination. That is Christianity as confessed in the address, not a church membership."}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the pages read."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Chosen at 0.7. The address prays, quotes scripture, and speaks of a living God in his own voice."}
    - {code: DEISM, reason: "Against: P27. He does not reject revelation. He uses the Bible."}
    - {code: CLTHEI, reason: "Against as the code: a God who gives the war is not scored as a system of special intervention in nature. The speech is not a theory of miracles in the physical world."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "The Almighty has His own purposes"}], how_known: "The public address, web copy, so not 1.0. Alternative 1 if providence is God inside the events rather than a person outside them.", alternatives: [{value: 1, note: "He speaks of the providence of God and of God giving the war. If that is God working inside the events, A is 1. The sentence still gives the Almighty purposes of his own, distinct from both parties.", cites: [{source: S1, locator: "providence of God"}]}], rationale: "Transcendent pole: the Almighty has his own purposes. Both sides pray to the same God. He is a living God with attributes, and the judgments of the Lord are quoted as true. He is not identified with the world or with either party."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S5, locator: "days of miracles"}, {source: S6, locator: "days of miracles"}], how_known: "Scored on his account of nature (P6). He is not a scientist (P30). On 13 September 1862 he says these are not the days of miracles, that he is not to expect a direct revelation, and that he must study the plain physical facts of the case. He does not say that physical events have no exceptions. P41: a non-scientist who rejects miracles, without stating an exceptionless order, is B 3 at 0.5, alternative 4. Two web copies of the reply agree. The reply is 1862, before the 1863-1865 span. No change of view is documented, so the sentence counts (P31). Alternative 2 if the Second Inaugural supposition, that God gives both sides the war, is a live intervention in events. Alternative BELOW_THRESHOLD if 'days of miracles' only refuses a revelation on this decision and is not an account of events.", alternatives: [{value: 4, note: "P41. Rejecting present miracles without a stated no-exception claim cannot score 4.", cites: [{source: S5, locator: "days of miracles"}]}, {value: 2, note: "If the 1865 supposition that God gives the war is his account of how the war goes, B is 2. The sentence is inside 'if we shall suppose'.", cites: [{source: S1, locator: "He gives to both North and South"}]}, {value: BELOW_THRESHOLD, note: "If the sentence only says he will not wait for a revelation before deciding emancipation, B stays below the bar.", cites: [{source: S5, locator: "direct revelation"}]}], rationale: "Leans LIO, on the present course of events: miracles and direct revelation are not what he expects, and the decision rests on physical facts. He does not state that every event is closed to exception. Not B 4. Not B 2 as the value, because the war-as-woe sentence is a supposition."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "The war as woe due to those by whom the offense came sits inside 'If we shall suppose.' That is an offered reading, not a scored claim that God punishes persons. Not forced to 0."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "All knew that this interest was somehow the cause"}, {source: S1, locator: "Woe unto the world"}], how_known: "The address. Two domains (P27 anchor): the political cause is stated as known fact, and scripture supplies the moral meaning of the war.", alternatives: [{value: 1, note: "If the Bible's woe is the last word on the whole event, including its cause, D is 1.", cites: [{source: S1, locator: "judgments of the Lord"}]}], rationale: "He states the political cause in his own words: slavery was the interest that caused the war, and all knew it. He then takes the meaning of the war's length and suffering from scripture, the woe due to offenses, and from the judgments of the Lord. Observation decides the political fact. Scripture decides the moral reading. Neither is said to overrule the other."}
    E_scope: {value: UNKNOWN, how_known: "Both sides receiving the war is inside the same supposition, and it is about this war, not a rule for every kind of event (P7). Not scored."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 0 and B is 3, which would be the true branch, but B is at 0.5, under the 0.7 bar (P4).", note: "He would plot faded and hollow."}
  statements:
    - text: "Both read the same Bible and pray to the same God, and each invokes His aid against the other. ... The prayers of both could not be answered. That of neither has been answered fully. The Almighty has His own purposes."
      cites: [{source: S1, locator: "Second Inaugural"}]
      date: "1865-03-04"
      context: "Second Inaugural Address, Washington."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 2659, The Papers and Writings of Abraham Lincoln, Volume 7, edited by Arthur Brooks Lapsley. Ellipsis marks sentences left out."
    - text: "If we shall suppose that American slavery is one of those offenses which, in the providence of God, must needs come, but which, having continued through His appointed time, He now wills to remove, and that He gives to both North and South this terrible war as the woe due to those by whom the offense came, shall we discern therein any departure from those divine attributes which the believers in a living God always ascribe to Him?"
      cites: [{source: S1, locator: "Second Inaugural"}]
      date: "1865-03-04"
      context: "The same address. The sentence is a supposition."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Not used to score B or C. The 'if we shall suppose' is kept in the quotation."
    - text: "With malice toward none, with charity for all, with firmness in the right as God gives us to see the right, let us strive on to finish the work we are in."
      cites: [{source: S1, locator: "closing"}]
      date: "1865-03-04"
      context: "The close of the address, in his own voice."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-08
      note: "Gutenberg eBook 2659."
    - text: "These are not, however, the days of miracles, and I suppose it will be granted that I am not to expect a direct revelation. I must study the plain physical facts of the case, ascertain what is possible, and learn what appears to be wise and right."
      cites: [{source: S5, locator: "days of miracles"}, {source: S6, locator: "days of miracles"}]
      date: "1862-09-13"
      context: "Reply to the Chicago church committee that asked for a proclamation of emancipation. He has just said that he wants to know the will of Providence, and that if God would reveal his will to others he might reveal it directly to him."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "House Divided prints an excerpt adapted from Basler. Original Sources prints the Jameson text. The two copies agree on this sentence."
  changes_over_life: []
  coder_notes: "Coder's call: CHRIST rather than below the bar, because the prayer and the living God are in his own voice, with the civic-rhetoric reading named as the alternative. Coder's call: A 0 rather than 1. Coder's call: B 3 at 0.5 under P41 from the 1862 reply, with 2, 4, and below the bar as alternatives. Coder's call: the span stays 1863-1865. The 1862 reply is adult evidence and counts under P31. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated as a label in the pages read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "The 1911 article does not name a childhood church."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1863-1865", certainty: 0.7, cites: [{source: S2, locator: "1863"}, {source: S1, locator: "1865"}], how_known: "Same span as working_years."}
  age_at_first_lasting_contribution: {value: 54, certainty: 0.7, cites: [{source: S2, locator: "1809"}, {source: S2, locator: "1863"}], how_known: "1863 minus 1809, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: "1862: these are not the days of miracles, and he must study the plain physical facts.", year: 1862, certainty: 0.5, cites: [{source: S5, locator: "1862"}], how_known: "The reply year. Earlier speeches were not opened for this."}
  lio_views_relative_to_major_work: {value: "before major work", rationale: "13 September 1862 is before the span that starts in 1863. No change of view is documented.", certainty: 0.5, cites: [{source: S5, locator: "1862"}], how_known: "The reply date."}
  worldview_during_major_work: {value: "In the Second Inaugural he states a living God, the Almighty, who has his own purposes, and he prays in his own voice. The 1862 reply, before the span, says these are not the days of miracles.", certainty: 0.5, cites: [{source: S1, locator: "the address"}, {source: S5, locator: "days of miracles"}], how_known: "The address is inside the span. The reply is the earlier sentence on miracles."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The address is a speech, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "the address"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "The Almighty has his own purposes. He is not identified with the world.", certainty: 0.7, cites: [{source: S1, locator: "His own purposes"}], how_known: "His sentence."}
  reading: "Lane B, as belief, not a finding. A personal God with purposes of his own, distinct from both parties in the war. B at 0.5 is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "He would plot faded. mid_basin stays below the bar because B is at 0.5."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_other
    detail: "The Second Inaugural speaks of the Bible, a living God, and the judgments of the Lord. It does not name a denomination."
    cites: [{source: S1, locator: "a living God"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a legal sanction for religious dissent in his years in office."
  practice_gap:
    gap: aligned
    evidence: "The address is the stated stance, and no contrary public statement was in the pages read."
    cites: [{source: S1, locator: "the address"}]

institutions:
  - {value: "President of the United States", role: "16th president", kind: other, years: "to 1865", certainty: 0.7, cites: [{source: S2, locator: "sixteenth president"}, {source: S3, locator: "16th President"}], how_known: "Both sources name the office. The Park Service dates the second inaugural to March 1865 and the death to 15 April 1865. The day of the first inauguration was not in the sentences used."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 232"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The Second Inaugural was read in the Lapsley Papers on Gutenberg, not in a manuscript or a contemporary newspaper."
    - "The September 1862 meditation on the divine will was not in this volume and was not scored."
    - "The span starts in 1863. He was inaugurated earlier. The first inaugural was not read."
  open_questions:
    - "The 1862 meditation, if it is his and if it speaks only of the war, would not by itself score B."
    - "A letter that names a denomination, or that says how nature runs, could move the code or B."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Lincoln, Abraham"
    citation: "Lincoln, Abraham. Second Inaugural Address, 4 March 1865. In The Papers and Writings of Abraham Lincoln, Volume 7: 1863-1865, edited by Arthur Brooks Lapsley. Project Gutenberg eBook 2659. https://www.gutenberg.org/cache/epub/2659/pg2659.txt"
    url: "https://www.gutenberg.org/cache/epub/2659/pg2659.txt"
    accessed: 2026-12-08
    reliability_note: "His address, read in an unofficial web copy of the Lapsley edition. The heading in that file is SECOND INAUGURAL ADDRESS, MARCH 4, 1865."
    source_quality: "unofficial web copy"
    used_for: [contribution, worldview, timing, lane_b, religion_conformity]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Nicolay, John George, and Charles Crawford Whinery"
    citation: "Nicolay, John G., and Charles C. Whinery. 'Lincoln, Abraham.' Encyclopaedia Britannica, 11th ed. (1911). Wikisource. https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Lincoln,_Abraham"
    url: "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Lincoln,_Abraham"
    accessed: 2026-12-08
    reliability_note: "The 1911 article. Used for birth, death, parents, the presidency, and the Gettysburg Address as a lasting text. It prints that address. It was not used for the Second Inaugural wording."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions, timing]
  - id: S3
    type: secondary
    kind: "institutional page"
    author: "National Park Service"
    citation: "National Park Service. 'Abraham Lincoln.' https://home.nps.gov/people/abraham-lincoln.htm"
    url: "https://home.nps.gov/people/abraham-lincoln.htm"
    accessed: 2026-12-08
    reliability_note: "A Park Service biography. Used for birth, death, the office, and the March 1865 inaugural as the statement of policy after the war. The page quotes the closing line."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, institutions]
  - id: S4
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-08
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "Abraham Lincoln"
    year: 1862
    citation: "Lincoln, Abraham. Reply to Emancipation Memorial Presented by Chicago Christians of All Denominations, 13 September 1862. House Divided, Dickinson College, excerpt adapted from Roy P. Basler, ed., Collected Works of Abraham Lincoln, 5:420-426. 'These are not, however, the days of miracles.' https://hd.housedivided.dickinson.edu/index.php/node/40405"
    url: "https://hd.housedivided.dickinson.edu/index.php/node/40405"
    accessed: 2026-12-26
    reliability_note: "His reply, read in a college transcription adapted from the Collected Works. Used for B."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
  - id: S6
    type: primary
    kind: "published work by the subject"
    author: "Abraham Lincoln"
    year: 1862
    citation: "Lincoln, Abraham. Reply to a Committee from the Religious Denominations of Chicago, 13 September 1862. The Writings of Abraham Lincoln, volume 6, edited by J. Franklin Jameson, as printed by Original Sources. The same miracle sentence. https://www.originalsources.com/Document.aspx?DocID=R7UGQSV12JV32QN"
    url: "https://www.originalsources.com/Document.aspx?DocID=R7UGQSV12JV32QN"
    accessed: 2026-12-26
    reliability_note: "A second web copy of the same reply. Used with S5 for the sentence."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

# Abraham Lincoln

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Abraham Lincoln was born near Hodgenville, Kentucky, on 12 February 1809 and died in Washington on 15 April 1865 [S2, S3]. In the Second Inaugural of 4 March 1865 he says the Almighty has his own purposes, and he prays in his own voice [S1]. On 13 September 1862 he says these are not the days of miracles, and that he must study the plain physical facts [S5, S6]. primary_system CHRIST at 0.7. A 0 at 0.7 (alternative 1). B 3 at 0.5. D 2 at 0.7. mid_basin stays below the bar. He would plot faded and hollow. The chart image was not redrawn.

## Life and work

The 1911 article gives the birth on the Rock Spring farm and the death in Washington the morning after he was shot at Ford's Theatre [S2]. The Park Service gives the same dates and places [S3]. He was the sixteenth president [S2, S3].

## Contribution and impact

The 1911 article prints the Gettysburg Address of November 1863 and calls it a classic [S2]. The Second Inaugural was read in the Lapsley Papers [S1]. The coarse band of 1863 through 1865 is 19c.

## Childhood and education

His parents were Thomas Lincoln and Nancy Hanks [S2]. The pages read do not name a childhood church.

## Adult working worldview

In the Second Inaugural both sides read the same Bible and pray to the same God, and the prayers of both could not be answered. The Almighty has his own purposes [S1]. He then supposes that slavery is an offense which, in the providence of God, must needs come, and that God gives both North and South the war as the woe due to those by whom the offense came [S1]. The supposition was not scored as a law of nature or as a ledger. It is the alternative 2 on B. The close is in his own voice: firmness in the right as God gives us to see the right [S1]. He states the political cause of the war himself, and takes the moral reading from scripture [S1]. In 1862 he says these are not the days of miracles [S5, S6]. B is 3 at 0.5.

## Heritage (context only)

No childhood church is named in the pages read.

## Timing

The span used is 1863 to 1865. He was 54 in 1863 [S2]. The address is 4 March 1865, inside the span, and he died on 15 April [S1, S2].

## Lane B notes (labeled belief model)

A personal God with purposes of his own. Not the circle. Belief, not a finding. He would plot faded.

## Open questions

A letter that names a denomination. A sentence that says nature has no exceptions, which could move B from 3 toward 4.

## Research log

- 2026-12-08: Read the Second Inaugural in Gutenberg eBook 2659 (Lapsley, volume 7) and the 1911 Britannica article on Wikisource. Read the National Park Service page for the dates and the office. Did not open the 1862 meditation or the first inaugural.
- 2026-12-26: Read the 13 September 1862 reply in the House Divided excerpt and in the Original Sources printing of the Jameson text. The miracle sentence agrees. B scored 3 at 0.5 under P41.
- 2026-12-31: Read the 31 July 1846 handbill on the Papers of Abraham Lincoln site. He says he left off the Doctrine of Necessity. It was not scored. The 1862 reply was also read in the Collected Works. B stays 3 at 0.5. He would plot faded.
---
