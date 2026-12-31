---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 1
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read Godlee's printing of the 24 January 1855 letter to his father. Lister says success depends on himself, under the blessing of Almighty God in Christ Jesus. That is one private letter. A stays below the bar. B stays 3 at 0.5. Would not plot. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Cartwright's Britannica Kids article and Godlee's Lord Lister. The published sentence denies an antagonism between the Religion of Jesus Christ and any fact scientifically established. A stays below the bar: the sentence does not place God. B 3 at 0.5 from the antiseptic work (P35). Would not plot. Draft, not reviewed."}

identity:
  id: lister-joseph
  display_name: "Joseph Lister"
  roster:
    canonical_name: "Joseph Lister"
    rank: 912
    F: 1
    models: [DeepSeek]
    band: "single-source (1)"
    status: core
    field: medicine
    field_bucket: medicine
  full_name: {value: "Joseph Lister, Baron Lister of Lyme Regis", certainty: 0.7, cites: [{source: S1, locator: "Baron Lister of Lyme Regis"}], how_known: "Cartwright's article. One source for the peerage name."}
  native_name: {value: UNKNOWN, how_known: "The pages read are English."}
  aliases:
    - {name: "Sir Joseph Lister", kind: other}
    - {name: "Lord Lister", kind: other}

basics:
  birth:
    date: {value: "1827-04-05", certainty: 1.0, cites: [{source: S1, locator: "April 5, 1827"}, {source: S2, locator: "5th of April, 1827"}], how_known: "Cartwright and Godlee agree. Godlee was read as an Internet Archive OCR."}
    place: {value: "Upton, Essex, England", modern_name: "Upton, Essex, England", polity_then: "United Kingdom", certainty: 1.0, cites: [{source: S1, locator: "Upton, Essex"}, {source: S2, locator: "Upton House"}], how_known: "Both sources. Godlee places the birth at Upton House."}
  death:
    date: {value: "1912-02-10", certainty: 1.0, cites: [{source: S1, locator: "February 10, 1912"}, {source: S2, locator: "Feb. 10. 1912"}], how_known: "Cartwright and the coffin inscription as Godlee prints it."}
    place: {value: "Walmer, Kent", modern_name: "Walmer, Kent, England", polity_then: "United Kingdom", certainty: 0.7, cites: [{source: S1, locator: "Walmer, Kent"}], how_known: "Cartwright. Godlee's coffin line gives the day and not the place. One source for the place."}
  first_lasting_contribution_year: {value: 1867, certainty: 0.7, cites: [{source: S1, locator: "March 1867"}], how_known: "The Lancet series of March 1867 is the public statement of the antiseptic method. The first use on 12 August 1865 was not the printed notice. P30 dates the contribution by the public statement."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S1, locator: "1867"}], how_known: "1867 falls in this bucket (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 1.0, cites: [{source: S1, locator: "England"}, {source: S2, locator: "Essex"}], how_known: "England is in the United Kingdom, which is Northern Europe in the region list."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "Glasgow"}, {source: S1, locator: "King's College"}], how_known: "Glasgow, Edinburgh, and London. The United Kingdom is Northern Europe."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "he"}], how_known: "Cartwright uses he. One source."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "The Lancet"}, {source: S3, locator: "the letter"}], how_known: "The Lancet papers and the letter printed by Tabrum are English."}
  occupations: {value: ["surgeon", "professor"], certainty: 0.7, cites: [{source: S1, locator: "surgeon"}], how_known: "Cartwright."}

