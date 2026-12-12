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
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. Life from the Britannica article body. Worldview from the 1780 English letters to his daughter, archive OCR. A 0 at 0.7, alternative 1. B 3 at 0.7, alternative 2: laws of nature, suspended for the miracles of Jesus, then a stated cessation. Would plot dark. mid_basin stays below the bar because the B alternative is 2. Draft, not reviewed."}

identity:
  id: von-haller-albrecht
  display_name: "Albrecht von Haller"
  roster:
    canonical_name: "Albrecht von Haller"
    rank: 440
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Albrecht von Haller", certainty: 0.7, cites: [{source: S1, locator: "Albrecht von Haller"}], how_known: "The Britannica article body. One source. The letters call him Baron Haller."}
  native_name: {value: UNKNOWN, how_known: "The article and the English letters use Albrecht von Haller. A different spelling in German was not read."}
  aliases: []

basics:
  birth:
    date: {value: "1708-10-16", certainty: 0.7, cites: [{source: S1, locator: "Oct. 16, 1708"}], how_known: "The Britannica article body, in the opening sentence, not the Quick Facts box alone. One source."}
    place: {value: "Bern", modern_name: "Bern, Switzerland", polity_then: "Bern", certainty: 0.7, cites: [{source: S1, locator: "Bern"}], how_known: "The article says he was born in Bern and calls him a Swiss biologist. It does not give a constitutional title for 1708, so the polity is left as Bern."}
  death:
    date: {value: "1777-12-12", certainty: 0.7, cites: [{source: S1, locator: "Dec. 12, 1777"}], how_known: "The same sentence. One source. The article also says he died aged 69."}
    place: {value: "Bern", modern_name: "Bern, Switzerland", polity_then: "Bern", certainty: 0.7, cites: [{source: S1, locator: "died Dec. 12, 1777, Bern"}], how_known: "The article. Same limit on the polity name."}
  first_lasting_contribution_year: {value: 1757, certainty: 0.5, cites: [{source: S1, locator: "1757–66"}], how_known: "Elementa Physiologiae Corporis Humani begins in 1757. The irritability experiments are placed in the Göttingen years, 1736-53, with no publication year in the article. The year might be earlier. That is why the certainty is 0.5.", alternatives: [{value: 1736, note: "The article dates the experimentation that produced the Elementa to the Göttingen chair, 1736-53, and does not date a paper.", cites: [{source: S1, locator: "1736–53"}]}]}
  era_bucket: {value: "1750 to 1849", certainty: 0.5, cites: [{source: S1, locator: "1757–66"}], how_known: "1757 is in this bucket (P2). Certainty 0.5 because an undated Göttingen publication before 1750 would fall in the previous bucket.", alternatives: [{value: "1600 to 1749", note: "If the first published result is in the Göttingen years before 1750.", cites: [{source: S1, locator: "1736–53"}]}]}
  region_of_birth: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Swiss"}], how_known: "Switzerland is Western Europe in regions.csv."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Göttingen"}], how_known: "Göttingen and Bern are both in that region."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S1, locator: "he"}, {source: S2, locator: "a father"}], how_known: "The article uses he. The letters are a father writing to his daughter. Two sources."}
  languages_of_work: {value: [German, Latin], certainty: 0.7, cites: [{source: S2, locator: "Translated from the German"}, {source: S1, locator: "Elementa Physiologiae"}], how_known: "The 1780 book says it is translated from the German. The Elementa title in the article is Latin."}
  occupations: {value: ["physiologist", "physician", "professor", "poet"], certainty: 0.7, cites: [{source: S1, locator: "professor of medicine"}], how_known: "The article: professor of medicine, anatomy, surgery, and botany; a private medical practice in Bern; Die Alpen in 1732."}

