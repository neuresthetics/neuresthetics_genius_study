---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-07)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-07
  last_updated: 2026-12-07
  change_log:
    - {date: 2026-12-07, by: "Grok Bot", summary: "Record created. Life from MacTutor. God and causality from The Nature of the Physical World (1928), Internet Archive OCR of the Macmillan printing, not checked against the page images. primary_system IDEAL at 0.7. A 2 at 0.5 (alt BELOW_THRESHOLD). B 2 at 0.7 (alt 3). D 2 at 0.7. E 4 at 0.7. C BELOW_THRESHOLD. mid_basin BELOW_THRESHOLD. Would plot, faded and hollow. Draft, not reviewed."}

identity:
  id: eddington-arthur
  display_name: "Arthur Eddington"
  roster:
    canonical_name: "Arthur Eddington"
    rank: 483
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: astronomy-physics
    field_bucket: astronomy
  full_name: {value: "Arthur Stanley Eddington", certainty: 0.7, cites: [{source: S2, locator: "title"}], how_known: "MacTutor heading. The book title page gives A. S. Eddington."}
  native_name: {value: UNKNOWN, how_known: "The English name is the one in the sources."}
  aliases:
    - {name: "A. S. Eddington", kind: other}

basics:
  birth:
    date: {value: "1882-12-28", certainty: 0.7, cites: [{source: S2, locator: "Quick Info"}], how_known: "MacTutor: 28 December 1882."}
    place: {value: "Kendal, Westmorland, England", certainty: 0.7, cites: [{source: S2, locator: "Quick Info"}], how_known: "MacTutor."}
  death:
    date: {value: "1944-11-22", certainty: 0.7, cites: [{source: S2, locator: "Quick Info"}], how_known: "MacTutor: 22 November 1944."}
    place: {value: "Cambridge, England", certainty: 0.7, cites: [{source: S2, locator: "Quick Info"}], how_known: "MacTutor."}
  first_lasting_contribution_year: {value: 1907, certainty: 0.5, cites: [{source: S2, locator: "Smith's prize"}], how_known: "MacTutor: Smith's Prize in 1907 for an essay on the proper motions of stars, during the Greenwich years in which he introduced the two star-drift analysis. The eclipse plates of 1919 and The Internal Constitution of the Stars (1926) are later. 1907 is the earliest dated item. Coder's call."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1907; 1926"}], how_known: "1907, 1919, and 1926 all fall in 1850 to 1949 (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "Kendal"}], how_known: "England is Northern Europe in regions.csv."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S2, locator: "Greenwich; Cambridge"}], how_known: "Greenwich from 1905 and Cambridge from 1913. The 1919 eclipse was on Principe. The chairs are in England."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "biography"}], how_known: "MacTutor's grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "title page"}], how_known: "The 1928 book is English."}
  occupations: {value: ["astronomer", "professor"], certainty: 0.7, cites: [{source: S1, locator: "title page"}, {source: S2, locator: "Plumian"}], how_known: "Title page: Plumian Professor of Astronomy, Cambridge. MacTutor dates the chair to 1913."}