contribution:
  primary_domain: medicine
  era_bucket: 19c
  fields: {value: ["surgery", "antisepsis"], certainty: 0.7, cites: [{source: S1, locator: "1867"}, {source: S1, locator: "1893"}], how_known: "From the 1867 papers to retirement from practice in 1893. Most of that span is in the nineteenth century, so the coarse band is 19c."}
  lasting_original_contributions:
    - {value: "The antiseptic method in surgery, published in The Lancet in 1867", year: 1867, kind: work, lasting: "Cartwright says the principle that bacteria must not enter an operation wound remains the basis of surgery. The carbolic method itself is no longer the one used.", certainty: 0.7, cites: [{source: S1, locator: "March 1867"}], how_known: "Cartwright. The Lancet papers were not opened for a God sentence."}
    - {value: "Wiring of a fractured patella under antiseptic conditions, 26 October 1877", year: 1877, kind: work, lasting: "Cartwright says the success of that operation forced surgical opinion to accept the method.", certainty: 0.7, cites: [{source: S1, locator: "October 26, 1877"}], how_known: "Cartwright."}
  evidence_of_impact:
    - {value: "Baronet in 1883, Baron Lister of Lyme Regis in 1897, and one of the original members of the Order of Merit in 1902.", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Order of Merit"}], how_known: "Cartwright."}
  major_works:
    - {value: "On a New Method of Treating Compound Fracture, Abscess, etc., The Lancet, 1867", year: 1867, kind: other, certainty: 0.7, cites: [{source: S1, locator: "1867"}], how_known: "Cartwright dates the series to March 1867. The papers were not opened."}
    - {value: "The Collected Papers of Joseph, Baron Lister", year: 1909, kind: book, certainty: 0.7, cites: [{source: S1, locator: "1909"}], how_known: "Cartwright. Not opened for a God sentence."}
  honours:
    - {value: "Baron Lister of Lyme Regis", year: 1897, certainty: 0.7, cites: [{source: S1, locator: "1897"}], how_known: "Cartwright."}
  definition_fit: {value: "clearly meets", rationale: "The antiseptic principle is a lasting original contribution to surgery.", certainty: 0.7, cites: [{source: S1, locator: "basis of surgery"}], how_known: "Cartwright."}

childhood:
  family_religion: {value: "Society of Friends. Both parents were Quakers.", certainty: 0.7, cites: [{source: S1, locator: "Society of Friends"}], how_known: "Cartwright. Childhood, not the adult code."}
  family_religious_practice: {value: UNKNOWN, how_known: "The Quaker membership is stated. A household practice beyond that was not."}
  parents_and_household:
    - {value: "Father, Joseph Jackson Lister, a wine merchant and microscopist, elected a fellow of the Royal Society for the work that led to the achromatic microscope.", name: "Joseph Jackson Lister", role: father, certainty: 0.7, cites: [{source: S1, locator: "Joseph Jackson Lister"}], how_known: "Cartwright."}
    - {value: "Mother, Isabella Harris.", name: "Isabella Harris", role: mother, certainty: 0.7, cites: [{source: S1, locator: "Isabella Harris"}], how_known: "Cartwright. One source."}
  household_circumstances: {value: "The family lived at Upton House. Both parents took part in his education, and his father taught him natural history and the microscope.", certainty: 0.7, cites: [{source: S1, locator: "Upton"}, {source: S2, locator: "Upton House"}], how_known: "Cartwright and Godlee."}
  schooling:
    - {value: "Two Quaker schools, with more natural history and science than other schools of the time.", stage: "grammar or secondary school", run_by: "religious body", certainty: 0.7, cites: [{source: S1, locator: "two Quaker institutions"}], how_known: "Cartwright. The schools are not named in the article."}
    - {value: "Arts course at University College, London, then the faculty of medical science from October 1848. Bachelor of medicine with honours in 1852.", stage: university, years: "1848-1852", certainty: 0.7, cites: [{source: S1, locator: "1852"}], how_known: "Cartwright."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure:
    - {value: "Natural history and the microscope, taught by his father, and comparative anatomy before he was 16.", certainty: 0.7, cites: [{source: S1, locator: "before his 16th birthday"}], how_known: "Cartwright."}
  key_early_reading: []
  childhood_mentors:
    - {value: "His father, Joseph Jackson Lister, who taught him natural history and the use of the microscope.", certainty: 0.7, cites: [{source: S1, locator: "his father instructing him"}], how_known: "Cartwright."}
  languages_in_childhood: {value: [English], certainty: 0.5, cites: [{source: S1, locator: "England"}], how_known: "Inferred from the birth place and the English schooling. Not named."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1867-1893", certainty: 0.7, cites: [{source: S1, locator: "1867"}, {source: S1, locator: "1893"}], how_known: "From the Lancet papers to retirement from surgical practice. He died in 1912, so the span does not pass his death. The Collected Papers of 1909 are a gathering of earlier papers, not a new lasting result."}
  nominal_affiliations:
    - {value: "Joined the Scottish Episcopal Church at his marriage in 1856. Cartwright says he was a deeply religious man.", certainty: 0.7, cites: [{source: S1, locator: "Scottish Episcopal Church"}], how_known: "Cartwright. Membership is not the code."}
  self_described_science_religion_relation: {value: "He says there is no antagonism between the Religion of Jesus Christ and any fact scientifically established.", certainty: 0.7, cites: [{source: S3, locator: "no antagonism"}, {source: S2, locator: "no antagonism"}], how_known: "The letter as printed by Tabrum in 1910, and as Godlee prints it. Godlee says Lister did not consent to publication until 1909. The two printings agree on this sentence."}
  primary_system: {value: CHRIST, basis: written_profession, certainty: 0.5, cites: [{source: S3, locator: "Religion of Jesus Christ"}], how_known: "The letter names the Religion of Jesus Christ and refuses an antagonism with scientific fact. It does not confess a creed in further words. Certainty 0.5 because the sentence is one short reply and the fuller letters Godlee says he treasured were not opened.", alternatives: [{value: BELOW_THRESHOLD, note: "If naming the Religion of Jesus Christ is only the question's terms, and not his confession, the code stays below the bar.", cites: [{source: S3, locator: "in my opinion"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "The letter names the Religion of Jesus Christ. The Episcopal church is the adult membership. The sentence is short, so the code stays at 0.5."}
    - {code: CLTHEI, reason: "Against: no sentence read says that petition or miracles are how events go."}
    - {code: CLASS_THEISM, reason: "Against: he does not argue to God from the world by reason in the sentence read."}
    - {code: DEISM, reason: "Against: nothing read rejects revelation."}
  lio_axes:
    A_locus: {value: BELOW_THRESHOLD, how_known: "The 1910 letter names the Religion of Jesus Christ and does not say where God is. The 24 January 1855 letter to his father says success depends on himself, under the blessing of Almighty God in Christ Jesus. That would lean toward a God whose blessing stands over the work. It is one private letter, printed by Godlee. A single private letter stays below the bar unless a second document agrees or a scholar backs the reading. Godlee's own estimate, and the house-surgeon's letter, are not Lister's words. Cartwright's line that he believed himself directed by God is the biographer's.", note: "The 1855 blessing sentence is quoted. It does not clear the private-letter bar.", alternatives: [{value: 1, note: "If the 1855 letter is enough, or if the 1910 letter is read as agreeing with it, A is 1. One private letter is not enough, and the 1910 letter does not place God.", cites: [{source: S2, locator: "Almighty God in Christ Jesus"}]}]}
    B_cause: {value: 3, basis: inference_from_work, certainty: 0.5, cites: [{source: S1, locator: "microorganisms"}], how_known: "Scored on his account of nature (P6). He is a scientist (P30): the lasting contribution is a result about wound infection by microorganisms. No sentence of his was read that says the order of nature has no exceptions or names one exception. P35: the work is B 3 at 0.5, with 4 as the alternative, never 4.", alternatives: [{value: 4, note: "If the germ account is read as an exceptionless account of those infections, B is 4. The article does not say that, and the papers were not opened.", cites: [{source: S1, locator: "Pasteur"}]}], rationale: "Leans LIO, from the work alone: wound infection is treated as a natural process that an antiseptic barrier can interrupt. Not a statement, so not B 4."}
    C_ledger: {value: UNKNOWN, how_known: "Nothing read in his own words on reward or punishment of persons. Godlee's report of faith in a personal immortality is the biographer's."}
    D_authority: {value: 2, basis: written_profession, certainty: 0.5, cites: [{source: S3, locator: "scientifically established"}], how_known: "One short letter. A scientific fact is not to be set against the religion, and the religion is not said to overrule the fact. Neither is given the last word over the other.", alternatives: [{value: 3, note: "If the sentence means science decides every question of fact and religion keeps no domain, D is 3. He keeps the religion beside the fact.", cites: [{source: S3, locator: "Religion of Jesus Christ"}]}], rationale: "D 2: the religion and the established fact are both kept, and neither is said to cancel the other."}
    E_scope: {value: BELOW_THRESHOLD, how_known: "Not scored from working science alone (P19). The antiseptic work is one medical system. He does not state that the same rules cover every kind of being. Scored on the world's order (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is below the bar. The test cannot come out true or false (P4).", note: "A is the axis under the bar. He would not plot."}
  statements:
    - text: "I have no hesitation in saying that in my opinion there is no antagonism between the Religion of Jesus Christ and any fact scientifically established."
      cites: [{source: S3, locator: "p. 11"}, {source: S2, locator: "no antagonism"}]
      date: "1910"
      context: "His reply to Arthur H. Tabrum, printed in Religious Beliefs of Scientists (1910). Godlee prints the same sentence and says Lister did not consent to publication until 1909. The inquiry itself was not opened."
      axes: [D_authority, A_locus]
      kind: "published letter"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-26
      note: "Read in the Internet Archive OCR of Tabrum and in the OCR of Godlee. The page images were not viewed. The popular sentence 'I am a believer in the fundamental doctrines of Christianity' was not in either OCR and was not used."
    - text: "It is true it must depend entirely on myself (under the blessing, if I may humbly say so, of Almighty God in Christ Jesus) whether I succeed or not"
      cites: [{source: S2, locator: "Royal Infirmary, 24 January 1855"}]
      date: "1855-01-24"
      context: "Letter to his father, printed by Godlee. The heading dates it from the Royal Infirmary, 24 January 1855, in the Quaker form 1st month."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-12-31
      note: "Godlee's OCR. The page image was not viewed. One private letter. A stays below the bar."
  changes_over_life:
    - {value: "Raised a Quaker. He joined the Scottish Episcopal Church at his marriage in 1856.", year: 1856, certainty: 0.7, cites: [{source: S1, locator: "1856"}], how_known: "Cartwright. The marriage is before the 1867 papers. The working code follows the later membership only as affiliation. The letter is the sentence used."}
  coder_notes: "Coder's call: A stays below the bar. Naming the Religion of Jesus Christ is not a locus. Coder's call: CHRIST at 0.5, not higher, because the sentence is short. Coder's call: B 3 at 0.5 from the work, not from a sentence. He would not plot. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: UNKNOWN, how_known: "Not stated beyond the English birth."}
  religious_heritage_by_birth: {value: "Quaker. Both parents were members of the Society of Friends.", certainty: 0.7, cites: [{source: S1, locator: "Society of Friends"}], how_known: "Cartwright. Context only."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "The Quaker schools are named. A catechism text is not."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1867-1893", certainty: 0.7, cites: [{source: S1, locator: "1867 and 1893"}], how_known: "See working_years."}
  age_at_first_lasting_contribution: {value: 40, certainty: 1.0, cites: [{source: S1, locator: "1827 and 1867"}], how_known: "1867 minus 1827, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B is an inference from the work, which is not an LIO-type view. No statement was scored at 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "The scored B is an inference. A is below the bar.", certainty: 0.7, cites: [{source: S1, locator: "1867"}, {source: S3, locator: "the letter"}], how_known: "The pages read."}
  worldview_during_major_work: {value: "The letter was published in 1910, after the span. No change of view is documented between 1893 and 1910, so it counts for the span (P31), at the certainty already used.", certainty: 0.5, cites: [{source: S3, locator: "1910"}], how_known: "Earlier letters not opened."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "The antiseptic work is an experimental result about infection, not a formal system of definition and consequence.", certainty: 0.7, cites: [{source: S1, locator: "experiments"}], how_known: "Cartwright. Lane B only."}
  form_acquired: {value: "through the profession", certainty: 0.7, cites: [{source: S1, locator: "microscope"}], how_known: "The microscope training begins at home and continues in medicine. Lane B only."}
  circle_present: {value: "no", rationale: "The letter keeps the Religion of Jesus Christ beside scientific fact. It does not identify God with the world.", certainty: 0.5, cites: [{source: S3, locator: "Religion of Jesus Christ"}], how_known: "The letter. Lane B only."}
  reading: "Lane B, as belief, not a finding. A religion kept beside scientific fact, with the locus unscored, is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The letter is Lane A. This block does not change it."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_protestant
    detail: "Cartwright says he joined the Scottish Episcopal Church. The letter names the Religion of Jesus Christ."
    cites: [{source: S1, locator: "Scottish Episcopal Church"}, {source: S3, locator: "Religion of Jesus Christ"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a sanction for religious dissent in his working years. The Quaker bar on the older universities is a childhood schooling fact, not a sanction in the working years."
  practice_gap:
    gap: aligned
    evidence: "The letter endorses the Religion of Jesus Christ beside scientific fact. No document read contradicts a core public claim of that affiliation."
    cites: [{source: S3, locator: "no antagonism"}]

institutions:
  - {value: "University College, London", role: "student, then house surgeon", kind: university, years: "to 1852", certainty: 0.7, cites: [{source: S1, locator: "University College"}], how_known: "Cartwright."}
  - {value: "Glasgow Royal Infirmary", role: "surgeon from August 1861", kind: other, years: "from 1861", certainty: 0.7, cites: [{source: S1, locator: "1861"}], how_known: "Cartwright."}
  - {value: "University of Edinburgh", role: "Professor of Clinical Surgery from 1869", kind: university, years: "from 1869", certainty: 0.7, cites: [{source: S1, locator: "1869"}], how_known: "Cartwright."}
  - {value: "King's College, London", role: "chair of Clinical Surgery from 1877", kind: university, years: "from 1877", certainty: 0.7, cites: [{source: S1, locator: "1877"}], how_known: "Cartwright."}
collaborators: []

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 912"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The letter was read in two Internet Archive OCRs. Page images were not viewed."
    - "The sentence 'I am a believer in the fundamental doctrines of Christianity' is widely repeated and was not found in Tabrum or Godlee. It was not used."
    - "Godlee prints the 1855 letter. It is one private letter, so A stays below the bar."
    - "The Heavenly Father sentence quoted in a 1918 review was not found in the Godlee OCR and was not used."
    - "The Lancet papers of 1867 were not opened."
  open_questions:
    - "A second letter that places God, agreeing with the 1855 blessing sentence, could score A."
    - "Open the 1867 Lancet papers for a sentence on how wound infection runs."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Frederick F. Cartwright"
    citation: "Cartwright, Frederick F. 'Joseph Lister.' Encyclopaedia Britannica, Scholars edition on Britannica Kids. Born 5 April 1827, Upton. Died 10 February 1912, Walmer. Antiseptic papers, March 1867. https://kids.britannica.com/scholars/article/Joseph-Lister/48498"
    url: "https://kids.britannica.com/scholars/article/Joseph-Lister/48498"
    accessed: 2026-12-26
    reliability_note: "A signed Britannica article. Used for the life and the work. The closing line that he believed himself directed by God is the biographer's and was not used as his sentence."
    source_quality: "reference entry"
    used_for: [identity, basics, childhood, contribution, heritage, timing, institutions, religion_conformity]
  - id: S2
    type: secondary
    kind: "scholarly book"
    author: "Rickman John Godlee"
    year: 1917
    citation: "Godlee, Rickman John. Lord Lister. London: Macmillan, 1917. Birth at Upton House on 5 April 1827; coffin inscription, died 10 February 1912; the Tabrum sentence. Read as the Internet Archive OCR. https://archive.org/stream/lordlister00godlgoog/lordlister00godlgoog_djvu.txt"
    url: "https://archive.org/stream/lordlister00godlgoog/lordlister00godlgoog_djvu.txt"
    accessed: 2026-12-26
    reliability_note: "The nephew's biography. Archive OCR. Used for the birth, the death day, and to confirm the letter sentence. Godlee's own estimate of Lister's faith was not used as Lister's words."
    source_quality: "archive scan (OCR only)"
    used_for: [basics, worldview]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Joseph Lister"
    year: 1910
    citation: "Lister, Joseph. Letter to Arthur H. Tabrum. In Tabrum, Religious Beliefs of Scientists. London: Hunter and Longhurst, 1910, p. 11. Read as the Internet Archive OCR. https://archive.org/stream/religiousbeliefs00tabrrich/religiousbeliefs00tabrrich_djvu.txt"
    url: "https://archive.org/stream/religiousbeliefs00tabrrich/religiousbeliefs00tabrrich_djvu.txt"
    accessed: 2026-12-26
    reliability_note: "The letter as Tabrum printed it, with consent. Archive OCR. Godlee prints the same sentence."
    source_quality: "archive scan (OCR only)"
    used_for: [worldview, religion_conformity]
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

# Joseph Lister

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Joseph Lister was born on 5 April 1827 at Upton, Essex, and died on 10 February 1912 [S1] [S2]. The antiseptic papers are March 1867 [S1]. In a letter printed in 1910 he says there is no antagonism between the Religion of Jesus Christ and any fact scientifically established [S3]. CHRIST stays at 0.5. A stays below the bar. B 3 at 0.5 from the work. He would not plot. The chart image was not redrawn.

## Life and work

Quaker schooling, University College, Edinburgh, Glasgow, and King's College [S1]. He joined the Scottish Episcopal Church at his marriage [S1].

## Contribution and impact

The span used is 1867 to 1893. The coarse band is 19c. Cartwright treats the antiseptic principle as still the basis of surgery [S1].

## Childhood and education

Both parents were Quakers. His father taught him the microscope [S1]. He decided on surgery before he was 16 [S1].

## Adult working worldview

The letter keeps the Religion of Jesus Christ and an established scientific fact from being antagonists [S3]. It does not say where God is. In 1855 he tells his father that success depends on himself, under the blessing of Almighty God in Christ Jesus [S2]. That is one private letter. A stays below the bar. The antiseptic work supports B 3 at 0.5, not a statement. He would not plot.

## Heritage (context only)

Quaker parents [S1]. That does not set the adult code.

## Timing

He was 40 in 1867 [S1]. No statement was scored at 3 or 4.

## Lane B notes (labeled belief model)

The work is experimental surgery [S1]. The letter does not identify God with the world [S3]. Belief, not a finding.

## Open questions

The fuller letters Godlee mentions. The 1867 Lancet papers.

## Research log

- 2026-12-26: Read Cartwright's Britannica Kids article, the Internet Archive OCR of Godlee's Lord Lister, and the OCR of Tabrum's Religious Beliefs of Scientists. The popular "fundamental doctrines" sentence was not in those pages and was not used. The Lancet papers were not opened.
- 2026-12-31: Re-read the Godlee OCR. The 24 January 1855 letter says success depends on himself, under the blessing of Almighty God in Christ Jesus. One private letter. A stays below the bar. The Heavenly Father sentence in the 1918 review was not found in that OCR. The chart image was not redrawn.