contribution:
  primary_domain: medicine
  era_bucket: 18c
  fields: {value: ["physiology", "anatomy", "botany"], certainty: 0.7, cites: [{source: S1, locator: "1757–66"}, {source: S1, locator: "1776–88"}], how_known: "From the Elementa, begun in 1757, through the Bibliotheca, begun in 1776. The coarse band is 18c. He is a scientist under P30: irritability is a result about muscle and nerve."}
  lasting_original_contributions:
    - {value: "Irritability is a property of muscle, and sensibility is a property of nerve", year: 1757, kind: theory, lasting: "The article says that on 567 experiments, 190 of them his own, he showed a slight stimulus to a muscle causes a sharp contraction, and a stimulus to a nerve causes the connected muscle to contract. It says this delineation laid the foundations for modern neurology. The publication year of that result is not in the article. 1757 is the start of the Elementa, and it may be late.", certainty: 0.5, cites: [{source: S1, locator: "567 experiments"}], how_known: "The Britannica article body. The year is the Elementa year, not a dated paper."}
    - {value: "Elementa Physiologiae Corporis Humani", year: 1757, kind: work, lasting: "Eight volumes, 1757-66. The article calls it a landmark in medical history.", certainty: 0.7, cites: [{source: S1, locator: "1757–66"}], how_known: "The article. The volumes were not opened."}
  evidence_of_impact:
    - {value: "The article says the nerve and muscle delineation laid the foundations for modern neurology", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "modern neurology"}], how_known: "The Britannica article body. One encyclopedia."}
  major_works:
    - {value: "Elementa Physiologiae Corporis Humani", year: 1757, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1757–66"}], how_known: "The article. Not opened."}
    - {value: "Letters from Baron Haller to his daughter, on the truths of the Christian religion", year: 1780, kind: book, certainty: 0.7, cites: [{source: S2, locator: "title page"}], how_known: "London, J. Murray and William Creech, 1780, translated from the German. He had died in 1777, so the German original is earlier. That year was not on the pages used for the life."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The Elementa is a lasting original work in physiology, and the article marks the irritability result as the foundation of a later field.", certainty: 0.7, cites: [{source: S1, locator: "landmark"}], how_known: "The article."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Not in the article or in the letters that were read."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household: []
  household_circumstances: {value: UNKNOWN, how_known: "Bern is the birthplace. The household is not described."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "No childhood mathematics was read."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "The adult letters were written in German. A childhood language is not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1757-1776", certainty: 0.5, cites: [{source: S1, locator: "1757–66"}, {source: S1, locator: "1776–88"}], how_known: "From the Elementa to the start of the Bibliotheca. He died in 1777, and the catalog continued to 1788. Certainty 0.5 because the Göttingen experiments may start the span earlier. The letters, a father seeing his end approach, are the late statement and are counted for the span (P20). No change of view between the physiology and the letters was read in his own words."}
  nominal_affiliations:
    - {value: "The letters are addressed to his daughter as his own conviction, and he calls the creed he sets out the Christian creed.", certainty: 0.7, cites: [{source: S2, locator: "This is the Christian creed"}], how_known: "The 1780 letters. No church office is named in the article."}
  self_described_science_religion_relation: {value: "He says God commanded the laws of nature to suspend their operation when Jesus raised the dead, and that those miraculous gifts later ceased.", certainty: 0.7, cites: [{source: S2, locator: "laws of nature"}, {source: S2, locator: "cessation"}], how_known: "The letters. Long s is normalized. Page images were not viewed."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "This is the Christian creed"}, {source: S2, locator: "reward or punish"}], how_known: "He states the Christian creed: Jesus sent from God, the atonement, and a just God who rewards or punishes according to works, which he calls the soul of the Christian religion. Not DEISM: he accepts revelation and miracles (P27). Not CLTHEI as the code: the creed is Christian, not only a personal intervening God. Certainty 0.7 because the text is OCR and CLTHEI is the live alternative.", alternatives: [{value: CLTHEI, note: "If the scored pages are read as a personal governor who works miracles, without the creed doing the work, the code would be CLTHEI. He names the Christian creed.", cites: [{source: S2, locator: "Governor of the world"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "The physiology is not a second metaphysics."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The letters state the Christian creed and call a judging God the soul of that religion."}
    - {code: CLTHEI, reason: "The alternative. Creator, governor, and past miracles are all there."}
    - {code: DEISM, reason: "Against: he accepts revelation, miracles, and the mission of Jesus (P27)."}
    - {code: CLASS_THEISM, reason: "Against as the code: the letters are a creed, not an argument from the works of nature alone."}
    - {code: PANT, reason: "Against: God is the creator of worlds, and an incorporeal governor, not the world."}
  lio_axes:
    A_locus: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "Creator of all things"}, {source: S2, locator: "incorporeal"}], how_known: "OCR, and the alternative is named, so not 1.0. He calls God the Creator of all things, the Governor of the world, and the Lord of all created worlds, and he says an incorporeal being governs the world.", alternatives: [{value: 1, note: "He also says the Author and Creator united himself, in a way that cannot be comprehended, to the human soul of Christ. If that union puts God in the world and not only over it, A is 1.", cites: [{source: S2, locator: "united himself"}]}], rationale: "At the interventionist pole: a person who creates the worlds and governs them, and who is not those worlds. The union with Christ's soul is the reason A 1 stays as the alternative."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "laws of nature"}, {source: S2, locator: "cessation"}], how_known: "Scored on his account of nature (P6). His own sentences, not the physiology inferred under P35. OCR, and the alternative is named, so not 1.0.", alternatives: [{value: 2, note: "He says all motion is derived from God, and that God suspended the laws for the miracles. If that derivation is God's action in the ordinary course, and not one limited exception, B is 2.", cites: [{source: S2, locator: "all motion is derived from him"}]}], rationale: "Leans LIO, on nature: there are laws of nature, and God commanded them to suspend their operation when Jesus was given power to raise the dead. He then says the miraculous gifts ceased once the doctrine was rooted, and that he knows no well-attested case of God giving those talents to anyone in later times. That is a limited, past exception. Not B 4, because the suspension is stated. Not B 2 as the value, because he says the gifts ceased."}
    C_ledger: {value: 0, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "reward or punish"}], how_known: "OCR. He calls this the soul of the Christian religion, in a book he offers as his own conviction.", alternatives: [{value: 1, note: "If the sentence is only his report of the religion's teaching, and not his own ledger, C is 1. He says the persuasion is the soul of the religion he is stating.", cites: [{source: S2, locator: "soul and essence"}]}], rationale: "At the interventionist pole: a just God will reward or punish men according to their works. That is a personal ledger, not an impersonal consequence."}
    D_authority: {value: 1, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "did not originate in the heart of man"}], how_known: "OCR. Working science does not set D (P19). The letters do.", alternatives: [{value: 2, note: "He uses the properties of bodies as a comparison for doctrines we do not comprehend. If that is observation's own domain, beside revelation's, D is 2.", cites: [{source: S2, locator: "nature of motion"}]}], rationale: "Leans interventionist: the ideas he treats as the rule of life did not originate in the heart of man, and no Socrates had perceived them. Jesus's teaching, confirmed by miracles, is the authority for those truths. Observation is the comparison, not a second domain with the final say."}
    E_scope: {value: 2, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "cessation"}, {source: S2, locator: "kings of Israel"}], how_known: "Scored on the world's order (P7). The reward of persons is on C, not here.", alternatives: [{value: 3, note: "If the cessation means one law of nature, with the biblical miracles as a single past exception and no remaining in-group, E is 3.", cites: [{source: S2, locator: "cessation"}]}, {value: 1, note: "If the miracles for Israel and the apostles are favour for a people, even though he says they ceased, E is 1.", cites: [{source: S2, locator: "kings of Israel"}]}], rationale: "Mixed, on the world's order: laws of nature, and miracles he places in Israel's past and in the founding of the doctrine, then a cessation, with no well-attested later gifts to an individual. The in-group exceptions are real and, on his account, finished."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 0 at 0.7, and the alternative 1 is also at most 1. B is 3 at 0.7, but the named alternative 2 is not at least 3. The true branch needs B at least 3 at 0.7 with the condition secure (P4, P30). It is not taken.", note: "The B alternative 2 would leave A at most 1 and B at 2, and that case has no branch."}
  statements:
    - text: "On the other hand, the Philosophers have not regarded him in the character of Father, Judge, and Benefactor; but only of the Creator of all things, and Governor of the world."
      cites: [{source: S2, locator: "Creator of all things"}]
      date: "1780"
      context: "Letters to his daughter, the opening letter, on how theologians and philosophers each take too narrow a view of God. He has just said he writes as a father who sees his end approaching."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "Long s normalized. The English book is 1780, after his death. The German original was not opened. Page images were not viewed."
    - text: "When God commanded the laws of nature to suspend their operation; when he invested Jesus with a power of raising the dead."
      cites: [{source: S2, locator: "laws of nature"}]
      date: "1780"
      context: "A later letter, on doctrines that exceed comprehension, after he has discussed the nature of motion."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "Long s normalized. The clause continues into the pardon of sins. Page images were not viewed."
    - text: "There was then a cessation of these miraculous gifts, as being no longer necessary: and we have no instances, at least such as are well attested, that God, in latter times, hath conferred on any individual these supernatural talents."
      cites: [{source: S2, locator: "cessation"}]
      date: "1780"
      context: "After he has said God displayed absolute power over nature to establish the truths on which eternity depends, and that Jesus and the apostles had that power."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "Long s normalized. Page images were not viewed."
    - text: "The firm persuasion of a future life, of the being of a just God, who will reward or punish men according to their works, is the very soul and essence of the Christian religion."
      cites: [{source: S2, locator: "reward or punish"}]
      date: "1780"
      context: "On teachings he says did not come from human wisdom."
      axes: [C_ledger]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-12
      note: "Long s normalized. Page images were not viewed."
  changes_over_life: []
  coder_notes: "Coder's call: A 0 and B 3, both at 0.7. He would plot dark, on one source, so the dot would be hollow. mid_basin stays below the bar because B 2 is a named alternative. The translator's preface says he had doubts early and that study dispelled them. That preface is not his sentence, and it is not scored. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "The article calls him Swiss. No further label was read."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1757-1776", certainty: 0.5, cites: [{source: S1, locator: "1757–66"}, {source: S1, locator: "1776–88"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 49, certainty: 0.5, cites: [{source: S1, locator: "1708"}, {source: S1, locator: "1757"}], how_known: "1757 minus 1708, no month adjustment (P30). Certainty 0.5 because the year may be earlier."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "The letters are late. No earlier sentence at 3 or 4 was read. The Elementa was not opened."}
  lio_views_relative_to_major_work: {value: "unclear", rationale: "The dated letters are the 1780 English book. He writes them as his end approaches, so they belong to the close of the span or just after it. The German year was not read.", certainty: 0.5, cites: [{source: S2, locator: "end approaching"}], how_known: "The letters and the death year."}
  worldview_during_major_work: {value: "The letters are the late creed: creator, laws of nature with a past suspension, then a cessation of miraculous gifts. No reversal inside the span was read in his own words.", certainty: 0.7, cites: [{source: S2, locator: "laws of nature"}], how_known: "The Elementa was not opened for a different view."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The lasting work is experimental physiology, a set of stimulus results, not a formal system.", certainty: 0.7, cites: [{source: S1, locator: "567 experiments"}], how_known: "The article. Lane B only."}
  form_acquired: {value: UNKNOWN, how_known: "No childhood formal training is dated."}
  circle_present: {value: "no", rationale: "He does not identify God with the world. God creates the worlds and governs them.", certainty: 0.7, cites: [{source: S2, locator: "Creator of all things"}], how_known: "The letters. Lane B only."}
  reading: "Lane B, as belief, not a finding. A creator outside the world, with laws of nature and a past suspension he says has ceased, is the shape of the letters. The B alternative 2 keeps mid_basin below the bar. The fear hypothesis is not applied."
  notes: "The translator's preface is not his sentence."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_other
    detail: "The letters state what he calls the Christian creed, including Jesus sent from God and a just God who rewards or punishes according to works. The pages read do not use the words Reformed or Protestant."
    cites: [{source: S2, locator: "This is the Christian creed"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in Bern or Göttingen in his years."
  practice_gap:
    gap: aligned
    evidence: "The letters are his own late profession of the creed he states. No text in the pages read rejects that creed. The translator's report of early doubts is not his sentence."
    cites: [{source: S2, locator: "This is the Christian creed"}]

institutions:
  - {value: "University of Göttingen", role: "professor of medicine, anatomy, surgery, and botany, 1736-1753", kind: university, years: "1736-1753", certainty: 0.7, cites: [{source: S1, locator: "1736–53"}], how_known: "The article."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 440"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The letters are an archive text layer. Long s is normalized. Page images were not viewed, so no certainty is 1.0 from that book."
    - "The English book is 1780, after his death. The German printing year was not read."
    - "The irritability result has no publication year in the article. 1757 may be late."
  open_questions:
    - "The German printing year of the letters, and whether a sentence there differs from the 1780 English."
    - "A dated paper for the irritability result, if it is before 1757."
    - "Whether he names a church, Reformed or another, in a letter that was not read."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Albrecht von Haller.' Article body, Britannica Editors. https://www.britannica.com/biography/Albrecht-von-Haller"
    url: "https://www.britannica.com/biography/Albrecht-von-Haller"
    accessed: 2026-12-12
    reliability_note: "The article body. The Quick Facts box was not used as a separate source. One encyclopedia, so life facts stay at 0.7."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, institutions]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "Albrecht von Haller"
    citation: "Haller, Albrecht von. Letters from Baron Haller to his daughter, on the truths of the Christian religion. Translated from the German. London: J. Murray and William Creech, 1780. https://archive.org/details/b28748396"
    url: "https://archive.org/details/b28748396"
    accessed: 2026-12-12
    reliability_note: "His letters, in an English translation printed after his death. The text used is the Internet Archive text layer. Page images were not viewed. Long s is normalized in the quotations."
    source_quality: "archive scan (OCR only)"
    used_for: [worldview, religion_conformity, timing]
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

# Albrecht von Haller

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Albrecht von Haller was born in Bern on 16 October 1708 and died there on 12 December 1777 [S1]. The Elementa Physiologiae begins in 1757 [S1]. In letters to his daughter he calls God the creator of all things and the governor of the world, says God commanded the laws of nature to suspend their operation when Jesus raised the dead, and says those miraculous gifts then ceased [S2]. primary_system is CHRIST. A is 0 and B is 3, both at 0.7. He would plot dark. mid_basin stays below the bar. The chart image was not redrawn.

## Life and work

He was professor at Göttingen from 1736 to 1753, then returned to Bern, where he practiced and wrote [S1]. The article calls the irritability result the foundation of later neurology [S1].

## Contribution and impact

The dated landmark is the Elementa, 1757-66 [S1]. The experiments are placed in the Göttingen years, without a paper year, so 1757 may be late. The coarse band is 18c.

## Childhood and education

The pages read do not describe the household or the schooling before the chair.

## Adult working worldview

He writes as a father who sees his end approaching [S2]. God is creator and governor, and also Father, Judge, and Benefactor [S2]. Laws of nature can be suspended for the miracles, and he says the gifts ceased, with no well-attested later case [S2]. A just God who rewards or punishes according to works is, he says, the soul of the Christian religion [S2]. A is 0, with 1 as the alternative because of the union with Christ's soul. B is 3, with 2 as the alternative because he also says all motion is derived from God. Both are at 0.7. The true branch of mid_basin is not taken.

## Heritage (context only)

The article calls him Swiss [S1]. It does not set the code.

## Timing

The span used is 1757 to 1776, at 0.5, because the experiments may start earlier. He was 49 in 1757 if that year holds [S1]. The English letters are 1780. He had died in 1777. The German year was not read.

## Lane B notes (labeled belief model)

The physiology is experimental, not a formal system [S1]. God is not identified with the world [S2]. Not a completed mid-basin case. Belief, not a finding.

## Open questions

The German printing year. A dated irritability paper. A sentence that names his church.

## Research log

- 2026-12-12: Read the Britannica article body and the Internet Archive text layer of the 1780 letters. Did not view the page images. Did not open the Elementa or the German original.
