---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Sen's Britannica article and the Britannica Kids article. primary_system BUDDH at 0.7 from the Bhabra letter, in Dhammika's rendering. A stays below the bar: the edicts speak of gods, heaven, and the Buddha, and they do not say where a God is. B stays below the bar: Rock Edict 4 on divine sightings is translated differently, and heaven is a reward, scored on C. C 1 at 0.7 from the heaven sentences. Would not plot. Draft, not reviewed."}

identity:
  id: ashoka
  display_name: "Ashoka"
  roster:
    canonical_name: "Ashoka"
    rank: 490
    F: 1
    models: [Grok]
    band: "single-source (1)"
    status: core
    field: political thought
    field_bucket: politics / law / military
  full_name: {value: "Ashoka", certainty: 0.7, cites: [{source: S1, locator: "Ashoka"}], how_known: "Sen's Britannica article. Also spelled Aśoka."}
  native_name: {value: "Aśoka", certainty: 0.7, cites: [{source: S1, locator: "Aśoka"}], how_known: "The Britannica article."}
  aliases:
    - {name: "Asoka", kind: "other"}
    - {name: "Piyadasi", kind: "other"}

basics:
  birth:
    date: {value: UNKNOWN, how_known: "Britannica Kids says the dates of birth and death are uncertain. No birth year was given in the pages used."}
    place: {value: UNKNOWN, how_known: "The pages used do not give a birthplace."}
  death:
    date: {value: "-238", calendar: julian, approx: true, certainty: 0.5, cites: [{source: S1, locator: "238 BCE?"}, {source: S2, locator: "238 or 232 bc"}], how_known: "Sen gives died 238? BCE and a reign to about 238. Britannica Kids gives 238 or 232. The year is disputed, so 0.5.", alternatives: [{value: "-232", note: "Britannica Kids, the other end of the reign.", cites: [{source: S2, locator: "232 bc"}]}]}
    place: {value: "India", modern_name: "India", polity_then: "Mauryan empire", certainty: 0.5, cites: [{source: S1, locator: "India"}], how_known: "Sen's heading says India. The city is not named. Certainty 0.5 because the place is only the country."}
  first_lasting_contribution_year: {value: -257, certainty: 0.5, cites: [{source: S1, locator: "eighth year"}, {source: S1, locator: "c. 265"}], how_known: "Sen says the Kalinga conquest was in the eighth year of the reign, and he gives the reign as c. 265-238 BCE. The eighth year of an accession about 265 is about 258 or 257. The edicts follow that war. The year is approximate, and the accession itself is disputed."}
  era_bucket: {value: "-500 to 499", certainty: 0.5, cites: [{source: S1, locator: "eighth year"}], how_known: "A year near 257 BCE falls in this bucket (P2). The year itself is 0.5."}
  region_of_birth: {value: UNKNOWN, how_known: "No birthplace was read. The empire is India."}
  region_of_work: {value: "South Asia", certainty: 0.7, cites: [{source: S1, locator: "India"}, {source: S2, locator: "Indian subcontinent"}], how_known: "India is South Asia in the region list."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "his"}], how_known: "Sen's article. One source."}
  languages_of_work: {value: UNKNOWN, how_known: "The edicts were read in an English rendering. The language of the inscriptions was not scored from that rendering."}
  occupations: {value: ["emperor"], certainty: 0.7, cites: [{source: S1, locator: "emperor"}], how_known: "Sen's article."}

