---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 4
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, stage 3 batch AA4)"
  model_used: "Grok Bot executor agent; web search plus direct reads of the cited pages"
  collected_on: 2026-10-19
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the Repubblica PDF of the 13 March 2007 Odifreddi interview. Asked whether he is religious, Nash says he changed his mind several times while mentally disturbed, that thinking too much about religion risks going mad, and that the religions are logically incompatible so they cannot all be true. The interview is post-span. It does not deny God. Working-years A stays UNKNOWN. Scores unchanged. Would not plot."}
    - {date: 2026-12-07, by: "Grok Bot", summary: "Schema 1.4: contribution.primary_domain, contribution.era_bucket, and religion_conformity filled from the unmerged drafts (#6, #7, #8). Lane A labels only. LIO scores unchanged."}
    - {date: 2026-10-24, by: "Grok Bot", summary: "Deepen pass D1 (queue #181, F 3, rank 192). Hunt: in-span first-person God/nature statements; keep silence if none; mental-health/delusion material not worldview unless clear lasting endorsement in public record during working span. Checked: Nobel autobiography re-read (Zarathustra/cosmos = rationality vs madness, not belief; post-span 1995); PBS American Experience interview (delusional 'divine revelation' / messenger of Allah recounted as past madness — not lasting belief; illness from 1959, after span 1950–1952); Wikipedia EN dual bio (baptized Episcopal; Nasar paraphrase 'announced that he was an atheist' / balked at Catholic wedding — reported speech, not own published profession; not scored); MacTutor bio. No first-person in-span God or nature-order line found (P19 silence). primary_system / A / B stay UNKNOWN; mid UNKNOWN; not plotted. Dual bio P50; P47 source_quality; schooling stages; early_mathematics + reading from S2. Chart-moving NO. No fallacy_catalog. No figures/. Draft, not reviewed."}
    - {date: 2026-10-19, by: "Grok Bot", summary: "AA4 audit fix (v8's call on the auditor's advice): Real Algebraic Manifolds (1952, 'seminal', S1) added as lasting; span 1950–1952; the January 1950 PNAS note mentioned (start year unchanged)."}
    - {date: 2026-10-19, by: "Grok Bot", summary: "Record created (stage 3 batch AA4, order P32: F 3, rank 192). Sources: Britannica (scholars edition, read in full) and his Nobel autobiography (Les Prix Nobel 1994, read in full). Lasting work: the Nash bargaining solution ('The Bargaining Problem', Econometrica, April 1950) and the Nash equilibrium (thesis 'Non-Cooperative Games', Annals of Mathematics, September 1951), 'Nash thus established the mathematical principles of game theory'; dated by publication (P30 #1). Span 1950–1952 (Real Algebraic Manifolds, November 1952, added as lasting on the AA4 audit), age 22. The 1950 PNAS note on equilibrium points is not in the sources read. Mathematician: game theory makes no testable claim about natural systems (P30), so not a scientist; B UNKNOWN. No profession read: the autobiography's Zarathustra passage is about rationality and madness, not belief. Worldview all UNKNOWN; mid_basin UNKNOWN. Not plotted. Draft, not reviewed."}

identity:
  id: nash-john
  display_name: "John Nash"
  roster:
    canonical_name: "John Nash"
    rank: 192
    F: 3
    models: [Claude, GPT, Grok]
    band: "core (3–4)"
    status: "core"
    field: "mathematics"
    field_bucket: "mathematics"
  full_name: {value: "John Forbes Nash, Jr.", certainty: 1.0, cites: [{source: S1, locator: "para. 1"}, {source: S2, locator: "title"}, {source: S4, locator: "lead / infobox"}], how_known: "Britannica + Nobel auto + Wikipedia EN (P50 dual bio)."}
  native_name: {value: "John Nash", certainty: 0.7, cites: [{source: S1, locator: "para. 1"}], how_known: "Britannica."}
  aliases:
    - {name: "John-Nash", kind: "roster alias"}
    - {name: "John Forbes Nash Jr.", kind: "other"}

