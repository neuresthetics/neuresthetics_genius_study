---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 5
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-07)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-07
  last_updated: 2026-12-12
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Tried Ideals and Realities (1989) again. Internet Archive still has idealsrealitiess0000sala_3ed as print-disabled, with no file to read. Page 251 is still unread. Scores unchanged."}
    - {date: 2026-12-08, by: "Grok Bot", summary: "Tried Ideals and Realities (1989) again. The Internet Archive copy is print-disabled and has no file to download. Page 251 is still unread. Scores unchanged."}
    - {date: 2026-12-08, by: "Grok Bot", summary: "The laws sentence is his own paragraph in the 1980 IAEA speech Internationalization of Science in Developing Countries, read as an OCR scan. Ideals and Realities page 251 was not opened. D rises from 0.5 to 0.7. E rises from 0.5 to 0.7. A and B stay. The 1980 speech is after the 1951-1979 span and agrees with it."}
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created. Life from the Nobel biographical note by Miriam Lewis and the Nobel facts page. God and the order of creation from his Nobel banquet speech, 10 December 1979, and from a sentence Lewis quotes as his. primary_system ISLAM at 0.7. A 0 at 0.7. B 3 at 0.7 (alt 4). D 2 at 0.5 (alt 1). E 4 at 0.5. C BELOW_THRESHOLD. mid_basin true at 0.7. Would plot, dark, and the script would call it filled because both axes cite S1 and S2. The S1 sentence is Lewis quoting him; the original printing was not opened. Draft, not reviewed."}

identity:
  id: salam-abdus
  display_name: "Abdus Salam"
  roster:
    canonical_name: "Abdus Salam"
    rank: 417
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: physics
    field_bucket: physics
  full_name: {value: "Abdus Salam", certainty: 0.7, cites: [{source: S2, locator: "byline"}], how_known: "The Nobel banquet speech and the biographical note."}
  native_name: {value: UNKNOWN, how_known: "He calls Urdu his language in the speech. A name in another script is not given."}
  aliases: []

