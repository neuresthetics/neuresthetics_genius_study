---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-12)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-12
  last_updated: 2026-12-26
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Record created. A 1 at 0.7 from the 21 April 1938 letter to Ingarden: God has received him in grace and allowed him to die. B stays below the bar. Would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "B moved from below the bar to 3 at 0.5. Ideas I, section 58, says the material world can be determined as the appearance of a physical nature standing under exact natural laws. He does not say the laws have no exceptions. A stays 1. Would plot faded and hollow. mid_basin stays below the bar because B is at 0.5."}

identity:
  id: husserl-edmund
  display_name: "Edmund Husserl"
  roster:
    canonical_name: "Edmund Husserl"
    rank: 276
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: philosophy
    field_bucket: philosophy
  full_name: {value: "Edmund Husserl", certainty: 0.7, cites: [{source: S1, locator: "life"}], how_known: "Drummond's dictionary. One reference book."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English, plus one German sentence in a journal."}
  aliases: []

basics:
  birth:
    date: {value: "1859-04-08", certainty: 0.7, cites: [{source: S1, locator: "8 April 1859"}], how_known: "The biography in Drummond says 8 April 1859. A chronology line in the same book puts the birth under 1858. The prose date is the one used. He died at 79, which matches 1859."}
    place: {value: "Prossnitz, Moravia", modern_name: "Prostějov, Czechia", polity_then: "Austro-Hungarian Empire", certainty: 0.7, cites: [{source: S1, locator: "Prossnitz"}], how_known: "The biography."}
  death:
    date: {value: "1938-04-27", certainty: 0.7, cites: [{source: S1, locator: "27 April 1938"}], how_known: "The chronology. Age 79."}
    place: {value: UNKNOWN, how_known: "The chronology says he died on 27 April 1938 and does not name the city."}
  first_lasting_contribution_year: {value: 1900, certainty: 0.7, cites: [{source: S1, locator: "1900"}], how_known: "Logical Investigations, first part, 1900. Ideas (1913) is later."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1900"}], how_known: "1900 is in this bucket (P2)."}
  region_of_birth: {value: "Eastern Europe", certainty: 0.7, cites: [{source: S1, locator: "Prossnitz"}], how_known: "Prossnitz is now in Czechia. Czechia is Eastern Europe in the region list."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "Freiburg"}], how_known: "Halle, Göttingen, and Freiburg. Germany is Western Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "The biography. One source."}
  languages_of_work: {value: [German], certainty: 0.7, cites: [{source: S1, locator: "Logische Untersuchungen"}], how_known: "The books named in the chronology are in German."}
  occupations: {value: ["philosopher", "professor"], certainty: 0.7, cites: [{source: S1, locator: "Freiburg"}], how_known: "The chronology."}

contribution:
  primary_domain: philosophy
  era_bucket: 20c_early
  fields: {value: ["phenomenology"], certainty: 0.7, cites: [{source: S1, locator: "1900"}, {source: S1, locator: "1938"}], how_known: "From Logical Investigations in 1900 to his death in 1938. The coarse band is 20c_early."}
  lasting_original_contributions:
    - {value: "Logical Investigations", year: 1900, kind: work, lasting: "The first part appeared in 1900. It is the start of the work he is known for.", certainty: 0.7, cites: [{source: S1, locator: "1900"}], how_known: "The chronology."}
  evidence_of_impact:
    - {value: "A historical dictionary of his philosophy exists, and the 1900 book is the entry point in its chronology.", kind: "scholarly consensus", certainty: 0.7, cites: [{source: S1, locator: "dictionary"}], how_known: "The book used here."}
  major_works:
    - {value: "Logical Investigations", year: 1900, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1900"}], how_known: "The chronology."}
    - {value: "Ideas", year: 1913, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1913"}], how_known: "Ideen, 1913, in the chronology."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Logical Investigations and Ideas are lasting works in philosophy.", certainty: 0.7, cites: [{source: S1, locator: "1900"}], how_known: "The chronology."}

childhood:
  family_religion: {value: "Assimilated Jewish parents. The biography says the father was not a devout Jew and did not integrate the children into the local Jewish community.", certainty: 0.7, cites: [{source: S1, locator: "parents"}], how_known: "Drummond. Childhood does not score the adult axes (P29)."}
  family_religious_practice: {value: UNKNOWN, how_known: "The father is called not devout. A home rite is not described."}
  parents_and_household: []
  household_circumstances: {value: "The father was a clothier in Prossnitz.", certainty: 0.7, cites: [{source: S1, locator: "clothier"}], how_known: "The biography."}
  schooling:
    - {value: "The German gymnasium in Olmütz. Diploma 30 June 1876.", stage: "grammar or secondary school", certainty: 0.7, cites: [{source: S1, locator: "Olmütz"}], how_known: "The chronology."}
    - {value: "Leipzig, Berlin, and Vienna. Doctorate in 1883, in mathematics.", stage: university, certainty: 0.7, cites: [{source: S1, locator: "1883"}], how_known: "The chronology."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.7, cites: [{source: S1, locator: "calculus of variations"}], how_known: "The 1882 dissertation is on the calculus of variations."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated as a school subject."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [German], certainty: 0.5, cites: [{source: S1, locator: "Deutsche Gymnasium"}], how_known: "Inferred from the German gymnasium. Not named as a home language."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1900-1938", certainty: 0.7, cites: [{source: S1, locator: "1900"}, {source: S1, locator: "1938"}], how_known: "From Logical Investigations to his death. The 1938 letter falls inside the span."}
  nominal_affiliations:
    - {value: "Baptized in the Evangelical Church in Vienna on 26 April 1886.", certainty: 0.7, cites: [{source: S1, locator: "26 April 1886"}], how_known: "Drummond. Before the 1900 book."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The letter used here is about his death, not about physical events."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "1886"}, {source: S2, locator: "21 April 1938"}], how_known: "The baptism is evangelical, and the last letter addresses God in the language of grace. The 1968 letter book was not opened. The sentence was read in a journal that quotes it.", alternatives: [{value: CLASS_THEISM, note: "If the letter's God is not the Christian God and the baptism is only an affiliation, the code is classical theism. He does not name Christ in the sentence.", cites: [{source: S2, locator: "Gott"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the pages used."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Evangelical baptism in 1886, and a last letter in the language of grace."}
    - {code: CLASS_THEISM, reason: "The alternative, if the letter names God and not Christ."}
    - {code: JUDA, reason: "Against for the adult years: the biography says he was baptized in 1886. The family is heritage."}
  lio_axes:
    A_locus: {value: 1, basis: written_profession, certainty: 0.7, cites: [{source: S2, locator: "21 April 1938"}], how_known: "One quotation of the letter, so not 1.0. The 1968 book was not opened.", alternatives: [{value: 0, note: "If a God who receives him in grace and allows him to die is a person outside the world, A is 0. The letter does not say outside.", cites: [{source: S2, locator: "Gnaden"}]}], rationale: "Leans to a personal God. He says God has received him and has allowed him to die. He does not say that God is outside the world, and he does not identify God with the world."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S4, locator: "section 58"}], how_known: "Scored on the account of nature (P6). He is not a scientist under P30. Ideas I, section 58, says the material world can be determined as the appearance of a physical nature standing under exact natural laws. He does not say the laws have no exceptions, so not 4. Certainty 0.5 because the sentence sits inside a section that then suspends the question of God, and because the English is a translation read in a web PDF. Alternative BELOW_THRESHOLD if the sentence only reports what the mathematical sciences determine, and is not his account of how events go. Alternative 2 if the unfinished teleology, and the ground that is not a thingly cause, is a live exception in events.", alternatives: [{value: BELOW_THRESHOLD, note: "If 'can be determined' only describes the sciences, B stays below the bar. The same section says natural-scientific explanations according to natural laws do not finish the teleology.", cites: [{source: S4, locator: "section 58"}]}, {value: 2, note: "If the ground asked for after the laws is a live action in events, B is 2. He says that ground does not have the sense of a thingly causal cause.", cites: [{source: S4, locator: "thingly causal cause"}]}], rationale: "Leans LIO, on nature: physical nature stands under exact natural laws. The later question of a ground is not stated as a break in those laws. Not B 4, because he does not rule exceptions out."}
    C_ledger: {value: UNKNOWN, how_known: "Grace at death is not a stated judgment of persons."}
    D_authority: {value: UNKNOWN, how_known: "The letter does not say what settles a question."}
    E_scope: {value: UNKNOWN, how_known: "No statement that the rules differ for a group (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 1 at 0.7. B is 3 at 0.5. The true branch needs both at 0.7 (P4).", note: "He would plot faded and hollow. If B later reaches 0.7, the true branch would be available, because A is 1 and the alternative 0 is also at most 1."}
  statements:
    - text: "Gott hat mich in Gnaden aufgenommen. Er hat mich erlaubt, zu sterben."
      cites: [{source: S2, locator: "p. LXXXVIII of the 1968 Ingarden letters, as quoted"}]
      date: "1938-04-21"
      context: "Letter to Roman Ingarden, 21 April 1938, six days before his death. Read as quoted in Ghigi's article. The 1968 book was not opened."
      axes: [A_locus]
      kind: "published letter"
      verified_against: "secondary quotation"
      verified_on: 2026-12-12
      note: "The German is the sentence in the article. In English: God has received me in grace. He has allowed me to die. A 1906 note that says 'O God' and asks for divine assistance was seen in another paper and was not used. A blog's English of the 1919 Metzger letter was not used."
    - text: "At the same time, as far as its material substratum is concerned, this very world can be determined as the “appearance” of a physical nature, standing under exact natural laws, in the theoretical thinking of the mathematical natural sciences."
      cites: [{source: S4, locator: "section 58"}]
      date: "1913"
      context: "Ideas, First Book, section 58, after he has said the reduced world constitutes itself as a correlate of consciousness. He is describing how that world can be determined, before he asks for a ground that is not a thingly cause."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read in Dahlstrom's English of the 1913 text, in a web PDF. The German was not compared. The curly quotes are the PDF's."
  changes_over_life:
    - {value: "Baptized in the Evangelical Church on 26 April 1886, before Logical Investigations.", certainty: 0.7, cites: [{source: S1, locator: "1886"}], how_known: "Drummond."}
  coder_notes: "Coder's call: A is 1, not 0, because the letter does not say God is outside the world. Coder's call: B 3 at 0.5 from Ideas I, section 58. The exact-laws sentence is his account of physical nature, and the suspension of God in the same section is why the certainty stays at 0.5. He would plot faded and hollow. The 1968 letter book was not opened. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Assimilated Jewish parents in Prossnitz.", certainty: 0.7, cites: [{source: S1, locator: "Jewish"}], how_known: "Drummond."}
  religious_heritage_by_birth: {value: "A Jewish family. The biography says the father was not devout.", certainty: 0.7, cites: [{source: S1, locator: "not a devout Jew"}], how_known: "Drummond."}
  baptism_or_initiation: {value: "Baptized in the Evangelical Church in Vienna on 26 April 1886.", certainty: 0.7, cites: [{source: S1, locator: "26 April 1886"}], how_known: "Drummond."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not described."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1900-1938", certainty: 0.7, cites: [{source: S1, locator: "1900"}, {source: S1, locator: "1938"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 41, certainty: 0.7, cites: [{source: S1, locator: "1859"}, {source: S1, locator: "1900"}], how_known: "1900 minus 1859, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: "Ideas, First Book, section 58: physical nature standing under exact natural laws.", year: 1913, certainty: 0.5, cites: [{source: S4, locator: "1913"}], how_known: "The translator's note dates the original publication to 1913. Logical Investigations was not opened for an earlier sentence. Earlier works not read."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1913 is inside the span that starts in 1900.", certainty: 0.5, cites: [{source: S4, locator: "1913"}], how_known: "The publication year. Earlier works not read."}
  worldview_during_major_work: {value: "Ideas I is 1913, and the letter is dated 21 April 1938, both inside the span.", certainty: 0.7, cites: [{source: S4, locator: "1913"}, {source: S2, locator: "21 April 1938"}], how_known: "The translation note and the article."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The lasting work is a logic and a phenomenology, an ordered account, not a formal geometric system.", certainty: 0.7, cites: [{source: S1, locator: "1900"}], how_known: "The chronology. Lane B only."}
  form_acquired: {value: "adulthood, before major work", certainty: 0.7, cites: [{source: S1, locator: "1883"}], how_known: "The mathematics doctorate is 1883, before 1900. Lane B only."}
  circle_present: {value: "no", rationale: "The letter addresses a God who receives him. It does not identify God with the world.", certainty: 0.7, cites: [{source: S2, locator: "Gott"}], how_known: "The letter. Lane B only."}
  reading: "Lane B, as belief, not a finding. A personal God at death is not the labeled circle. The fear hypothesis is not applied."
  notes: "The letter is Lane A. This block does not change it."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_protestant
    detail: "Baptized in the Evangelical Church in Vienna on 26 April 1886. The 1938 letter addresses God in the language of grace."
    cites: [{source: S1, locator: "26 April 1886"}]
  conformity_pressure:
    level: unknown
    evidence: "Drummond records the Nazi bar on his teaching after 1933. That is a racial bar on a man of Jewish ancestry, not a sanction for leaving the church. It was not coded as pressure for religious dissent."
  practice_gap:
    gap: aligned
    evidence: "The baptism is the affiliation, and the last letter addresses God in the language of that faith. No contrary document from the adult years was read."
    cites: [{source: S2, locator: "21 April 1938"}]

institutions:
  - {value: "University of Freiburg", role: "professor from 1916", kind: university, certainty: 0.7, cites: [{source: S1, locator: "1916"}], how_known: "The chronology. He moved to Freiburg on 1 April 1916."}
collaborators:
  - {value: "Franz Brentano, his teacher in Vienna", relation: teacher, certainty: 0.7, cites: [{source: S1, locator: "Brentano"}], how_known: "The biography."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S3, locator: "roster.csv rank 276"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The 1968 Ingarden letter book was not opened. The German sentence was read as quoted in a journal."
    - "Life dates are from one dictionary, read in a web copy of the book."
    - "Ideas I, section 58, was read in Dahlstrom's English, in a web PDF. The German was not compared."
  open_questions:
    - "The German of Ideas I, section 58, if opened, would confirm the exact-laws sentence."
    - "The 1968 book, if opened, would confirm the letter page."
    - "Logical Investigations, if opened, might date an earlier sentence on events."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Drummond, John J."
    citation: "Drummond, John J. Historical Dictionary of Husserl's Philosophy. 2nd ed. Lanham: Rowman and Littlefield, 2022. Life, chronology, and the 26 April 1886 baptism. Read in a web copy."
    url: "https://www.asau.ru/files/pdf/3183138.pdf"
    accessed: 2026-12-12
    reliability_note: "A signed reference book. One source for the life facts, so those stay at 0.7. The web copy is not the print book. A chronology line lists the birth under 1858. The biography says 8 April 1859, and the death at 79 matches 1859."
    source_quality: "unofficial web copy"
    used_for: [identity, basics, contribution, childhood, heritage, institutions, collaborators]
  - id: S2
    type: secondary
    kind: "journal article"
    author: "Ghigi, Nicoletta"
    citation: "Ghigi, Nicoletta. \"Fede e religione in Edmund Husserl.\" The article quotes the letter to Roman Ingarden of 21 April 1938 from Husserl, Briefe an Roman Ingarden (The Hague: Nijhoff, 1968), p. LXXXVIII."
    url: "https://ese-journals.unisalento.it/index.php/segnicompr/article/download/29110/23878"
    accessed: 2026-12-12
    reliability_note: "A journal quoting the German of the letter, with the 1968 page. The letter book was not opened, so the axis stays at 0.7."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview, religion_conformity]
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
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "Edmund Husserl"
    year: 1913
    citation: "Husserl, Edmund. Ideas for a Pure Phenomenology and Phenomenological Philosophy. First Book. Translated by Daniel O. Dahlstrom. Indianapolis: Hackett, 2014. Section 58, 'The transcendence of God suspended.' Original: Ideen zu einer reinen Phänomenologie, Erstes Buch. Tübingen: Niemeyer, 1913. Web PDF. https://attachments.are.na/4500418/1714f887abed7c84ccc795cab21c73c9.pdf"
    url: "https://attachments.are.na/4500418/1714f887abed7c84ccc795cab21c73c9.pdf"
    accessed: 2026-12-26
    reliability_note: "Dahlstrom's translation of the 1913 text, read in a web PDF. The German was not compared. Used for B."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
---

# Edmund Husserl

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Edmund Husserl was born in Prossnitz on 8 April 1859 and died on 27 April 1938 [S1]. *Logical Investigations* appeared in 1900 [S1]. On 21 April 1938 he wrote to Roman Ingarden that God had received him in grace and had allowed him to die [S2]. In Ideas I, section 58, he says the material world can be determined as the appearance of a physical nature standing under exact natural laws [S4]. primary_system is CHRIST. A is 1 at 0.7. B is 3 at 0.5. He would plot faded and hollow. The chart image was not redrawn.

## Life and work

Vienna, Berlin, Halle, Göttingen, and Freiburg [S1]. Baptized in the Evangelical Church in Vienna on 26 April 1886 [S1].

## Contribution and impact

The span used is 1900 to 1938. The coarse band is 20c_early [S1].

## Childhood and education

Assimilated Jewish parents, and a father the biography calls not devout [S1]. That does not score the adult axes.

## Adult working worldview

The last letter addresses a God who receives him and allows him to die [S2]. A is 1, because the letter does not say that God is outside the world. Ideas I says physical nature stands under exact natural laws [S4]. B is 3 at 0.5. mid_basin stays below the bar because B is at 0.5. He would plot faded and hollow.

## Heritage (context only)

The Jewish family and the 1886 baptism are the heritage and the change [S1]. Nothing further was read.

## Timing

He was 41 in 1900 [S1]. The exact-laws sentence is 1913, inside the span [S4]. Earlier works were not read for an earlier sentence.

## Lane B notes (labeled belief model)

The lasting work is a logic [S1]. The letter does not identify God with the world [S2]. Belief, not a finding.

## Open questions

The German of Ideas I, section 58. The 1968 letter book was not opened.

## Research log

- 2026-12-12: Read Drummond's dictionary in a web copy for the life, the 1886 baptism, and the 1900 book. Read Ghigi's article for the German of the 21 April 1938 letter. The 1968 book was not opened. A 1906 note and a blog's English of the 1919 Metzger letter were not used.
- 2026-12-26: Read Ideas I, section 58, in Dahlstrom's English, in a web PDF. B moved to 3 at 0.5. The German was not compared. Logical Investigations was not opened.