contribution:
  primary_domain: politics_statecraft
  era_bucket: ancient
  fields: {value: ["statecraft", "dharma"], certainty: 0.5, cites: [{source: S1, locator: "conquest by dharma"}], how_known: "The dated window used is the disputed reign. Every candidate year is before 500 CE, so the coarse band is ancient."}
  lasting_original_contributions:
    - {value: "The rock and pillar edicts, and the policy of conquest by dharma", year: -257, kind: work, lasting: "Sen says the inscriptions contain his statements and that the policy replaced armed conquest after Kalinga.", certainty: 0.5, cites: [{source: S1, locator: "rock edicts"}], how_known: "Sen's article. The year follows the disputed eighth regnal year."}
  evidence_of_impact:
    - {value: "Sen says Ashoka's patronage spread Buddhism through India and beyond.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "spread"}], how_known: "Sen's article."}
  major_works:
    - {value: "Major Rock Edicts", year: -257, kind: other, certainty: 0.5, cites: [{source: S1, locator: "rock edicts"}], how_known: "Sen. The year is approximate."}
    - {value: "Pillar Edicts", kind: other, certainty: 0.7, cites: [{source: S1, locator: "pillar edicts"}], how_known: "Sen. A year was not fixed in the pages used."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The edicts and the dharma policy are lasting statecraft, on Sen's account.", certainty: 0.7, cites: [{source: S1, locator: "dharma"}], how_known: "Sen's article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "The pages used do not describe the childhood household religion."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Son of the Mauryan emperor Bindusara.", name: "Bindusara", role: father, certainty: 0.7, cites: [{source: S2, locator: "Bindusara"}], how_known: "Britannica Kids."}
  household_circumstances: {value: UNKNOWN, how_known: "The succession fight is stated. The childhood household is not described."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "After Bindusara died, he fought with his brothers for the throne.", certainty: 0.7, cites: [{source: S2, locator: "brothers"}], how_known: "Britannica Kids. The fight is before the reign used as the work."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "-257 to -238", certainty: 0.5, cites: [{source: S1, locator: "eighth year"}, {source: S1, locator: "238"}], how_known: "From the approximate year of the Kalinga turn to the death year used. Both ends are disputed."}
  nominal_affiliations:
    - {value: "In the Minor Rock Edict, in Dhammika's rendering, he says he became a lay-disciple more than two and a half years earlier, and that he has visited the Sangha for more than a year.", certainty: 0.7, cites: [{source: S3, locator: "lay-disciple"}], how_known: "The rendering. One translation."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The edicts read do not say how observation stands to a teaching about nature."}
  primary_system: {value: BUDDH, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "Buddha, the Dhamma and Sangha"}], how_known: "The Bhabra letter, in Dhammika's rendering: he tells the Sangha how great his faith in the Buddha, the Dhamma, and the Sangha is, and that whatever the Buddha spoke is well spoken. Certainty 0.7 because this is a translation, and because the public edicts, on Sen's account, speak of dharma without a creed. Alternative: the public dharma is a civic ethic and BUDDH is only the address to the Sangha.", alternatives: [{value: BELOW_THRESHOLD, note: "Sen says he spoke of Buddhism only to his coreligionists. If the public record does not carry the code, the code stays below the bar. The Bhabra letter is his, and it is used.", cites: [{source: S1, locator: "coreligionists"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The edicts urge respect for other sects. That is not a second system of his."}
  candidate_codes_considered:
    - {code: BUDDH, reason: "The Bhabra letter states faith in the Buddha, the Dhamma, and the Sangha. The Minor Rock Edict says he became a lay-disciple."}
    - {code: HINDU, reason: "Against: the edicts honor brahmans and do not confess a Vedic creed."}
    - {code: JAIN, reason: "Against: non-injury is shared. The Bhabra letter names the Buddha."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The edicts use the title Beloved of the Gods. The Minor Rock Edict says people who had not associated with the gods now do so. Heaven is named as a reward. The Bhabra letter states faith in the Buddha. None of these sentences says where a God is, or that there is no God. The system file for BUDDH leaves A below the bar, and a code does not set the axis.", note: "Gods, heaven, and the Buddha are named. A place is not."}
    B_cause: {value: BELOW_THRESHOLD, how_known: "Scored on the account of nature (P6). He is not a scientist (P30). Rock Edict 4, in Dhammika's rendering, says sightings of heavenly cars, elephants, and bodies of fire increased with the practice of Dhamma. Sen's translation, as printed in Thapar's appendix, says displays of heavenly chariots shown to the people. The two renderings do not agree on whether the edict reports events in nature. Heaven as a reward is scored on C, not on B.", note: "The sightings sentence was checked, and the renderings differ."}
    C_ledger: {value: 1, basis: written_profession, certainty: 0.7, cites: [{source: S3, locator: "attain heaven"}, {source: S3, locator: "win you heaven"}], how_known: "Dhammika's rendering. A translation, so not 1.0. The Minor Rock Edict says even the humble, if zealous, can attain heaven. The separate edict to the officers says failure wins neither heaven nor the king's pleasure, and duty done will win heaven. Alternative 2 if heaven is a traditional phrase and the edict is only about this-world duty.", alternatives: [{value: 2, note: "If heaven is a phrase of the time and the working claim is only the king's pleasure and public welfare, C is 2.", cites: [{source: S3, locator: "king's pleasure"}]}], rationale: "Leans to a personal ledger: zeal and duty are tied to attaining heaven. The limit is that the same edicts also speak of welfare in this world, so C is 1, not 0."}
    D_authority: {value: UNKNOWN, how_known: "The Bhabra letter says what the Buddha spoke is well spoken. That ranks a teaching. It does not rank revelation against observation of nature."}
    E_scope: {value: UNKNOWN, how_known: "Scored on the world's order (P7). Non-injury to living beings is a moral rule in the edicts. It does not say whether physical events have an in-group exemption."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A and B are both below the bar. The test cannot come out true or false (P4).", note: "He would not plot."}
  statements:
    - text: "You know, reverend sirs, how great my faith in the Buddha, the Dhamma and Sangha is. Whatever, reverend sirs, has been spoken by Lord Buddha, all that is well-spoken."
      cites: [{source: S3, locator: "Bhabra"}]
      context: "The Bhabra letter, in Dhammika's rendering. He salutes the Sangha and then names texts he wants monks, nuns, laymen, and laywomen to hear."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read on the Access to Insight page of Dhammika's rendering. The stone and a scholarly edition were not opened. Used for the code. Not used to score A."
    - text: "It is now more than two and a half years since I became a lay-disciple, but until now I have not been very zealous. But now that I have visited the Sangha for more than a year, I have become very zealous. Now the people in India who have not associated with the gods do so. This is the result of zeal and it is not just the great who can do this. Even the humble, if they are zealous, can attain heaven."
      cites: [{source: S3, locator: "Minor Rock Edict"}]
      context: "Minor Rock Edict, Dhammika's rendering. He is explaining the result of zeal."
      axes: [A_locus, C_ledger]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Same page. Used for C. The gods sentence does not place a God."
    - text: "The sighting of heavenly cars, auspicious elephants, bodies of fire and other divine sightings has not happened for many hundreds of years. But now because Beloved-of-the-Gods, King Piyadasi promotes restraint in the killing and harming of living beings, proper behavior towards relatives, Brahmans and ascetics, and respect for mother, father and elders, such sightings have increased."
      cites: [{source: S3, locator: "Rock Edict 4"}]
      context: "Major Rock Edict 4, Dhammika's rendering, after he says the sound of the drum has been replaced by the sound of the Dhamma."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Not used to score B. Thapar's rendering of the same edict speaks of displays shown to the people. The two renderings differ."
  changes_over_life:
    - {value: "Sen says that after the Kalinga war he renounced armed conquest and adopted conquest by dharma, and that he then came in touch with Buddhism and adopted it.", certainty: 0.7, cites: [{source: S1, locator: "Kalinga"}], how_known: "Sen's article. The edict phase is the phase scored."}
  coder_notes: "Coder's call: BUDDH at 0.7 from the Bhabra letter, with the public-dharma alternative named. Coder's call: A and B stay below the bar. C 1 at 0.7 from the heaven sentences in one rendering. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond the Mauryan house."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: "The Minor Rock Edict says he became a lay-disciple. That is adult, not a childhood initiation.", certainty: 0.7, cites: [{source: S3, locator: "lay-disciple"}], how_known: "Dhammika's rendering. Recorded here as the adult step. Childhood initiation was not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "-257 to -238", certainty: 0.5, cites: [{source: S1, locator: "eighth year"}, {source: S1, locator: "238"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: UNKNOWN, how_known: "The birth year is unknown, so the age cannot be computed."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "No axis is scored at 3 or 4. C is 1."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "No axis is scored at 3 or 4.", certainty: 0.7, cites: [{source: S3, locator: "the edicts"}], how_known: "The rendering read."}
  worldview_during_major_work: {value: "The edicts and the Bhabra letter are the working record used. They are inside the disputed reign.", certainty: 0.5, cites: [{source: S3, locator: "lay-disciple"}], how_known: "The rendering."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is rule and edict, not a formal system of definition and consequence.", certainty: 0.7, cites: [{source: S1, locator: "edicts"}], how_known: "Sen's article. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S2, locator: "Bindusara"}], how_known: "No childhood formal training was read."}
  circle_present: {value: "unclear", rationale: "The edicts name gods and heaven. They do not identify a God with the world.", certainty: 0.5, cites: [{source: S3, locator: "gods"}], how_known: "The rendering. Lane B only."}
  reading: "Lane B, as belief, not a finding. A Buddhist emperor whose locus and cause stay unscored is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "Heaven is scored on C in Lane A. It is not a Lane B finding."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: buddhist
    detail: "The Bhabra letter, in Dhammika's rendering, states faith in the Buddha, the Dhamma, and the Sangha. The Minor Rock Edict says he became a lay-disciple."
    cites: [{source: S3, locator: "Buddha, the Dhamma and Sangha"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction against him for religious dissent. He is the ruler in the edicts."
  practice_gap:
    gap: aligned
    evidence: "The letter to the Sangha and the lay-disciple sentence agree. The public edicts urge respect for other sects, which the same record presents as part of his dharma, not as a rejection of the Sangha."
    cites: [{source: S3, locator: "lay-disciple"}]

institutions:
  - {value: "Mauryan empire", role: "emperor", kind: other, certainty: 0.7, cites: [{source: S1, locator: "Mauryan"}], how_known: "Sen's article."}
  - {value: "Sangha", role: "lay-disciple, on the Minor Rock Edict", kind: other, certainty: 0.7, cites: [{source: S3, locator: "Sangha"}], how_known: "Dhammika's rendering."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 490"}], how_known: "The study roster."}
  controversies:
    - {value: "The death year. Sen gives 238? BCE. Britannica Kids gives 238 or 232.", certainty: 0.5, cites: [{source: S1, locator: "238"}, {source: S2, locator: "232"}], how_known: "Named on the death date."}
    - {value: "Rock Edict 4. Dhammika renders divine sightings. Thapar's appendix renders displays shown to the people.", certainty: 0.5, cites: [{source: S3, locator: "Rock Edict 4"}], how_known: "Named on B. B was not scored."}
  data_quality_flags:
    - "Birth year and birthplace unknown."
    - "The edicts were read in Dhammika's English rendering, not in the Prakrit and not in Hultzsch."
    - "The first-contribution year depends on a disputed accession."
  open_questions:
    - "Read Rock Edict 4 in a scholarly translation that settles sightings against displays. That could move B."
    - "A sentence that places the gods, or denies them. That could move A."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Amulya Chandra Sen"
    citation: "Sen, Amulya Chandra. 'Ashoka.' Encyclopaedia Britannica. Archived copy, 21 August 2015. Died 238? BCE. Reign c. 265-238 BCE, also given as c. 273-232 BCE. Kalinga in the eighth year. https://web.archive.org/web/20150821061910/www.britannica.com/biography/Ashoka"
    url: "https://web.archive.org/web/20150821061910/www.britannica.com/biography/Ashoka"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article, read in an archived copy. Used for the life, the Kalinga turn, and the patronage of Buddhism."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, institutions]
  - id: S2
    type: tertiary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Britannica Kids. 'Ashoka.' Died 238? BC. Reign from about 265 to 273 BC until about 238 or 232 BC. Son of Bindusara. https://kids.britannica.com/students/article/Ashoka/272979"
    url: "https://kids.britannica.com/students/article/Ashoka/272979"
    accessed: 2026-12-26
    reliability_note: "A Britannica student article. Used with Sen for the disputed reign and the father."
    source_quality: "reference entry"
    used_for: [basics, childhood]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Ashoka"
    citation: "Ashoka. The edicts, English rendering by Ven. S. Dhammika. The Wheel Publication No. 386/387. Buddhist Publication Society, 1993. Read on Access to Insight. Minor Rock Edict, Bhabra, Rock Edict 4. https://accesstoinsight.org/lib/authors/dhammika/wheel386.html"
    url: "https://accesstoinsight.org/lib/authors/dhammika/wheel386.html"
    accessed: 2026-12-26
    reliability_note: "A published rendering, read on a web page. The Prakrit and Hultzsch were not opened. Scores that rest on it stay at 0.7."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity, heritage]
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

# Ashoka

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Ashoka was the Mauryan emperor. The birth year is unknown. Sen gives the death as 238? BCE [S1]. After Kalinga he took up conquest by dharma [S1]. In the Bhabra letter, as rendered by Dhammika, he states faith in the Buddha, the Dhamma, and the Sangha [S3]. primary_system is BUDDH at 0.7. A and B stay below the bar. C is 1 at 0.7 from the heaven sentences. He would not plot. The chart image was not redrawn.

## Life and work

Son of Bindusara, then the throne, then Kalinga [S2] [S1]. The edicts are the public record [S1].

## Contribution and impact

The span used is about 257 to 238 BCE, at 0.5. The coarse band is ancient.

## Childhood and education

The pages used name the father and the fight for the throne [S2]. The childhood religion was not stated.

## Adult working worldview

The Bhabra letter is the Buddhist confession used [S3]. The edicts name gods and heaven and do not place a God. Rock Edict 4 is translated in two ways, so B stays below the bar. He would not plot.

## Heritage (context only)

No heritage line beyond the Mauryan house was read.

## Timing

The birth year is unknown, so the age is unknown. No axis is scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is rule and edict [S1]. No circle was scored. Belief, not a finding.

## Open questions

A scholarly rendering of Rock Edict 4. A sentence that places the gods.

## Research log

- 2026-12-26: Read Sen's Britannica article in the archived copy, the Britannica Kids article, and Dhammika's rendering on Access to Insight. Hultzsch and the Prakrit were not opened. Thapar's rendering of Rock Edict 4 was seen in a search extract and was not used as the scored text.