basics:
  birth:
    date: {value: "1926-01-29", certainty: 0.7, cites: [{source: S3, locator: "Born"}], how_known: "Nobel facts: 29 January 1926. The biographical note says 1926 and does not give the day."}
    place: {value: "Jhang Maghiāna, India (now Pakistan)", certainty: 0.7, cites: [{source: S3, locator: "Born"}, {source: S1, locator: "Jhang"}], how_known: "Facts: Jhang Maghiāna, India (now Pakistan). Lewis: Jhang, a small town in what is now Pakistan."}
  death:
    date: {value: "1996-11-21", certainty: 0.7, cites: [{source: S3, locator: "Died"}, {source: S1, locator: "addendum"}], how_known: "Facts: 21 November 1996. The biographical addendum: November 21, 1996. Same publisher."}
    place: {value: "Oxford, United Kingdom", certainty: 0.7, cites: [{source: S3, locator: "Died"}], how_known: "Nobel facts. The addendum gives the day and not the place."}
  first_lasting_contribution_year: {value: 1951, certainty: 0.7, cites: [{source: S1, locator: "thesis, 1951"}], how_known: "Lewis: the Cambridge thesis, published in 1951, contained fundamental work in quantum electrodynamics and had already gained an international reputation. The Nobel facts date the electroweak unification to 1968. 1951 is the earlier lasting item. Both years sit in 1950 on, so the fine bucket does not split."}
  era_bucket: {value: "1950 on", certainty: 0.7, cites: [{source: S1, locator: "1951"}, {source: S3, locator: "1968"}], how_known: "1951 and 1968 are both in 1950 on (P2)."}
  region_of_birth: {value: "South Asia", certainty: 0.7, cites: [{source: S3, locator: "Jhang"}], how_known: "Pakistan, and India as the birth country named on the facts page, are South Asia in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.5, cites: [{source: S1, locator: "Imperial College"}, {source: S3, locator: "London"}], how_known: "Professor at Imperial College, London, from 1957, and a Cambridge lectureship from 1954. From 1964 he was also director of the ICTP in Trieste, which is Southern Europe. The London chair covers more of the span. Coder's call: Northern Europe at 0.5."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "biographical note"}], how_known: "The note's grammar."}
  languages_of_work: {value: [English, Urdu], certainty: 0.7, cites: [{source: S2, locator: "Urdu"}], how_known: "The speech and the lecture are English. He says the Academy addressed him in his language, Urdu."}
  occupations: {value: ["theoretical physicist", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Imperial College"}], how_known: "Lewis."}

contribution:
  primary_domain: physics
  era_bucket: 20c_late
  fields: {value: ["theoretical physics", "electroweak unification"], certainty: 0.7, cites: [{source: S3, locator: "1968"}], how_known: "The dated lasting work used for the coarse band runs from the 1951 thesis through the 1979 Nobel lecture. All of those years are inside 1950–1999."}
  lasting_original_contributions:
    - {value: "Fundamental work in quantum electrodynamics in the 1951 Cambridge thesis", kind: theory, lasting: "Lewis says the published thesis had already gained him an international reputation.", certainty: 0.7, cites: [{source: S1, locator: "1951"}], how_known: "The biographical note. The thesis itself was not opened."}
    - {value: "Unification of the weak and electromagnetic interactions", kind: theory, year: 1968, lasting: "The Nobel facts page dates the unification, with Glashow and Weinberg, to 1968, and the 1979 prize cites the prediction of the weak neutral current.", certainty: 0.7, cites: [{source: S3, locator: "1968"}], how_known: "Nobel facts. The 1968 papers were not opened."}
  evidence_of_impact:
    - {value: "Nobel Prize in Physics, 1979, shared with Glashow and Weinberg", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S3, locator: "Prize"}], how_known: "Nobel facts."}
  major_works:
    - {value: "Cambridge Ph.D. thesis in theoretical physics", year: 1951, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1951"}], how_known: "Lewis. Not read."}
    - {value: "Gauge Unification of Fundamental Forces, Nobel lecture", year: 1979, kind: other, certainty: 0.7, cites: [{source: S3, locator: "lecture date is on the lecture page linked from the prize"}], how_known: "The lecture PDF on the Nobel site is dated 8 December 1979. It was searched for his own sentences on God. The one 'God' line is Pauli's, and 'miracle' there is the name of a technical result. Neither was scored."}
  honours:
    - {value: "Nobel Prize in Physics", year: 1979, certainty: 0.7, cites: [{source: S3, locator: "1979"}], how_known: "Nobel facts."}
    - {value: "Smith's Prize, Cambridge", year: 1950, certainty: 0.7, cites: [{source: S1, locator: "1950"}], how_known: "Lewis: for the most outstanding pre-doctoral contribution to physics."}
  definition_fit: {value: "clearly meets", rationale: "The electroweak unification is a lasting original theory, recognized by the 1979 Nobel Prize.", certainty: 0.7, cites: [{source: S3, locator: "1968; 1979"}], how_known: "Nobel facts."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Lewis says the family has a long tradition of piety and learning. She does not name the childhood religion. Adult Islam is not read back onto the household."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not described."}
  parents_and_household:
    - {value: "His father was an official in the Department of Education in a poor farming district", role: father, certainty: 0.7, cites: [{source: S1, locator: "father"}], how_known: "Lewis. The father's name is not given."}
  household_circumstances: {value: "A poor farming district; his father was an education official", certainty: 0.7, cites: [{source: S1, locator: "Jhang"}], how_known: "Lewis."}
  schooling:
    - {value: "Matriculation Examination, University of the Punjab, highest marks then recorded, at age 14", stage: "grammar or secondary school", years: "age 14", certainty: 0.7, cites: [{source: S1, locator: "age 14"}], how_known: "Lewis. The school that prepared him is not named."}
    - {value: "M.A., Government College, University of the Punjab, 1946", stage: university, years: "to 1946", certainty: 0.7, cites: [{source: S1, locator: "1946"}], how_known: "Lewis."}
    - {value: "B.A. honours, double First in mathematics and physics, St John's College, Cambridge, 1949; Ph.D. in theoretical physics, thesis published 1951", stage: university, years: "1946-1951", certainty: 0.7, cites: [{source: S1, locator: "Cambridge"}], how_known: "Lewis. The scholarship to St John's was in 1946."}
  early_mathematics: {value: UNKNOWN, how_known: "The Punjab matriculation and the Cambridge double First are after the childhood window, or undated as to age 18. No mathematics before 18 is described."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "In 1979 he calls Urdu his language. He does not say it was the childhood language."}
  notable_events:
    - {value: "The town turned out when he cycled home to Jhang at 14 after the Punjab matriculation", age: "14", certainty: 0.7, cites: [{source: S1, locator: "age 14"}], how_known: "Lewis."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1951-1979", certainty: 0.7, cites: [{source: S1, locator: "1951"}, {source: S2, locator: "10 December 1979"}], how_known: "From the published thesis to the Nobel lecture and banquet speech. Later papers were not dated in the pages read. He died in 1996, after the span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "The Quran enjoins reflection on Allah's created laws of nature, and a glimpse of that design is a grace. He tells the Nobel banquet that the verse of a creation without fissure is, in effect, the faith of all physicists.", certainty: 0.7, cites: [{source: S1, locator: "once wrote"}, {source: S2, locator: "faith of all physicists"}], how_known: "His sentence as Lewis quotes it, and the banquet speech."}
  primary_system: {value: ISLAM, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "Holy Book of Islam"}, {source: S1, locator: "once wrote"}], how_known: "Published banquet speech, plus a sentence Lewis quotes as his. Alternative CLTHEI if the speech is only a creator-God and the Quran is a quotation rather than the working confession. He says the Holy Book of Islam and 'the Quran enjoins us.' Not CLASS_THEISM: no argument for a simple necessary being."}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the pages read."}
  candidate_codes_considered:
    - {code: ISLAM, reason: "For: the banquet speech takes its text from the Holy Book of Islam, and the sentence Lewis quotes says the Quran enjoins reflection on Allah's created laws."}
    - {code: CLTHEI, reason: "Against as the primary code: a personal creator is in the speech, and he does not state miracles or particular interventions. The working confession he names is the Quran, so ISLAM fits better than the popular-theism code."}
    - {code: CLASS_THEISM, reason: "Against: he does not argue from a simple, immutable, necessary being. The text is the Quran and a creation without fissure."}
    - {code: DEISM, reason: "Against: he does not reject revelation. The Quran is the text he uses."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "All-merciful"}, {source: S5, locator: "His design"}], how_known: "The banquet speech and his 1980 IAEA speech. The IAEA text is an OCR scan, so not 1.0. Alternative 1 if 'His design' means God is also the order inside the world.", alternatives: [{value: 1, note: "A design in the laws can be read as God present in the world's order, not only beyond it. He does not say that.", cites: [{source: S5, locator: "His design"}]}], rationale: "Transcendent pole: Allah the All-merciful, whose creation the gaze inspects and returns from, and whose design is glimpsed in the created laws. He is not identified with the world."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "any fissure"}, {source: S5, locator: "created laws of Nature"}], how_known: "Scored on his account of nature (P6). He is a scientist: the electroweak theory is a theory of physical forces (P30). The laws sentence is now his 1980 speech, not only Lewis. Alternative 4: 'no fissure' can be read as no exception at all.", alternatives: [{value: 4, note: "The verse he adopts says the creation of the All-merciful has no imperfection and no fissure. If that is a ban on exceptions, B is 4. He applies it as the physicist's wonder at a deeper search, not as a stated 'no exceptions.'", cites: [{source: S2, locator: "any fissure"}]}], rationale: "Leans LIO: Allah's created laws of nature, and a creation in which one sees no fissure. He does not say the laws have exceptions, and he does not say they cannot have any. Not B 4. Not B 2: no miracle is asserted as part of how events go. The lecture's 'Kaluza-Klein miracle' is a technical name and was not scored."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He thanks God for a bounty and a grace. He does not state a ledger of reward, punishment, or impersonal moral consequence."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S5, locator: "Quran enjoins us"}, {source: S2, locator: "faith of all physicists"}], how_known: "Two of his speeches. The 1980 text is an OCR scan, so not 1.0. Alternative 1 if the Quran is the authority that directs the science.", alternatives: [{value: 1, note: "The Quran enjoins the reflection. If that makes revelation the lead and physics the obedience, D is 1.", cites: [{source: S5, locator: "enjoins us"}]}], rationale: "Two authorities in one life: the Quran enjoins reflection on the created laws, and the physicist's gaze is what he offers the banquet as the same faith. He does not say a verse overrides a measurement, and he does not say measurement overrides the Quran."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "creation of the All-merciful"}, {source: S5, locator: "laws of Nature"}], how_known: "Scored on the world's order (P7). The banquet speech and the 1980 speech. OCR scan, so not 1.0.", rationale: "The creation of the All-merciful, not a special in-group, is what has no fissure. The created laws of nature are the laws he says the Quran tells them to reflect on. No hidden exception for one people is stated."}
  mid_basin: {value: true, certainty: 0.7, cites: [{source: S2, locator: "any fissure"}, {source: S1, locator: "created laws"}], how_known: "A is 0 and B is 3, both at 0.7 (P4). Both are required for the true branch.", rationale: "A creator outside the world, and created laws with no fissure asserted as an exception. Mid-basin."}
  statements:
    - text: "Thou seest not, in the creation of the All-merciful any imperfection, Return thy gaze, seest thou any fissure. Then Return thy gaze, again and again. Thy gaze, Comes back to thee dazzled, aweary."
      cites: [{source: S2, locator: "Holy Book of Islam"}]
      date: "1979-12-10"
      context: "Nobel banquet speech, 10 December 1979. He introduces it as what Allah says in the Holy Book of Islam, and then says this is in effect the faith of all physicists."
      axes: [A_locus, B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
      note: "Spelling and commas as on the Nobel page. It is his quotation of the Quran, which he then adopts."
    - text: "This in effect is, the faith of all physicists; the deeper we seek, the more is our wonder excited, the more is the dazzlement for our gaze."
      cites: [{source: S2, locator: "faith of all physicists"}]
      date: "1979-12-10"
      context: "The next sentences of the banquet speech."
      axes: [B_cause, D_authority]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-12-07
    - text: "The Holy Quran enjoins us to reflect on the verities of Allah's created laws of Nature; however, that our generation has been privileged to glimpse a part of His design is a bounty and a grace for which I render thanks with a humble heart."
      cites: [{source: S5, locator: "second paragraph"}]
      date: "1980"
      context: "His speech Internationalization of Science in Developing Countries, to the IAEA Board of Governors, Miramare-Trieste, 1980. It is the paragraph after the greeting."
      axes: [A_locus, B_cause, D_authority, E_scope]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-08
      note: "IAEA INIS scan, OCR. The scan prints ha3 for has. Lewis's biographical note has the same sentence with nature in lowercase. Ideals and Realities page 251 was not opened."
  changes_over_life: []
  coder_notes: "Coder's call: ISLAM rather than CLTHEI, because he names the Quran. Coder's call: B 3 rather than 4, because 'no fissure' is applied as wonder, not as a ban on exceptions. Coder's call: the first lasting year is 1951, the thesis, not 1968. Coder's call, 2026-12-08: the laws sentence is his 1980 speech, so D and E are 0.7. The 1989 book page was not opened. The 1980 speech is after the span and agrees with the banquet speech (P31)."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond birth in Jhang, now in Pakistan."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "A long tradition of piety is not a named religion of birth."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1951-1979", certainty: 0.7, cites: [{source: S1, locator: "1951"}, {source: S2, locator: "1979"}], how_known: "Thesis to the Nobel speech. See working_years."}
  age_at_first_lasting_contribution: {value: 25, certainty: 0.7, cites: [{source: S1, locator: "1951"}, {source: S3, locator: "1926"}], how_known: "1951 minus 1926. If the lasting item is the 1968 unification instead, the age is 42."}
  first_evidence_of_lio_type_views: {value: "1979: the Nobel banquet speech (age 53)", certainty: 0.5, cites: [{source: S2, locator: "10 December 1979"}], how_known: "The speech is the dated evidence. The sentence Lewis quotes is undated and might be earlier. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "10 December 1979 is inside the span 1951-1979.", certainty: 0.7, cites: [{source: S2, locator: "1979"}], how_known: "The speech date and the span."}
  worldview_during_major_work: {value: "At the end of the span he tells the Nobel banquet that a creation without fissure is the faith of physicists, and a sentence he wrote says the Quran enjoins reflection on Allah's created laws.", certainty: 0.7, cites: [{source: S2, locator: "1979"}, {source: S1, locator: "once wrote"}], how_known: "The speech is inside the span. The sentence is undated."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The speech is a quotation and a thanks, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S2, locator: "the speech"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "Allah creates the laws and the design. He is not identified with the world.", certainty: 0.7, cites: [{source: S1, locator: "created laws"}, {source: S2, locator: "All-merciful"}], how_known: "His wording as quoted and as spoken."}
  reading: "Lane B, as belief, not a finding. A creator and created laws are the mid-basin shape. The fear hypothesis is not applied. Nothing in the pages read is a case of a stated affiliation with a contrary private text."
  notes: "The lecture's Pauli quotation and the technical 'miracle' were not used."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: muslim
    detail: "1979 banquet speech: he quotes what Allah says in the Holy Book of Islam and applies it. Lewis quotes his sentence that the Holy Quran enjoins reflection on Allah's created laws."
    cites: [{source: S2, locator: "Holy Book of Islam"}, {source: S1, locator: "once wrote"}]
  conformity_pressure:
    level: unknown
    evidence: "The Nobel pages do not document a sanction for religious dissent in his London or Trieste years."
  practice_gap:
    gap: aligned
    evidence: "The banquet speech and the sentence Lewis quotes match the Muslim affiliation they state. No contrary text is in the pages read."
    cites: [{source: S2, locator: "the speech"}, {source: S1, locator: "once wrote"}]

institutions:
  - {value: "Government College, University of the Punjab", role: "student; later teacher of mathematics and head of the Mathematics Department", kind: university, years: "to 1946; 1951-1952", certainty: 0.7, cites: [{source: S1, locator: "Punjab"}], how_known: "Lewis. M.A. 1946. Returned to teach in 1951 and became head in 1952."}
  - {value: "St John's College, Cambridge", role: "student, then lecturer", kind: university, years: "1946-1951; lectureship from 1954", certainty: 0.7, cites: [{source: S1, locator: "Cambridge"}], how_known: "Lewis."}
  - {value: "Imperial College, London", role: "Professor of Theoretical Physics", kind: university, years: "from 1957", certainty: 0.7, cites: [{source: S1, locator: "1957"}], how_known: "Lewis. The facts page lists Imperial College at the time of the 1979 prize."}
  - {value: "International Centre for Theoretical Physics, Trieste", role: "founder and director", kind: "research institute", years: "from 1964", certainty: 0.7, cites: [{source: S1, locator: "1964"}], how_known: "Lewis: director since 1964, and he created the centre. The facts page lists it at the time of the prize."}
collaborators:
  - {value: "Sheldon Glashow", relation: collaborator, roster_id: glashow-sheldon, certainty: 0.7, cites: [{source: S3, locator: "1968"}], how_known: "Nobel facts: the 1968 unification is credited to Salam, Glashow, and Weinberg."}
  - {value: "Steven Weinberg", relation: collaborator, roster_id: weinberg-steven, certainty: 0.7, cites: [{source: S3, locator: "1968"}], how_known: "Nobel facts, as above."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 417"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The laws sentence is in his 1980 IAEA speech, read as OCR. Ideals and Realities (1989), page 251, was not opened. Lewis has the same sentence."
    - "Birth day and death place are on the facts page. The biographical note has the year of birth and the day of death, not the day of birth or the place of death."
    - "Trieste (Southern Europe) runs beside the London chair from 1964. Region of work is Northern Europe at 0.5."
  open_questions:
    - "Ideals and Realities (1989), page 251, and the 1979 UNESCO address named by quote sites, were not opened. The sentence was read in the 1980 IAEA speech."
    - "If that sentence is only Lewis's report and the banquet speech is read as a courtesy quotation, ISLAM and A could move. The speech as printed does adopt the verse."

sources:
  - id: S1
    type: secondary
    kind: "institutional page"
    author: "Miriam Lewis"
    citation: "Lewis, Miriam. Biographical note on Abdus Salam, Nobel Prize in Physics 1979. NobelPrize.org. https://www.nobelprize.org/prizes/physics/1979/salam/biographical/ Published in Les Prix Nobel 1979. The site adds that he died on November 21, 1996."
    url: "https://www.nobelprize.org/prizes/physics/1979/salam/biographical/"
    accessed: 2026-12-07
    reliability_note: "Lewis wrote the note while on the staff of the ICTP, and the Nobel site publishes it. Life facts are taken from it. The worldview sentence is a quotation she attributes to him. The original was not opened."
    source_quality: other
    used_for: [identity, basics, contribution, childhood, worldview, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Abdus Salam"
    citation: "Salam, Abdus. Speech at the Nobel banquet, 10 December 1979. NobelPrize.org. https://www.nobelprize.org/prizes/physics/1979/salam/speech/ From Les Prix Nobel 1979, ed. Wilhelm Odelberg, Nobel Foundation, Stockholm, 1980."
    url: "https://www.nobelprize.org/prizes/physics/1979/salam/speech/"
    accessed: 2026-12-07
    reliability_note: "The Nobel site's text of his banquet speech."
    source_quality: "primary / own words"
    used_for: [worldview, lane_b, religion_conformity, timing]
  - id: S3
    type: secondary
    kind: "institutional page"
    author: "Nobel Prize"
    citation: "Nobel Prize. 'Abdus Salam — Facts.' NobelPrize.org. https://www.nobelprize.org/prizes/physics/1979/salam/facts/"
    url: "https://www.nobelprize.org/prizes/physics/1979/salam/facts/"
    accessed: 2026-12-07
    reliability_note: "The prize site's facts page: birth, death, and the 1968 unification."
    source_quality: other
    used_for: [basics, contribution, collaborators]
  - id: S4
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-07
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S5
    type: primary
    kind: "published work by the subject"
    author: "Abdus Salam"
    citation: "Salam, Abdus. Internationalization of Science in Developing Countries. International Centre for Theoretical Physics, Miramare-Trieste, 1980. IAEA INIS record. https://inis.iaea.org/records/p8yyx-2fw69/files/15042318.pdf"
    url: "https://inis.iaea.org/records/p8yyx-2fw69/files/15042318.pdf"
    accessed: 2026-12-08
    reliability_note: "His speech to the IAEA Board, read as OCR of the scan. The laws sentence is the paragraph after the greeting. OCR prints ha3 for has. Not the 1989 book page."
    source_quality: "archive scan (OCR only)"
    used_for: [worldview, religion_conformity, timing]
---

# Abdus Salam

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Abdus Salam shared the 1979 Nobel Prize in Physics for the unification of the weak and electromagnetic interactions [S3]. At the Nobel banquet he quoted the Quran on a creation without fissure and called that, in effect, the faith of all physicists [S2]. In a 1980 speech he says the Quran enjoins reflection on Allah's created laws of nature [S5]. primary_system ISLAM at 0.7. A 0 at 0.7. B 3 at 0.7 (alternative 4). D 2 at 0.7. E 4 at 0.7. mid_basin true at 0.7. He would plot, dark. The chart image was not redrawn.

## Life and work

He was born on 29 January 1926 in Jhang, then in India, now in Pakistan, and died on 21 November 1996 in Oxford [S3]. The Cambridge thesis of 1951 was already a reputation in quantum electrodynamics [S1]. The Nobel facts page dates the electroweak unification, with Glashow and Weinberg, to 1968 [S3].

## Contribution and impact

The lasting prize work is that unification [S3]. The first year used here is 1951, because Lewis describes the thesis as fundamental work with an international reputation [S1]. The coarse band of 1951 through 1979 is 20c_late.

## Childhood and education

His father was an education official in a poor farming district [S1]. At 14 he led the Punjab matriculation, then took an M.A. at Government College in 1946 and a Cambridge double First in 1949 [S1]. The childhood religion is not named.

## Adult working worldview

In the 1979 banquet speech he quotes Allah in the Holy Book of Islam: no imperfection and no fissure in the creation of the All-merciful, and he says this is in effect the faith of all physicists [S2]. The 1980 speech says the Quran enjoins reflection on Allah's created laws, and thanks God for a glimpse of His design [S5]. Lewis has the same sentence [S1]. That is a creator outside the world, and laws, without a stated exception. The 1989 book page was not opened.

## Heritage (context only)

Lewis mentions a long tradition of piety and learning and does not name a birth religion [S1].

## Timing

The span used is 1951 to 1979. The banquet speech falls inside it. He was 25 in 1951 and 53 in 1979 [S1, S3].

## Lane B notes (labeled belief model)

A creator and created laws. Not the circle. Belief, not a finding.

## Open questions

Ideals and Realities page 251, and whether the 1980 speech repeats an earlier UNESCO address. A reading of the banquet speech as courtesy only would have to say why he calls the verse the faith of physicists.

## Research log

- 2026-12-07: Read the Nobel biographical note, the Nobel facts page, the banquet speech, and searched the Nobel lecture PDF. Did not open the 1951 thesis or the 1968 papers. Did not score Pauli's line or the technical use of "miracle" in the lecture.
- 2026-12-08: Read the OCR of his 1980 IAEA speech. The laws sentence is his paragraph after the greeting. Ideals and Realities (1989), page 251, was not opened. D and E raised to 0.7. A and B unchanged.
- 2026-12-08: Tried the 1989 edition again. Internet Archive has idealsrealitiess0000sala_3ed as a print-disabled book with no file to download. The World Scientific contents list does not give page 251. The page is still unread. Scores unchanged.
- 2026-12-12: The same Internet Archive item still says there is no file to display. Quote pages repeat the sentence and name page 251. They were not used as the text. Scores unchanged.