basics:
  birth:
    date: {value: "1928-06-13", certainty: 1.0, cites: [{source: S1, locator: "para. 1"}, {source: S2, locator: "opening paragraph"}, {source: S4, locator: "infobox"}], how_known: "Britannica; autobiography; Wikipedia."}
    place: {value: "Bluefield, West Virginia (Bluefield Sanitarium)", modern_name: "Bluefield, West Virginia, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S2, locator: "opening paragraph"}, {source: S4, locator: "Early life"}], how_known: "Autobiography; Wikipedia."}
  death:
    date: {value: "2015-05-23", certainty: 1.0, cites: [{source: S1, locator: "para. 1"}, {source: S4, locator: "Death"}], how_known: "Britannica; Wikipedia (taxi crash on NJ Turnpike returning from Abel Prize)."}
    place: {value: "Monroe Township, New Jersey (New Jersey Turnpike)", modern_name: "Monroe Township, New Jersey, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "para. 1"}, {source: S4, locator: "Death"}], how_known: "Britannica; Wikipedia."}
  first_lasting_contribution_year: {value: 1950, certainty: 0.7, cites: [{source: S1, locator: "para. 3"}], how_known: "'Nash published (April 1950) his first paper, \"The Bargaining Problem,\" in the journal Econometrica' (S1); publication (P30 #1)."}
  era_bucket: {value: "1950 on", certainty: 1.0, cites: [{source: S1, locator: "para. 3"}], how_known: "1950–1952 (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "opening paragraph"}], how_known: "USA (P3)."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "para. 2"}, {source: S4, locator: "career"}], how_known: "Princeton; MIT."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "As recorded."}
  languages_of_work: {value: ["English"], certainty: 0.7, cites: [{source: S1, locator: "para. 3"}], how_known: "English papers."}
  occupations: {value: ["mathematician"], certainty: 0.7, cites: [{source: S1, locator: "para. 1"}, {source: S4, locator: "lead"}], how_known: "Britannica; Wikipedia."}

contribution:
  primary_domain: mathematics
  era_bucket: 20c_late
  fields: {value: ["game theory", "geometry", "partial differential equations"], certainty: 0.7, cites: [{source: S1, locator: "para. 3–4"}, {source: S4, locator: "Research contributions"}], how_known: "Britannica; Wikipedia."}
  lasting_original_contributions:
    - {value: "Nash bargaining solution ('The Bargaining Problem')", year: 1950, kind: "theory", lasting: "his 'mathematical model for bargaining', expanded in his 'influential' thesis; part of establishing 'the mathematical principles of game theory' (S1)", certainty: 0.7, cites: [{source: S1, locator: "para. 3"}], how_known: "Britannica; Econometrica, April 1950."}
    - {value: "Nash equilibrium ('Non-Cooperative Games')", year: 1951, kind: "theory", lasting: "'Nash thus established the mathematical principles of game theory'; 'the Nash equilibrium was widely applied' (S1); Nobel Prize 1994", certainty: 0.7, cites: [{source: S1, locator: "para. 1, 3"}], how_known: "Britannica; Annals of Mathematics, September 1951 (an earlier PNAS note, January 1950, is not in the sources read; the start year is unchanged)."}
    - {value: "Real Algebraic Manifolds (Nash's theorem on real algebraic varieties)", year: 1952, kind: "theory", lasting: "'his seminal paper' (S1)", certainty: 0.7, cites: [{source: S1, locator: "para. 4"}], how_known: "Britannica; Annals of Mathematics, November 1952. Added as lasting on the AA4 audit (v8's call on the auditor's advice)."}
  evidence_of_impact:
    - {value: "Nobel Prize in Economics (1994); Abel Prize (2015)", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "para. 1"}, {source: S4, locator: "Awards"}], how_known: "Britannica; Wikipedia."}
  major_works:
    - {value: "Nash embedding theorems", year: 1956, kind: "paper or paper series", certainty: 0.5, cites: [{source: S1, locator: "para. 4"}, {source: S2, locator: "paragraph on the embedding problem"}, {source: S4, locator: "Differential geometry"}], how_known: "Britannica / Wikipedia: major geometric analysis results; 1956 Annals paper after span end (not used to extend major_work_period)."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Founded the mathematics of non-cooperative games; embedding theorems (S1).", certainty: 0.7, cites: [{source: S1, locator: "para. 3–4"}], how_known: "Britannica."}

childhood:
  family_religion: {value: "Episcopal (baptized; parents' wedding involved Christ Episcopal and Bland Street Methodist)", certainty: 0.5, cites: [{source: S4, locator: "Early life and education"}, {source: S6, locator: "baptised into the Episcopal Church"}], how_known: "Wikipedia + MacTutor (Nasar); heritage only — never a worldview code."}
  family_religious_practice: {value: UNKNOWN, how_known: "Baptism noted; household practice not detailed in sources read."}
  parents_and_household:
    - {value: "Father John Forbes Nash Sr., electrical engineer (Appalachian Electric Power); mother Margaret Virginia Martin (Virginia), former English/Latin teacher", role: "family", certainty: 0.7, cites: [{source: S2, locator: "paragraphs on his parents"}, {source: S4, locator: "Early life"}], how_known: "Autobiography; Wikipedia."}
  household_circumstances: {value: "Bluefield professional household; encyclopedia and books at home and grandparents'", certainty: 0.5, cites: [{source: S2, locator: "schools / encyclopedia"}], how_known: "Autobiography."}
  schooling:
    - {value: "Bluefield public schools (kindergarten through high school); supplementary math at Bluefield College (Southern Baptist 2-year college) in final high-school year", stage: "grammar or secondary school", run_by: other, certainty: 0.7, cites: [{source: S2, locator: "Bluefield schools; Bluefield College"}, {source: S4, locator: "Early life and education"}], how_known: "Autobiography; Wikipedia."}
    - {value: "Carnegie Institute of Technology (BS and MS mathematics, 1948; entered chemical engineering, then chemistry, then mathematics)", stage: "university", run_by: other, certainty: 0.7, cites: [{source: S1, locator: "para. 2"}, {source: S2, locator: "Carnegie"}, {source: S4, locator: "Early life"}], how_known: "Britannica; autobiography; Wikipedia."}
    - {value: "Princeton University (PhD mathematics, 1950; adviser A. W. Tucker)", stage: "university", run_by: other, certainty: 0.7, cites: [{source: S1, locator: "para. 2"}, {source: S2, locator: "Princeton"}, {source: S4, locator: "thesis"}], how_known: "Britannica; autobiography; Wikipedia."}
  early_mathematics: {value: "advanced mathematics", ages: "high school", description: "Read E. T. Bell Men of Mathematics; proved Fermat little theorem for prime p; Bluefield College supplementary math courses", certainty: 0.7, cites: [{source: S2, locator: "high school / Bell / Fermat"}], how_known: "Own Nobel autobiography."}
  early_geometric_style_reasoning: {value: "Proof work on Fermat little theorem in high school (S2)", certainty: 0.5, cites: [{source: S2, locator: "high school Fermat"}], how_known: "Autobiography."}
  early_science_exposure:
    - {value: "Electrical and chemistry experiments at home in high-school years", certainty: 0.7, cites: [{source: S2, locator: "electrical and chemistry experiments"}], how_known: "Autobiography."}
  key_early_reading:
    - {value: "Compton's Pictured Encyclopedia", certainty: 0.7, cites: [{source: S2, locator: "encyclopedia"}], how_known: "Autobiography."}
    - {value: "E. T. Bell, Men of Mathematics", certainty: 0.7, cites: [{source: S2, locator: "high school"}], how_known: "Autobiography."}
  childhood_mentors: []
  languages_in_childhood: {value: ["English"], certainty: 0.5, cites: [{source: S2, locator: "Bluefield"}], how_known: "Implied; mother taught Latin but his childhood languages not listed beyond English schooling."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1950–1952", certainty: 0.7, cites: [{source: S1, locator: "para. 3"}], how_known: "Equals timing.major_work_period."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "Checked Nobel auto (S2), PBS interview (S5), Wikipedia religion notes (S4): no scored science–religion relation statement for the working years."}
  primary_system: {value: UNKNOWN, how_known: "P19 silence for working years. Checked: (1) Nobel autobiography (1995, post-span) — Zarathustra/cosmos passage is about rationality vs madness, not a belief profession; (2) PBS American Experience interview — divine-revelation/messenger content is recounted delusional thinking from illness (from 1959), not lasting endorsed belief (standing rule); (3) Nasar via Wikipedia/Celebrity Atheist List — 'announced that he was an atheist' / balked at Catholic ceremony = biographer reported speech, not his own published first-person text; not scored; (4) 2007 Odifreddi interview, post-span — he says he changed his mind while ill, and that the religions cannot all be true. That is not a working-years profession and not a denial of God. No in-span own-voice profession found."}
  secondary_system: {value: UNKNOWN, how_known: "None."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Lead only: Nasar reports he announced atheism in MIT circle and balked at Catholic wedding (1957, after span). Reported speech — not coded. The 2007 interview does not say he is an atheist."}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Nothing first-hand on God scored for 1950–1952 (P19). Delusional 'divine revelation' material (S5) is illness narrative, not lasting public belief. Nasar atheist paraphrase not own words. The 2007 interview says the religions cannot all be true. It does not say where God is, or that there is no God, and it is after the span."}
    B_cause: {value: UNKNOWN, how_known: "Mathematician: game theory and pure geometry/PDE methods make no testable claims about natural systems as listed lasting works (P30); no own-voice P16 nature-order statement found. Embedding work touches general relativity interest (S2) but is not a scored nature-order profession."}
    C_ledger: {value: UNKNOWN, how_known: "Not read / nothing on point."}
    D_authority: {value: UNKNOWN, how_known: "Not read / nothing on point."}
    E_scope: {value: UNKNOWN, how_known: "Not a scientist for E from working science (P19); no statement."}
  mid_basin: {value: UNKNOWN, how_known: "A_locus is UNKNOWN, so the P4 test cannot be applied (P19)."}
  statements:
    - text: "Ho cambiato varie volte idea, quand'ero mentalmente disturbato. Si rischia di uscire di testa pensando troppo alla religione, soprattutto se si fa scienza e si cerca di tenere fede e ragione in compartimenti separati. Un'osservazione elementare, però, è che le varie religioni sono logicamente incompatibili fra loro: non possono dunque essere tutte vere."
      cites: [{source: S7, locator: "Lei è religioso"}]
      date: "2007-03-13"
      context: "Interview with Piergiorgio Odifreddi, printed in la Repubblica, 14 March 2007, answering whether he is religious."
      axes: [A_locus]
      kind: "recorded interview"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "(interview) Read in a PDF reprint of the Repubblica page. The newspaper was not in hand. Post-span. Not used to score A for 1950-1952."
  changes_over_life:
    - {value: "From 1959: psychiatric illness with delusional content that sometimes used religious imagery (messenger / divine revelation via numbers); later consciously rejected delusional hypotheses (S2, S5). Not coded as worldview shift for working years.", certainty: 0.5, cites: [{source: S2, locator: "mental disturbances 1959 onward"}, {source: S5, locator: "Delusional Thinking"}], how_known: "Own later accounts; standing rule: delusion ≠ lasting worldview unless endorsed as lasting belief in-span."}
  coder_notes: "D1 2026-10-24: silence on A/B/primary. Nasar atheist = lead only (reported speech). 2026-12-31: the 2007 interview is post-span and does not deny God. Working-years A stays UNKNOWN. Chart-moving NO. No fallacy_catalog; figures/ untouched."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "American (West Virginia / Texas / North Carolina family roots)", certainty: 0.5, cites: [{source: S2, locator: "parents"}, {source: S4, locator: "Early life"}], how_known: "Autobiography; Wikipedia."}
  religious_heritage_by_birth: {value: "Episcopal (baptized)", certainty: 0.5, cites: [{source: S4, locator: "Early life and education"}, {source: S6, locator: "baptised into the Episcopal Church"}], how_known: "Wikipedia; MacTutor. Heritage only — never a worldview code."}
  baptism_or_initiation: {value: "Baptized in the Episcopal Church (childhood)", certainty: 0.5, cites: [{source: S4, locator: "Early life"}, {source: S6, locator: "baptised"}], how_known: "Secondary (Nasar via Wikipedia/MacTutor)."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1950–1952", certainty: 0.7, cites: [{source: S1, locator: "para. 3"}], how_known: "From 'The Bargaining Problem' (1950) to 'Real Algebraic Manifolds' (1952), the listed lasting works (P29, P30 #1)."}
  age_at_first_lasting_contribution: {value: 22, certainty: 0.7, cites: [{source: S1, locator: "para. 1, 3"}], how_known: "1950 − 1928 = 22 (P30 year difference)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "None scored (P19 silence)."}
  lio_views_relative_to_major_work: {value: UNKNOWN, how_known: "None scored."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No scored profession for 1950–1952."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "yes", rationale: "Riemannian embedding, a geometric problem (S2).", certainty: 0.5, cites: [{source: S2, locator: "paragraph on the embedding problem"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "Not applicable."}
  circle_present: {value: "unclear", rationale: "Not assessed.", certainty: 0.5, cites: [{source: S1, locator: "text"}], how_known: "Coder's reading."}
  reading: "Do not invent A or primary_system from Nasar paraphrase or from delusional content. Lane B only."
  notes: "Illness narratives are not Lane A codes."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "Checked Nobel autobiography (S2), PBS interview (S5), and Wikipedia notes (S4): no adult affiliation. Episcopal baptism is childhood only."
    cites: [{source: S2, locator: "Biographical"}]
  conformity_pressure:
    level: unknown
    evidence: "S1, S2, S4, and S5 do not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No stated adult affiliation to compare."
institutions:
  - {value: "Massachusetts Institute of Technology", role: "mathematics faculty (C.L.E. Moore Instructor, then faculty)", years: "1951–1959", kind: "university", certainty: 0.7, cites: [{source: S2, locator: "paragraph on M.I.T., 1951–1959"}, {source: S4, locator: "Personal life"}], how_known: "Autobiography; Wikipedia."}
  - {value: "Princeton University", role: "PhD student; later senior research mathematician", years: "1948–1950; 1990s–2015", kind: "university", certainty: 0.5, cites: [{source: S1, locator: "para. 2"}, {source: S2, locator: "Princeton"}, {source: S4, locator: "career"}], how_known: "Britannica; autobiography; Wikipedia — later appointment years less precise in sources read."}
  - {value: "Institute for Advanced Study", role: "temporary member (Sloan year)", years: "1956–1957", kind: "research institute", certainty: 0.7, cites: [{source: S2, locator: "Sloan sabbatical"}], how_known: "Autobiography."}
collaborators:
  - {value: "A. W. Tucker", relation: "teacher", note: "doctoral adviser; recruited him to Princeton", certainty: 0.7, cites: [{source: S2, locator: "paragraph on choosing Princeton"}, {source: S4, locator: "thesis"}], how_known: "Autobiography; Wikipedia."}
  - {value: "Louis Nirenberg", relation: "collaborator", note: "suggested Hilbert's 19th problem; shared the Abel Prize", certainty: 0.7, cites: [{source: S1, locator: "para. 4"}, {source: S4, locator: "PDE"}], how_known: "Britannica; Wikipedia."}

review:
  roster_status_reason: {value: "Core in v8 (F 3).", certainty: 0.7, cites: [{source: S3, locator: "roster.csv, rank 192"}], how_known: "Study roster."}
  controversies:
    - {value: "Film A Beautiful Mind vs biography: omissions (Stier relationship, etc.); Nash objected that the film implied ongoing atypical antipsychotics (S4).", certainty: 0.5, cites: [{source: S4, locator: "Mental illness / Personal life"}], how_known: "Wikipedia summary of public criticism."}
  data_quality_flags:
    - "Worldview silence for working years 1950–1952 (P19)."
    - "Nasar atheist line is reported speech — lead only, not scored."
    - "Delusional religious imagery is illness narrative — not coded (standing rule)."
  open_questions:
    - "Any dated own published sentence 'I am an atheist' (or equivalent) that could be scored under P20/P38 — none found this pass."
    - "Nasar full chapters for any quoted letter in his own hand on religion during 1950–1952 (unlikely to change without first-person text)."
    - "An in-span sentence of his on God. The 2007 interview is after the working years."

sources:
  - id: S1
    type: tertiary
    kind: "encyclopedia"
    author: "Britannica Editors"
    citation: "'John Nash.' Britannica (scholars edition). https://kids.britannica.com/scholars/article/John-Nash/1531"
    url: "https://kids.britannica.com/scholars/article/John-Nash/1531"
    accessed: 2026-10-19
    reliability_note: "Encyclopedia article, read in full at create; re-used D1 for bio."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, timing, institutions, collaborators]
  - id: S2
    type: primary
    kind: "published work by the subject"
    author: "John F. Nash Jr."
    citation: "Nash, John F., Jr. 'Biographical.' Les Prix Nobel 1994, ed. Tore Frängsmyr (Nobel Foundation, 1995). https://www.nobelprize.org/prizes/economic-sciences/1994/nash/biographical/"
    url: "https://www.nobelprize.org/prizes/economic-sciences/1994/nash/biographical/"
    accessed: 2026-10-24
    reliability_note: "His Nobel autobiography, re-read in full D1. Zarathustra/cosmos passage post-span; not a belief profession."
    source_quality: "primary / own words"
    used_for: [identity, childhood, worldview, institutions, collaborators, timing]
  - id: S3
    type: secondary
    kind: "database"
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-10-19
    reliability_note: "Study's own roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S4
    type: tertiary
    kind: "encyclopedia"
    author: "Wikipedia contributors"
    citation: "'John Forbes Nash Jr.' Wikipedia (English). https://en.wikipedia.org/wiki/John_Forbes_Nash_Jr."
    url: "https://en.wikipedia.org/wiki/John_Forbes_Nash_Jr."
    accessed: 2026-10-24
    reliability_note: "P50 dual bio with S1. Early life, career, death, Nasar-cited atheist note (reported speech — not used to score)."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, institutions, collaborators, worldview, review]
  - id: S5
    type: primary
    kind: "other"
    author: "John Nash (American Experience / PBS)"
    citation: "'Interview with John Nash.' American Experience, PBS. https://www.pbs.org/wgbh/americanexperience/features/nash-interview/"
    url: "https://www.pbs.org/wgbh/americanexperience/features/nash-interview/"
    accessed: 2026-10-24
    reliability_note: "Own voice on delusional period; used only to confirm standing rule (delusion ≠ lasting worldview). Not scored for A/primary."
    source_quality: "newspaper interview"
    used_for: [worldview, review]
  - id: S6
    type: tertiary
    kind: "encyclopedia"
    author: "J. J. O'Connor and E. F. Robertson"
    citation: "O'Connor, J. J., and E. F. Robertson. 'John F Nash.' MacTutor History of Mathematics. https://mathshistory.st-andrews.ac.uk/Biographies/Nash/"
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Nash/"
    accessed: 2026-10-24
    reliability_note: "Signed MacTutor bio; Episcopal baptism; childhood detail (via Nasar)."
    source_quality: "reference entry"
    used_for: [childhood, heritage]
  - id: S7
    type: primary
    kind: other
    author: "John Nash"
    year: 2007
    citation: "Nash, John. Interview with Piergiorgio Odifreddi. 'Nash, l'Odissea tra i numeri di una mente meravigliosa.' la Repubblica, 14 March 2007. PDF reprint. http://web2.mat.uniroma3.it/scuola_orientamento/echi_stampa/archivio/2007/marzo07/repubblica-14-3-07.pdf"
    url: "http://web2.mat.uniroma3.it/scuola_orientamento/echi_stampa/archivio/2007/marzo07/repubblica-14-3-07.pdf"
    accessed: 2026-12-31
    reliability_note: "A printed interview, read in a PDF reprint. The newspaper was not in hand. Post-span. Used as a check. Not used to score the working years."
    source_quality: "unofficial web copy"
    used_for: [worldview]
---

## Summary

John Nash (1928–2015), mathematician [S1, S4]. Deepen D1: primary / A / B UNKNOWN (P19 silence). The 2007 Odifreddi interview is post-span and does not deny God [S7]. Not plotted.

## Life and work

Bluefield; Carnegie Tech; Princeton; MIT; later Princeton [S1, S2, S4]. Died 2015-05-23 Monroe Township NJ [S1, S4].

## Contribution and impact

Bargaining (1950); equilibrium (1951); real algebraic manifolds (1952) [S1]. Nobel 1994; Abel 2015.

## Childhood and education

Episcopal baptism (heritage) [S4, S6]. Bell / Fermat / Bluefield College math [S2]. Carnegie; Princeton [S1, S2].

## Adult working worldview

No scored in-span first-person God or nature-order statement [S2, S4, S5]. Nasar atheist = reported speech, lead only. Delusional religious imagery not coded. The 2007 interview says the religions cannot all be true [S7]. That is after the span, and it does not deny God.

## Heritage (context only)

Episcopal baptism [S4, S6]. Context only.

## Timing

1950–1952, age 22 [S1].

## Lane B notes (labeled belief model)

Everything in this section is Lane B: labeled belief, not a finding. No A/B from Nasar or illness narratives.

## Open questions

- Own published atheist sentence?
- Nasar letters 1950–1952 on religion?

## Research log

- 2026-12-31: Read the Repubblica PDF of the 2007 Odifreddi interview. Post-span. Religions cannot all be true. A stays UNKNOWN for 1950-1952.
- 2026-10-24 (D1): Re-read Nobel auto (S2); Wikipedia (S4); PBS interview (S5); MacTutor (S6). Silence. Chart-moving NO. No fallacy_catalog; no figures/.
- 2026-10-19: AA4 audit fix: Real Algebraic Manifolds 1952 lasting; span 1950–1952.
- 2026-10-19: Read Britannica; Nobel autobiography.