contribution:
  primary_domain: physics
  era_bucket: 20c_early
  fields: {value: ["stellar structure", "relativity"], certainty: 0.7, cites: [{source: S2, locator: "internal constitution; relativity"}], how_known: "The dated scientific books MacTutor names run from the 1907 essay through The Internal Constitution of the Stars (1926) and the relativity book (1923). Those years are inside 1900–1949. Theoretical astrophysics is coded physics."}
  lasting_original_contributions:
    - {value: "Analysis of two star-drifts, and the 1907 essay on proper motions", kind: theory, year: 1907, lasting: "MacTutor, quoting Plummer, says he introduced the two star-drift analysis in the Greenwich years and won the Smith's Prize in 1907 for proper motions.", certainty: 0.5, cites: [{source: S2, locator: "Greenwich; 1907"}], how_known: "MacTutor. The papers were not opened. The year 1907 is the prize essay; the star-drift method is not given a separate year."}
    - {value: "The 1919 eclipse test of the bending of light", kind: discovery, year: 1919, lasting: "MacTutor: the Principe plates were the first confirmation that gravity bends light as relativity predicted. He records one plate agreeing with Einstein on 3 June 1919.", certainty: 0.7, cites: [{source: S2, locator: "1919"}], how_known: "MacTutor, including his own notebook line as quoted there."}
    - {value: "The mass-luminosity relation and the internal constitution of the stars", kind: theory, year: 1926, lasting: "MacTutor: he discovered the mass-luminosity relationship, calculated the abundance of hydrogen, and explained Cepheid pulsation. The Internal Constitution of the Stars is 1926.", certainty: 0.7, cites: [{source: S2, locator: "1926"}], how_known: "MacTutor. The book was not opened."}
  evidence_of_impact:
    - {value: "Fellow of the Royal Society, soon after taking the Cambridge observatory in 1914", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "Royal Society"}], how_known: "MacTutor. The election year is not stated."}
  major_works:
    - {value: "Mathematical Theory of Relativity", year: 1923, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1923"}], how_known: "MacTutor. Not read."}
    - {value: "The Internal Constitution of the Stars", year: 1926, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1926"}], how_known: "MacTutor. Not read."}
    - {value: "The Nature of the Physical World", year: 1928, kind: book, certainty: 0.7, cites: [{source: S1, locator: "title page"}], how_known: "Gifford Lectures of 1927, Macmillan printing 1928. Read in archive OCR."}
  honours:
    - {value: "Knighted", year: 1930, certainty: 0.7, cites: [{source: S2, locator: "1930"}], how_known: "MacTutor."}
    - {value: "Order of Merit", year: 1938, certainty: 0.7, cites: [{source: S2, locator: "1938"}], how_known: "MacTutor."}
  definition_fit: {value: "clearly meets", rationale: "The stellar-structure results and the 1919 light-bending test are lasting original work.", certainty: 0.7, cites: [{source: S2, locator: "1919; 1926"}], how_known: "MacTutor."}

childhood:
  family_religion: {value: "Quaker", certainty: 0.7, cites: [{source: S2, locator: "parents"}], how_known: "Both parents were from Quaker families. His father taught at a Quaker training college."}
  family_religious_practice: {value: UNKNOWN, how_known: "The Quaker family is stated. Meetings and practice are not."}
  parents_and_household:
    - {value: "Father Arthur Henry Eddington, headmaster of Stramongate School, died of typhoid in 1884", name: "Arthur Henry Eddington", role: father, certainty: 0.7, cites: [{source: S2, locator: "father"}], how_known: "MacTutor."}
    - {value: "Mother Sarah Ann Shout, from Darlington, brought up Arthur and an older sister after 1884", name: "Sarah Ann Shout", role: mother, certainty: 0.7, cites: [{source: S2, locator: "mother"}], how_known: "MacTutor."}
  household_circumstances: {value: "After the father's death in 1884 the mother raised the children on relatively little income. The family moved to Weston-super-Mare.", certainty: 0.7, cites: [{source: S2, locator: "1884"}], how_known: "MacTutor."}
  schooling:
    - {value: "Educated at home, then three years at a preparatory school in Weston-super-Mare", stage: "elementary school", certainty: 0.7, cites: [{source: S2, locator: "Weston"}], how_known: "MacTutor. Years not given."}
    - {value: "Brymelyn School, Weston-super-Mare, day pupil from 1893. Mathematics stopped short of the calculus.", stage: "grammar or secondary school", years: "from 1893", certainty: 0.7, cites: [{source: S2, locator: "1893"}], how_known: "MacTutor."}
    - {value: "Owens College, Manchester, 1898 to 1902. B.Sc. with First Class Honours, 1902. Horace Lamb taught him mathematics.", stage: university, years: "1898-1902", certainty: 0.7, cites: [{source: S2, locator: "Owens"}], how_known: "MacTutor. A Somerset scholarship in 1898, before he was sixteen."}
    - {value: "Trinity College, Cambridge, from 1902. Senior Wrangler, 1904. M.A., 1905. Taught by E. T. Whittaker, A. N. Whitehead, and E. W. Barnes.", stage: university, years: "1902-1905", certainty: 0.7, cites: [{source: S2, locator: "Trinity"}], how_known: "MacTutor."}
  early_mathematics: {value: other, certainty: 0.7, cites: [{source: S2, locator: "Brymelyn"}], how_known: "MacTutor: at Brymelyn he excelled in mathematics, and the school stopped short of the calculus. He entered Owens in 1898 before he was sixteen. The page does not say Euclid-style geometry, so the value is other rather than a named level."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "A loan of a 3 inch telescope when he was less than 10", age: "under 10", certainty: 0.7, cites: [{source: S2, locator: "telescope"}], how_known: "MacTutor."}
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Schooling in English literature is not a statement of the home language."}
  notable_events:
    - {value: "His father died of typhoid in 1884, before Arthur was two", age: "under 2", certainty: 0.7, cites: [{source: S2, locator: "1884"}], how_known: "MacTutor."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1907-1926", certainty: 0.5, cites: [{source: S2, locator: "1907; 1926"}], how_known: "From the Smith's Prize essay to The Internal Constitution of the Stars. The 1928 lectures fall after that end. No change of view is documented, so the adult text still counts for the span (P31). Fundamental Theory was published in 1946, after his death, and was not read."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "The physical scheme is a metrical extract from a wider reality. Strict causality has dropped out of the material world. A spiritual domain has the same kind of sanction as the physical world. He refuses to wind God up as the start of thermodynamics.", certainty: 0.7, cites: [{source: S1, locator: "summary (2) and (4); chapter IV"}], how_known: "The 1928 lectures."}
  primary_system: {value: IDEAL, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "chapter XIII"}], how_known: "Published lectures, archive OCR, so not 1.0. He argues that the substratum of everything is of mental character, and the summary says the physical world has no actuality apart from consciousness. Alternative BELOW_THRESHOLD if that is only a suggestion. Not PANT: the Power is greater than consciousness, and the identity of God and Nature is a 'perhaps.' Not CHRIST: the lectures do not confess Christ."}
  secondary_system: {value: UNKNOWN, how_known: "The mystical passages are part of the same lectures. He does not publish a second system."}
  candidate_codes_considered:
    - {code: IDEAL, reason: "For: 'the substratum of everything is of mental character,' and consciousness is restored to the fundamental position."}
    - {code: PANT, reason: "Against: 'perhaps, the God within creates the God in Nature' is hedged. A Power greater than consciousness is not the two-part identity of God and the world."}
    - {code: CHRIST, reason: "Against: Quaker upbringing and wartime objection are affiliation and heritage. The lectures do not state a Christian creed."}
    - {code: DEISM, reason: "Against: he calls the wind-up God, who then leaves the world to chance, a crude doctrine, and he is unwilling to accept a discontinuity in the divine nature. He does not reject revelation."}
    - {code: ATHE, reason: "Against: he is uneasy that God should be an unnecessary hypothesis, and he speaks of a Power and of mystical experience of God."}
  lio_axes:
    A_locus: {value: 2, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "chapter XIII"}], how_known: "One book, archive OCR. The locus sentences are hedged ('may,' 'perhaps'), so 0.5. Alternative below the bar if the hedges leave no claim.", alternatives: [{value: BELOW_THRESHOLD, note: "'We may find a Power' and 'perhaps, the God within creates the God in Nature' can be read as suggestions, not a location of God.", cites: [{source: S1, locator: "chapter XIII; chapter XV"}]}], rationale: "Mixed: a Power in the background, greater than but akin to consciousness, and, with a 'perhaps,' a God within and a God in Nature. He rejects the God who only winds the universe and leaves it. Not A 0, because the Power is in the background of which mind is part. Not A 4."}
    B_cause: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "summary (2)"}], how_known: "Scored on his account of nature (P6). He is a scientist (stellar structure and the light-bending test). This is his own statement, not the P35 inference. Archive OCR caps the written book at 0.7. Alternative 3 if the laws he still uses are the course, and the drop of strict causality is not an exception.", alternatives: [{value: 3, note: "He still looks toward classical laws and quantum laws in one scheme. If abandoning strict causality only refuses a deterministic reading, and states no exception, B is 3.", cites: [{source: S1, locator: "chapter X; summary (2)"}]}], rationale: "Mixed: 'Strict causality is abandoned in the material world' and 'has dropped out permanently,' while the controlling laws are still being reconstructed. Not B 4. Not B 3, because the permanent drop of strict causality is a stated break in deterministic order, not silence about exceptions. Not B 1: he does not say miracles or chance are the ordinary course. The wind-up-and-leave-to-chance doctrine is one he calls crude and does not adopt."}
    C_ledger: {value: BELOW_THRESHOLD, how_known: "He raises absolute values and an Absolute Valuer as an open alternative to the inward monitor. He does not state a ledger of reward, punishment, or impersonal consequence."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "summary (4)"}], how_known: "Published lectures, archive OCR. Alternative 3 if the spiritual experience is only private and science decides the world.", alternatives: [{value: 3, note: "If the spiritual domain has no say about the world, and physics keeps its own scheme, D is 3.", cites: [{source: S1, locator: "summary (4)"}]}], rationale: "D 2: the sanction for a real physical world and the sanction for a spiritual domain 'do not seem to differ in any essential respect.' Mystical experience of God is intimate knowledge, and a theology of God's attributes is symbolic, as science is. He does not put either over the other."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "summary (2)"}], how_known: "Scored on the world's order (P7). The abandonment of strict causality is said of the material world, not of one people.", rationale: "The material world is the scope. No hidden exception for an in-group is stated."}
  mid_basin: {value: BELOW_THRESHOLD, certainty: 0.5, cites: [{source: S1, locator: "chapter XIII"}], how_known: "A is 2 only at 0.5, under the 0.7 bar (P4, P10). Even at 0.7, A 2 has no true or false branch and would be TODO. It is not TODO here because the axis is under the bar.", rationale: "Not scored as mid-basin. A is not a transcendent God at 0.7, and B is not a lawful order at 3 or 4."}
  statements:
    - text: "It is difficult for the matter-of-fact physicist to accept the view that the substratum of everything is of mental character."
      cites: [{source: S1, locator: "chapter XIII"}]
      date: "1928"
      context: "The Nature of the Physical World, the chapter Reality. He then argues the rival 'concrete' stuff is a schedule of pointer readings."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-07
      note: "Internet Archive OCR of the 1928 Macmillan printing. Spaces normalized. Not checked against the page image."
    - text: "And here, if anywhere, we may find a Power greater than but akin to consciousness."
      cites: [{source: S1, locator: "chapter XIII"}]
      date: "1928"
      context: "Same chapter, after he refuses to reduce God to differential equations. The background is where mental consciousness lies."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-07
    - text: "In this sense, perhaps, the God within creates the God in Nature."
      cites: [{source: S1, locator: "chapter XV"}]
      date: "1928"
      context: "Science and Mysticism, Significance and Values. The previous sentences say that by our values we bring out the broad characteristics we esteem."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-07
    - text: "Strict causality is abandoned in the material world. Our ideas of the controlling laws are in process of reconstruction and it is not possible to predict what kind of form they will ultimately take; but all the indications are that strict causality has dropped out permanently."
      cites: [{source: S1, locator: "summary (2)"}]
      date: "1928"
      context: "His own summary of the leading points, at the end of Science and Mysticism."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-07
    - text: "Scientists and theologians alike must regard as somewhat crude the naive theological doctrine which (suitably disguised) is at present to be found in every textbook of thermodynamics, namely that some billions of years ago God wound up the material universe and has left it to chance ever since."
      cites: [{source: S1, locator: "chapter IV"}]
      date: "1928"
      context: "The Running-Down of the Universe. He says he is not drawing a hasty proof of a Creator from entropy."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-07
    - text: "The sanction for correlating a \"real\" physical world to certain feelings of which we are conscious does not seem to differ in any essential respect from the sanction for correlating a spiritual domain to another side of our personality."
      cites: [{source: S1, locator: "summary (4)"}]
      date: "1928"
      context: "The fourth point of the same summary."
      axes: [D_authority]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-07
  changes_over_life: []
  coder_notes: "Coder's call: IDEAL, not CHRIST and not PANT. Coder's call: A 2 at 0.5 because 'may' and 'perhaps' hedge the locus. Coder's call: B 2, not the P35 default of 3, because he states that strict causality has dropped out. Coder's call: first lasting year 1907. Quotes are from archive OCR with spaces normalized, not from a checked printing."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond an English birth and a Quaker family."}
  religious_heritage_by_birth: {value: "Quaker", certainty: 0.7, cites: [{source: S2, locator: "parents"}], how_known: "Both parents were from Quaker families. This is heritage, not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1907-1926", certainty: 0.5, cites: [{source: S2, locator: "1907; 1926"}], how_known: "See working_years. The 1928 book is after this end and agrees with the span that was scored."}
  age_at_first_lasting_contribution: {value: 25, certainty: 0.5, cites: [{source: S2, locator: "1882; 1907"}], how_known: "1907 minus 1882. If the lasting item is the 1919 eclipse instead, the age is 36. If it is the 1926 book, the age is 43."}
  first_evidence_of_lio_type_views: {value: "1928: The Nature of the Physical World (age 45)", certainty: 0.5, cites: [{source: S1, locator: "1928"}], how_known: "The lectures state a view of the world's order at 2, which is not the LIO pole. The year is the book year. Earlier papers were not read for this. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "after major work", rationale: "1928 is after the 1926 end used here. No change from the span is documented.", certainty: 0.5, cites: [{source: S1, locator: "1928"}, {source: S2, locator: "1926"}], how_known: "The end of the span is the coder's call."}
  worldview_during_major_work: {value: "No separate statement from 1907 to 1926 was read. The 1928 lectures are the account used, and they are after that end.", certainty: 0.5, cites: [{source: S1, locator: "1928"}], how_known: "P31: the later text agrees with nothing earlier, because nothing earlier was read. The scores still use it. The timing field says so."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lectures are an argument from physics to a wider background, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "summary"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "He does not identify God with Nature. The sentence that comes closest is hedged with 'perhaps.'", certainty: 0.7, cites: [{source: S1, locator: "chapter XV"}], how_known: "His wording."}
  reading: "Lane B, as belief, not a finding. A mental substratum and a dropped strict causality are not the circle. The fear hypothesis is not applied."
  notes: "The archive OCR was not checked against the Macmillan pages."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_protestant
    detail: "MacTutor: a Quaker family, and a conscientious objector in 1914-18 on that tradition, so he stayed at his Cambridge research. Quaker is coded with the Protestant group. The 1928 lectures do not name a church."
    cites: [{source: S2, locator: "1914-18"}]
  conformity_pressure:
    level: unknown
    evidence: "MacTutor says the war years were highly stressful and that he avoided active service. It does not document a prosecution or a loss of post."
  practice_gap:
    gap: aligned
    evidence: "The wartime objection is the documented adult act tied to the Quaker tradition. The 1928 lectures speak of God and do not reject that tradition."
    cites: [{source: S2, locator: "conscientious objector"}, {source: S1, locator: "chapter XIII"}]

institutions:
  - {value: "Royal Observatory, Greenwich", role: "astronomer", kind: "research institute", years: "from 1905", certainty: 0.7, cites: [{source: S2, locator: "1905"}], how_known: "MacTutor: appointed before the end of 1905. The leaving year is the 1913 Cambridge chair."}
  - {value: "Trinity College, Cambridge", role: "fellow; earlier, student", kind: university, years: "1902-1905; fellowship 1907", certainty: 0.7, cites: [{source: S2, locator: "Trinity"}], how_known: "MacTutor."}
  - {value: "University of Cambridge", role: "Plumian Professor of Astronomy from 1913; director of the Cambridge Observatory from 1914", kind: university, years: "from 1913", certainty: 0.7, cites: [{source: S2, locator: "1913; 1914"}], how_known: "MacTutor."}
collaborators:
  - {value: "Horace Lamb", relation: teacher, certainty: 0.7, cites: [{source: S2, locator: "Owens"}], how_known: "MacTutor: Lamb's lectures at Owens influenced him."}
  - {value: "Alfred North Whitehead", relation: teacher, roster_id: whitehead-alfred-north, certainty: 0.7, cites: [{source: S2, locator: "Trinity"}], how_known: "MacTutor: Whitehead taught him at Trinity."}
  - {value: "Albert Einstein", relation: "influenced by", roster_id: einstein-albert, certainty: 0.7, cites: [{source: S2, locator: "1915"}], how_known: "MacTutor: in 1915 he received Einstein's papers through the Royal Astronomical Society and took up general relativity."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 483"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The 1928 quotations are Internet Archive OCR. They were not checked against the Macmillan page images."
    - "The first lasting year 1907 is the Smith's Prize essay. The star-drift method is undated within the Greenwich years. 1919 and 1926 are later candidates."
    - "The 1928 lectures sit after the 1926 end of the span used here."
  open_questions:
    - "Check the OCR lines against the 1928 pages before treating the wording as settled."
    - "A page of the 1907 essay, or of the 1926 book, if either states a view of law that differs from the lectures."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Arthur Stanley Eddington"
    citation: "Eddington, A. S. The Nature of the Physical World. New York: Macmillan, 1928. Gifford Lectures, University of Edinburgh, January to March 1927. Internet Archive OCR: https://archive.org/stream/natureofphysical00eddi/natureofphysical00eddi_djvu.txt"
    url: "https://archive.org/stream/natureofphysical00eddi/natureofphysical00eddi_djvu.txt"
    accessed: 2026-12-07
    reliability_note: "The 1928 book is in the public domain. This reading is the archive OCR, not a check against the page images. Wording used below was copied with the OCR's extra spaces removed."
    source_quality: "primary / own words"
    used_for: [worldview, lane_b, religion_conformity]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "J. J. O'Connor and E. F. Robertson"
    citation: "O'Connor, J. J., and E. F. Robertson. 'Arthur Stanley Eddington.' MacTutor History of Mathematics, last update October 2003. https://mathshistory.st-andrews.ac.uk/Biographies/Eddington/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Eddington/"
    accessed: 2026-12-07
    reliability_note: "A university history-of-mathematics biography. Used for life, posts, and the dates of the scientific books. Those books were not opened."
    source_quality: other
    used_for: [identity, basics, contribution, childhood, institutions, collaborators, heritage]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-07
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Arthur Eddington

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Arthur Eddington was the Cambridge astronomer whose 1919 eclipse plates tested the bending of light, and whose 1926 book treated the internal constitution of the stars [S2]. In the 1928 Gifford lectures he says the substratum of everything is mental, and that strict causality has dropped out of the material world [S1]. primary_system IDEAL at 0.7. A 2 at 0.5. B 2 at 0.7. He would plot, faded and hollow. The chart image was not redrawn.

## Life and work

He was born on 28 December 1882 in Kendal and died on 22 November 1944 in Cambridge [S2]. Greenwich from 1905, the Plumian chair in 1913, the observatory in 1914 [S2]. The Principe eclipse was on 29 May 1919 [S2].

## Contribution and impact

The earliest dated item used here is the 1907 Smith's Prize essay on proper motions [S2]. The mass-luminosity work and The Internal Constitution of the Stars are 1926 [S2]. The coarse band is 20c_early. The craft is coded physics because the lasting theory is theoretical astrophysics.

## Childhood and education

His father died in 1884. Both parents were from Quaker families [S2]. Brymelyn School from 1893, Owens College 1898 to 1902, Trinity from 1902, Senior Wrangler in 1904 [S2]. A telescope was lent to him before he was 10 [S2].

## Adult working worldview

He calls the picture of a God who winds the universe and leaves it to chance a crude doctrine, and he will not accept the discontinuity in the divine nature that a bang would imply [S1]. He argues that the substratum is mental, and that a Power greater than but akin to consciousness may be found in the background [S1]. "Perhaps, the God within creates the God in Nature" [S1]. The summary says strict causality is abandoned in the material world and has dropped out permanently [S1]. The sanction for a spiritual domain does not, in his view, differ in kind from the sanction for the physical world [S1].

## Heritage (context only)

Quaker by the parents' families [S2]. That is not the worldview code.

## Timing

The span used is 1907 to 1926. He was 25 in 1907 [S2]. The lectures are 1928, after that end, and no earlier statement of this view was read [S1].

## Lane B notes (labeled belief model)

A mental background, and a nature whose strict causality he says has dropped out. Not the circle. Belief, not a finding.

## Open questions

Check the OCR against the 1928 pages. Read the 1907 essay or the 1926 book if either speaks about law.

## Research log

- 2026-12-07: Read MacTutor and the Internet Archive OCR of The Nature of the Physical World (1928). Did not open the 1907 essay, the 1923 relativity book, or the 1926 stellar book. Did not check the OCR against page images.
