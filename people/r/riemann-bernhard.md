---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 6
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, stage 3 batch B)"
  model_used: "Grok Bot executor agent; web search plus direct reads of the cited pages"
  collected_on: 2026-10-02
  last_updated: 2026-12-07
  change_log:
    - {date: 2026-12-07, by: "Grok Bot", summary: "Schema 1.4: contribution.primary_domain, contribution.era_bucket, and religion_conformity filled from the unmerged drafts (#6, #7, #8). Lane A labels only. LIO scores unchanged."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Record created (stage 3 batch B). Basics from MacTutor and Dedekind's 'Bernhard Riemann's Lebenslauf'. Worldview from Riemann's own unpublished philosophical fragments and Dedekind's Lebenslauf, both in the Gesammelte mathematische Werke (2nd ed., 1892; University of Toronto scan on the Internet Archive; pp. 518, 519, 521, 541, 557 and 558 checked on the page images). primary_system BELOW_THRESHOLD (CHRIST and CLTHEI candidates). A 1 (0.5), B 4 (0.5); C, D, E BELOW_THRESHOLD; mid_basin BELOW_THRESHOLD. All scores are drafts for v8's review. Not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Lens audit fixes, stage 3 batch B (two blind runs at 3db6511). #232: languages_of_work German → German, Latin, Italian (Werke contents XXII, XVI, XXIII and preface). #263: PANPSY reason rewritten: he argues the Erdseele in his own voice (pp. 511–512, 517) but frames it as a hypothesis of exact science (p. 517); still not coded. #260: secondary_system how_known points to that candidate (value unchanged). #259 note: cites CHRIST's use_when instead of a loose batch 3 precedent. pp. 507, 511 and 517 checked on the page images. Left for v8 as a method question: #265 (basis label for B_cause). Not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Stage 3 rulings P14–P28 (v8, main 6aeba87), schema 1.3. B_cause 4 certainty 0.5 → 0.7 (two unpublished fragments of his own, scholarly edition; private ceiling) (P18); fragment statements kind notebook or diary → unpublished manuscript (P18, P28; the draft had document in own hand, which CODING_GUIDE §7 keeps for forms, prayers and notes that are not manuscript works); Lebenslauf statement checked against 'scholarly edition' (was primary facsimile) (P21); A stays 1 at 0.5 (v8's answer, 2026-10-02); secondary UNKNOWN → BELOW_THRESHOLD (Erdseele), PANPSY stays a candidate (P14); D BELOW_THRESHOLD → UNKNOWN, C and E notes rewritten (P19); first_evidence_of_lio_type_views stays UNKNOWN, the fragments being undated (P27); mid_basin note rewritten; single-source 1.0 fields → 0.7 (P15) (region_of_work, occupations, definition_fit, working_years, Gauss; Lebenslauf-only family_religious_practice, languages_in_childhood, baptism_or_initiation); region_of_birth, sex, childhood_mentors/0 keep 1.0 with a second cite. Not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Lens run 1 on rulings packet 6155174, sources reopened. B_cause 4 certainty 0.7 → 0.5: the p. 519 antinomy Thesis is now discounted for B as it is for A, and p. 521 alone is one document (CODING_GUIDE §3, P18); secondary_system BELOW_THRESHOLD → UNKNOWN (§1: only if he published in two systems), the Erdseele fragments kept as a note and PANPSY as a candidate. Not reviewed."}
    - {date: 2026-10-08, by: "Grok Bot", summary: "P30 rule 5 age sweep: ages recomputed as event year − birth year, with no month adjustment (scripts/recompute_ages.py; every change is in reports/p30_age_changes.csv). No other value changed."}
    - {date: 2026-10-23, by: "Grok Bot", summary: "Deepen pass D1 (queue #12). P47 source_quality on every source. A_locus and B_cause were each single on S1 @ 0.5: added Baker/Christenson/Orde Collected Papers (Kendrick 2004) English of Dedekind Lebenslauf (S4, piety/self-examination ~p.532) and Cherry English Philosophical Fragments (21st Century Winter 1995–96, S5) verifying the antinomy Thesis (freedom/strict lawfulness; time-acting God) and the Naturwissenschaft / concept-revision passages (pp.54–55). Laugwitz Birkhäuser monograph (S6) as scholarly secondary on piety and fragments. A support single → corroborated (S1+S4+S5); B support single → corroborated (S1+S5). Values/certainties stay A 1 @ 0.5 and B 4 @ 0.5 (v8 antinomy discount; private ceiling). Chart: faded hollow → faded filled (fill cue). Neuenschwander family letters mined: little first-person religion. No fallacy_catalog (Jason 2026-10-23). Draft, not reviewed."}

identity:
  id: riemann-bernhard
  display_name: "Bernhard Riemann"
  roster:
    canonical_name: "Bernhard Riemann"
    rank: 12
    F: 5
    models: [Claude, DeepSeek, Gemini, GPT, Grok]
    band: "high (5)"
    status: core
    field: mathematics
    field_bucket: mathematics
  full_name: {value: "Georg Friedrich Bernhard Riemann", certainty: 1.0, cites: [{source: S1, locator: "p. 541 (Lebenslauf)"}, {source: S2, locator: "heading"}], how_known: "Two sources."}
  native_name: {value: "Georg Friedrich Bernhard Riemann (German)", certainty: 1.0, cites: [{source: S1, locator: "p. 541"}], how_known: "German name."}
  aliases:
    - {name: "Bernhard-Riemann", kind: "roster alias"}
    - {name: "Riemann-Bernhard", kind: "roster alias"}

basics:
  birth:
    date: {value: "1826-09-17", calendar: gregorian, certainty: 1.0, cites: [{source: S1, locator: "p. 541"}, {source: S2, locator: "Quick Info"}], how_known: "Two sources agree."}
    place: {value: "Breselenz, near Dannenberg", modern_name: "Breselenz, Lower Saxony, Germany", polity_then: "Kingdom of Hanover", certainty: 1.0, cites: [{source: S1, locator: "p. 541"}, {source: S2, locator: "Quick Info"}], how_known: "Two sources agree."}
  death:
    date: {value: "1866-07-20", calendar: gregorian, certainty: 1.0, cites: [{source: S1, locator: "p. 558 (grave inscription)"}, {source: S2, locator: "Quick Info"}], how_known: "Two sources agree."}
    place: {value: "Selasca, near Intra, Lago Maggiore", modern_name: "Selasca (Verbania), Piedmont, Italy", polity_then: "Kingdom of Italy", certainty: 1.0, cites: [{source: S1, locator: "pp. 557–558"}, {source: S2, locator: "Quick Info"}], how_known: "Two sources agree."}
  first_lasting_contribution_year: {value: 1851, certainty: 0.7, cites: [{source: S2, locator: "Biography (thesis examined 16 December 1851)"}], how_known: "His doctoral thesis on complex functions, 'one of the most remarkable pieces of original work to appear in a doctoral thesis' (MacTutor). One source."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "Biography (1851)"}], how_known: "From first_lasting_contribution_year (P2)."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S2, locator: "Quick Info"}, {source: S1, locator: "p. 541"}], how_known: "Germany is Western Europe in data/reference/regions.csv (P3)."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S2, locator: "Biography"}], how_known: "Göttingen (and Berlin as a student); Italy only for his health. MacTutor alone, so 0.7 under the single-source rule (P15)."}
  sex_as_recorded: {value: "male", certainty: 1.0, cites: [{source: S2, locator: "Biography"}, {source: S1, locator: "p. 541"}], how_known: "As the sources record it."}
  languages_of_work: {value: [German, Latin, Italian], certainty: 1.0, cites: [{source: S1, locator: "Inhalt: XXII 'Commentatio mathematica' for the Paris Academy (1861), p. 391; XVI 'Estratto di una lettera scritta in lingua Italiana' to Betti (21 January 1864), p. 298; XXIII 'Sullo svolgimento del quoziente di due serie ipergeometriche' (1863), p. 424"}, {source: S1, locator: "Vorrede zur ersten Auflage, p. iv (Latin) and p. v (Italian) ('in lateinischer Sprache geschriebene Beantwortung'; 'in italienischer Sprache geschriebene Anfang')"}], how_known: "German is his main language; the Werke also print a Latin prize essay (1861) and two Italian pieces (1863, 1864). Table of contents and preface reopened 2026-10-02."}
  occupations: {value: ["mathematician", "university professor"], certainty: 0.7, cites: [{source: S2, locator: "Biography"}], how_known: "MacTutor alone, so 0.7 under the single-source rule (P15)."}

contribution:
  primary_domain: mathematics
  era_bucket: 19c
  fields: {value: ["complex analysis", "differential geometry", "number theory", "real analysis", "mathematical physics"], certainty: 0.7, cites: [{source: S2, locator: "Summary; Biography"}], how_known: "MacTutor."}
  lasting_original_contributions:
    - {value: "Doctoral thesis on complex functions (Riemann surfaces, Dirichlet principle)", year: "1851", kind: theory, lasting: "foundation of geometric function theory", certainty: 0.7, cites: [{source: S2, locator: "Biography (1851)"}], how_known: "MacTutor."}
    - {value: "Riemann integral and trigonometric series (Habilitation dissertation)", year: "1854", kind: "concept or term", lasting: "standard analysis", certainty: 0.7, cites: [{source: S2, locator: "Biography (Habilitation)"}], how_known: "MacTutor."}
    - {value: "Über die Hypothesen, welche der Geometrie zu Grunde liegen (Riemannian geometry)", year: "1854", kind: theory, lasting: "geometry of general relativity", certainty: 0.7, cites: [{source: S2, locator: "Biography (10 June 1854)"}], how_known: "MacTutor (delivered 1854, published 1868)."}
    - {value: "Zeta function in the complex plane and the Riemann hypothesis", year: "1859", kind: theory, lasting: "central unsolved problem of mathematics", certainty: 0.7, cites: [{source: S2, locator: "Biography (1859)"}], how_known: "MacTutor."}
  evidence_of_impact:
    - {value: "Elected to the Berlin Academy of Sciences, 1859", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S2, locator: "Biography (1859)"}], how_known: "MacTutor."}
  major_works:
    - {value: "Über die Anzahl der Primzahlen unter einer gegebenen Grösse", year: 1859, kind: "paper or paper series", certainty: 0.7, cites: [{source: S2, locator: "Biography (1859)"}], how_known: "MacTutor."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "Founder of Riemannian geometry and Riemann surfaces; author of the Riemann hypothesis.", certainty: 0.7, cites: [{source: S2, locator: "Summary; Biography"}], how_known: "MacTutor alone, so 0.7 under the single-source rule (P15)."}

childhood:
  family_religion: {value: "Lutheran (father a Lutheran minister)", certainty: 1.0, cites: [{source: S2, locator: "Biography, paragraph 1"}, {source: S1, locator: "p. 541 ('Prediger')"}], how_known: "Two sources."}
  family_religious_practice: {value: "Pastor's household; confirmed by his father at thirteen and a half", certainty: 0.7, cites: [{source: S1, locator: "p. 541"}], how_known: "Dedekind's Lebenslauf alone; a friend's memoir printed in the scholarly edition, treated as one reliable source, not a primary document, so 0.7 under the single-source rule (P15) (flag: v8 may count it as primary); checked on the page image."}
  parents_and_household:
    - {value: "Father, Friedrich Bernhard Riemann, former lieutenant under Wallmoden in the Wars of Liberation, then pastor (Prediger) at Breselenz and later Quickborn; taught Bernhard almost alone until the Gymnasium", name: "Friedrich Bernhard Riemann", role: father, certainty: 1.0, cites: [{source: S1, locator: "p. 541"}, {source: S2, locator: "Biography, paragraph 1"}], how_known: "Two sources."}
    - {value: "Mother, Charlotte Ebell, daughter of Hofrath Ebell of Hanover", name: "Charlotte Riemann (née Ebell)", role: mother, certainty: 1.0, cites: [{source: S1, locator: "p. 541"}, {source: S2, locator: "Biography, paragraph 1"}], how_known: "Two sources."}
  household_circumstances: {value: "Second of six children in a country parsonage", certainty: 1.0, cites: [{source: S1, locator: "p. 541"}, {source: S2, locator: "Biography, paragraph 1"}], how_known: "Two sources."}
  schooling:
    - {value: "Taught at home by his father, helped from about age ten by the teacher Schulz (arithmetic and geometry)", stage: home, years: "–1840", certainty: 1.0, cites: [{source: S1, locator: "p. 541"}, {source: S2, locator: "Biography, paragraph 1"}], how_known: "Two sources."}
    - {value: "Lyceum, Hanover", stage: "grammar or secondary school", years: "1840–1842", certainty: 0.7, cites: [{source: S2, locator: "Biography, paragraph 2"}], how_known: "MacTutor."}
    - {value: "Johanneum Gymnasium, Lüneburg (classics, Hebrew, theology; mathematics books from the director's library)", stage: "grammar or secondary school", years: "1842–1846", certainty: 0.7, cites: [{source: S2, locator: "Biography, paragraph 2"}], how_known: "MacTutor."}
    - {value: "University of Göttingen, entered in theology, then mathematics; Berlin 1847–1849", stage: university, years: "1846–1851", certainty: 0.7, cites: [{source: S2, locator: "Biography, paragraphs 3–6"}], how_known: "MacTutor."}
  early_mathematics: {value: "advanced mathematics", note: "Read Legendre's number theory in six days at the Gymnasium (MacTutor).", certainty: 0.7, cites: [{source: S2, locator: "Biography, paragraph 2"}], how_known: "MacTutor."}
  early_geometric_style_reasoning: {value: "Geometry with the teacher Schulz from about age ten", certainty: 0.7, cites: [{source: S1, locator: "p. 541"}], how_known: "Dedekind ('guten Unterricht im Rechnen und in der Geometrie'); nothing on proof style."}
  early_science_exposure: []
  key_early_reading:
    - {value: "Legendre, Théorie des nombres", certainty: 0.7, cites: [{source: S2, locator: "Biography, paragraph 2"}], how_known: "MacTutor."}
  childhood_mentors:
    - {value: "His father, his first teacher", name: "Friedrich Bernhard Riemann", certainty: 1.0, cites: [{source: S1, locator: "p. 541"}, {source: S2, locator: "Biography, paragraph 1"}], how_known: "Two sources (Dedekind and MacTutor)."}
  languages_in_childhood: {value: [German], certainty: 0.7, cites: [{source: S1, locator: "p. 541"}], how_known: "German family. Dedekind's Lebenslauf alone; a friend's memoir printed in the scholarly edition, treated as one reliable source, not a primary document, so 0.7 under the single-source rule (P15) (flag: v8 may count it as primary)."}
  notable_events:
    - {value: "Confirmed by his father, then left home for school", year: "1840", age: 14, certainty: 0.7, cites: [{source: S1, locator: "p. 541"}], how_known: "Dedekind gives the age (thirteen and a half); the year follows from his birth date."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1849–1866", certainty: 0.7, cites: [{source: S2, locator: "Biography"}], how_known: "From his return to Göttingen to his death. MacTutor alone, so 0.7 under the single-source rule (P15)."}
  nominal_affiliations: []
  self_described_science_religion_relation:
    value: "In an unpublished fragment he wrote that freedom 'ist sehr wohl vereinbar mit strenger Gesetzmässigkeit des Naturlaufs', and that the concept of providence must be supplemented by that of a time-acting God, 'eines Lenkers der Herzen und Geschicke der Menschen'; the passage stands in the Thesis column of a table of antinomies, so it may set out a position rather than state his settled view."
    certainty: 0.5
    cites: [{source: S1, locator: "pp. 518–519"}]
    how_known: "His own unpublished notes, printed in the Nachlass; one fragment, laid out as an antinomy, so 0.5."
  primary_system:
    value: BELOW_THRESHOLD
    cites: [{source: S1, locator: "pp. 557–558 (Lebenslauf)"}, {source: S1, locator: "pp. 518–519 (fragment)"}]
    how_known: "Dedekind, his friend and editor, writes that the piety planted in his father's house stayed with him all his life and that he served his God faithfully, 'wenn auch nicht in derselben Form'; daily self-examination before God was, 'nach seinem eigenen Ausspruche', the main thing in religion for him; he died while his wife prayed the Lord's Prayer with him (pp. 557–558). But his own writing read speaks only of God, not of Christ, scripture, creed or church (CHRIST use_when), and the God of his fragment, who steers 'Herzen und Geschicke der Menschen' (p. 519), points rather to CLTHEI (CHRIST do_not_use_when). A Lutheran upbringing alone gives no code."
    note: "Draft judgment (one line): BELOW_THRESHOLD because no own writing shows specifically Christian belief, which CHRIST's use_when asks for (systems/CHRIST.md: 'use CHRIST when the person's own writing shows Christian belief (Christ, scripture, creeds, church)'). Leading candidate CHRIST (Dedekind's testimony); CLTHEI second (the fragment). Riemann's letters to his family would decide it."
  secondary_system: {value: UNKNOWN, note: "Not a second system, kept as evidence: his Erdseele hypothesis, argued in his own voice in unpublished fragments (S1, p. 511: 'müssen wir annehmen, dass diese Geistesmassen in eine grössere compacte Geistesmasse, die Erdseele, eintreten'; p. 517) but framed as 'eine Hypothese' (p. 517); see PANPSY in candidate_codes_considered (P14).", how_known: "No second system: CODING_GUIDE §1 uses secondary_system only if the person published in two systems, and the fragments are unpublished. Was BELOW_THRESHOLD under P19; reverted after lens run 1 (the §1 vs P19 question is flagged for v8)."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Leading candidate, not coded: Dedekind's testimony of lifelong piety and the Lord's Prayer at his death (S1, pp. 557–558; S4, pp. 532–533), but no writing of his own read names Christ, scripture or creed, and Dedekind says his service of God was not in the same form as his father's. Laugwitz (S6) treats the piety report as central. CHRIST is a draft system file.", cites: [{source: S1, locator: "pp. 557–558"}, {source: S4, locator: "pp. 532–533"}, {source: S6, locator: "daily self-test / Hauptsache in der Religion (W. 557/558)"}]}
    - {code: CLTHEI, reason: "Considered: a time-acting God, 'Lenker der Herzen und Geschicke der Menschen', in place of a timeless providence (S1, p. 519); not coded because the fragment is an antinomy table (the Thesis column may not be his settled view). CLTHEI is a draft system file.", cites: [{source: S1, locator: "pp. 518–519"}]}
    - {code: PANPSY, reason: "Considered, not coded. In his own voice he argues that, on his principles of explanation, 'müssen wir annehmen, dass diese Geistesmassen in eine grössere compacte Geistesmasse, die Erdseele, eintreten' (S1, p. 511), and that the purposiveness of organisms must be sought 'in einem einheitlichen Denkprocesse in der Erde' (p. 517); only the sentence after his Fechner quotation uses 'sollen' (p. 518). But he frames it as a hypothesis: 'Vom Standpunkt der exacten Naturwissenschaft [...] ist also die Annahme einer Erdseele eine Hypothese zur Erklärung des Daseins und der geschichtlichen Entwicklung der organischen Welt' (p. 517), in unpublished fragments, so it is not shown to be his working worldview. PANPSY is also a stub system file (flag); the stub-systems rule (P14) keeps it a candidate because he framed it as a hypothesis.", cites: [{source: S1, locator: "pp. 511–512"}, {source: S1, locator: "p. 517"}, {source: S1, locator: "p. 518"}]}
  lio_axes:
    A_locus:
      value: 1
      basis: scholarly_reconstruction
      certainty: 0.5
      support: corroborated
      cites: [{source: S1, locator: "pp. 518–519"}, {source: S1, locator: "pp. 557–558"}, {source: S4, locator: "pp. 532–533 (Dedekind, 'The life of Bernhard Riemann')"}, {source: S5, locator: "pp. 54–55 (Antinomies III–IV, Thesis: time-acting God; freedom and strict lawfulness)"}, {source: S6, locator: "piety / daily self-test before God (citing W. 557/558); philosophy chapter on fragments and Christian faith vs natural science"}]
      how_known: "One fragment of his own (unpublished manuscript in the 1892 Werke) plus Dedekind's report, so 0.5; the antinomy layout keeps it at 0.5 (v8's answer, 2026-10-02). Dedekind's reported speech does not score A on its own (P18). Deepen D1: S4 Baker English Lebenslauf and S5 Cherry English of the Thesis agree with S1 → support corroborated (P48); value/certainty unchanged."
      rationale: "Draft judgment (one line): leans interventionist because the God of the fragment acts in time and steers 'Herzen und Geschicke der Menschen' (p. 519; S5 English), and Dedekind reports prayer and daily self-examination before God (S1, pp. 557–558; S4, pp. 532–533). Named alternative: BELOW_THRESHOLD, because the passage stands in the Thesis column of an antinomy table and may not state his own view."
    B_cause:
      value: 4
      basis: consistent_private_letters
      certainty: 0.5
      support: corroborated
      cites: [{source: S1, locator: "p. 521"}, {source: S1, locator: "p. 519 (Antinomien, IV, Thesis column)"}, {source: S5, locator: "pp. 54–55 (freedom and strict lawfulness; 'Natural science is the attempt to understand nature by means of exact concepts'; concept revision on the unexpected)"}]
      how_known: "Unpublished manuscripts of his own (P18, P28), printed in the 1892 scholarly edition: two separate fragments, section I 'Zur Psychologie und Metaphysik' (p. 519) and section II 'Erkenntnisstheoretisches' (p. 521). Held at 0.5 (lens run 1). The p. 519 passage stands in the Thesis column of an antinomy table, and A is kept at 0.5 because that layout may not state his own view; it is discounted the same way here. Without it, p. 521 is a single private document, and §3 and P18 need more than one for 0.7. The two fragments together, one of them discounted, support B 4 only at 0.5. Deepen D1: S5 Cherry English agrees with S1 on both passages → support corroborated (P48); value/certainty unchanged."
      rationale: "Scored on his account of nature (P6). 'Naturwissenschaft ist der Versuch, die Natur durch genaue Begriffe aufzufassen'; when something happens that the concepts did not expect, the task is to complete or rework them until the observation 'aufhört, unmöglich oder unwahrscheinlich zu sein' (p. 521; S5 English). Anomalies are met by better concepts, never by exceptions; freedom 'ist sehr wohl vereinbar mit strenger Gesetzmässigkeit des Naturlaufs' (p. 519; S5). Named alternative: 3, since the same Thesis passage asks for 'eines zeitlich wirkenden Gottes, eines Lenkers der Herzen und Geschicke der Menschen' (p. 519), which could allow guidance in events."
    C_ledger: {value: BELOW_THRESHOLD, note: "Some indirect evidence: daily self-examination before God (S1, p. 558, reported) is a practice, not a doctrine of reckoning; the fourth antinomy names 'Unsterblichkeit' (p. 519) without saying what follows. Nothing read on judgement, reward or punishment.", how_known: "Kept BELOW_THRESHOLD under P19: some evidence, too indirect."}
    D_authority: {value: UNKNOWN, how_known: "Searched the OCR text of the philosophical fragments and Dedekind's Lebenslauf (S1, from p. 509 to p. 558) for Offenbarung, Bibel, Schrift, Christ, Kirche and Glaube, and read MacTutor: none says anything on revelation or scripture as a source of knowledge. The one hit in the fragments, Fechner's Zend-Avesta as 'neues Leben schaffend unserem Geiste im Wissen wie im Glauben' (p. 514, OCR text only), praises a book and does not rank revelation against observation. Was BELOW_THRESHOLD; re-sorted under P19."}
    E_scope: {value: BELOW_THRESHOLD, note: "Scored on the world's order (P7). Only indirect evidence: the fragments hold that freedom is compatible with 'strenger Gesetzmässigkeit des Naturlaufs' and that unexpected events call for better concepts (S1, pp. 519, 521), which bears on the same rules for everything; but the same Thesis passage asks for a God who steers 'Herzen und Geschicke der Menschen' (p. 519). Nothing read addresses favour for a group in events.", how_known: "Kept BELOW_THRESHOLD under P19: some evidence, too indirect and pulling both ways."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A_locus = 1 and B_cause = 4, but both only at 0.5 (A kept at 0.5 by v8's answer, 2026-10-02; B discounted the same way after lens run 1), so the P4 test's 0.7 bar is not met (§6, P19)."}
  statements:
    - text: "Freiheit ist sehr wohl vereinbar mit strenger Gesetzmässigkeit des Naturlaufs. Aber der Begriff eines zeitlosen Gottes ist daneben nicht haltbar. Es muss vielmehr die Beschränkung, welche Allmacht und Allwissenheit durch die Freiheit der Geschöpfe in der oben festgestellten Bedeutung erleiden, aufgehoben werden durch die Annahme eines zeitlich wirkenden Gottes, eines Lenkers der Herzen und Geschicke der Menschen, der Begriff der Vorsehung muss ergänzt und zum Theil ersetzt werden durch den Begriff der Weltregierung."
      cites: [{source: S1, locator: "p. 519 (Antinomien, IV, Thesis column)"}, {source: S5, locator: "pp. 54–55 (English: 'Freedom is entirely compatible with the strict lawfulness of the course of nature'; time-acting God / providence)"}]
      date: "1892"
      context: "Unpublished fragment 'Zur Psychologie und Metaphysik', table of 'Antinomien'; under IV, Thesis 'Unsterblichkeit'. Undated; the date given is the edition's. Row III reads Thesis 'Ein zeitlich wirkender Gott (Weltregierung)', Antithesis 'Ein zeitloser, persönlicher, allwissender, allmächtiger, allgütiger Gott (Vorsehung)' (p. 518). Cherry English (S5) checked 2026-10-23."
      axes: [A_locus, B_cause]
      kind: "unpublished manuscript"
      verified_against: "scholarly edition"
      verified_on: 2026-10-23
    - text: "Naturwissenschaft ist der Versuch, die Natur durch genaue Begriffe aufzufassen."
      cites: [{source: S1, locator: "p. 521"}, {source: S5, locator: "p. 54 (English: 'Natural science is the attempt to understand nature by means of exact concepts')"}]
      date: "1892"
      context: "Opening of the fragment 'Versuch einer Lehre von den Grundbegriffen der Mathematik und Physik als Grundlage für die Naturerklärung' (section II, 'Erkenntnisstheoretisches'). Undated; edition date given. Cherry English (S5) checked 2026-10-23."
      axes: [B_cause]
      kind: "unpublished manuscript"
      verified_against: "scholarly edition"
      verified_on: 2026-10-23
    - text: "Geschieht aber Etwas, was nach ihnen nicht erwartet wird, also nach ihnen unmöglich oder unwahrscheinlich ist, so entsteht die Aufgabe, sie so zu ergänzen oder, wenn nöthig, umzuarbeiten, dass nach dem vervollständigten oder verbesserten Begriffssystem das Wahrgenommene aufhört, unmöglich oder unwahrscheinlich zu sein."
      cites: [{source: S1, locator: "p. 521"}, {source: S5, locator: "pp. 54–55 (English: unexpected perception → complete or rework the axioms/concepts)"}]
      date: "1892"
      context: "Same fragment; 'ihnen' are the concepts through which we grasp nature. Cherry English (S5) checked 2026-10-23."
      axes: [B_cause]
      kind: "unpublished manuscript"
      verified_against: "scholarly edition"
      verified_on: 2026-10-23
    - text: "Der fromme Sinn, der im Vaterhaus gepflanzt war, blieb ihm durch das ganze Leben, und er diente, wenn auch nicht in derselben Form, treu seinem Gott; mit der grössten Pietät vermied er, Andere in ihrem Glauben zu stören; die tägliche Selbstprüfung vor dem Angesichte Gottes war, nach seinem eigenen Ausspruche, für ihn eine Hauptsache in der Religion."
      cites: [{source: S1, locator: "pp. 557–558 (Lebenslauf)"}, {source: S4, locator: "pp. 532–533 (English: 'a daily self-examination in the sight of God was, in his expressed opinion, an important religious principle')"}]
      date: "1892"
      context: "Dedekind's account of Riemann's death and character, closing the Lebenslauf; Dedekind reports a saying of Riemann's in the last clause. The Lebenslauf first appeared in the 1876 first edition (not checked). Baker English (S4) checked 2026-10-23."
      axes: [A_locus]
      kind: "reported speech"
      verified_against: "scholarly edition"
      verified_on: 2026-10-23
  changes_over_life: []
  coder_notes: "CHRIST and CLTHEI are drafts; PANPSY is a stub system file (flag). The 1892 Werke is a scholarly edition (Weber with Dedekind) of his published works and Nachlass, read on the University of Toronto scan (archive.org page n-index = printed page + 15). The philosophical fragments are undated, so statement dates are the edition's. The antinomy layout (Thesis and Antithesis columns) was checked on the page images: the long passage is in the Thesis column under IV. Fechner material on p. 518 is reported with 'sollen' and is not scored. The grave inscription (Romans 8:28, p. 558) was chosen by his Italian friends (footnote), so it is not his act. changes_over_life is empty: Dedekind's 'not in the same form' suggests a change from his father's church form but gives no date. Deepen D1 (queue #12): A now S1+S4+S5 support corroborated; B S1+S5 support corroborated; both stay @ 0.5 (v8 antinomy / private ceiling). Cherry (S5) is the only English of the fragments (21st Century / Rising Tide reprint; LaRouche-linked publisher) — used as English check of S1 wording, not alone for lift. Baker (S4) omits the philosophical fragments (translators' note) but includes Dedekind's Lebenslauf. Neuenschwander 1981 family-letter selection mined: little first-person religion beyond school Kirchengeschichte and idiomatic gottlob; purely private letters excluded from that edition. No fallacy_catalog (Jason 2026-10-23)."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "German (Kingdom of Hanover)", certainty: 1.0, cites: [{source: S1, locator: "p. 541"}, {source: S2, locator: "Quick Info"}], how_known: "Two sources."}
  religious_heritage_by_birth: {value: "Lutheran", certainty: 1.0, cites: [{source: S2, locator: "Biography, paragraph 1"}, {source: S1, locator: "p. 541"}], how_known: "Father a Lutheran pastor."}
  baptism_or_initiation: {value: "Confirmed by his father at thirteen and a half", certainty: 0.7, cites: [{source: S1, locator: "p. 541"}], how_known: "Dedekind's Lebenslauf alone; a friend's memoir printed in the scholarly edition, treated as one reliable source, not a primary document, so 0.7 under the single-source rule (P15) (flag: v8 may count it as primary); page image."}
  childhood_catechism: {value: TODO}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1851–1859", certainty: 0.7, cites: [{source: S2, locator: "Biography"}], how_known: "Thesis to the zeta paper."}
  age_at_first_lasting_contribution: {value: 25, certainty: 0.7, cites: [{source: S2, locator: "Quick Info; Biography (16 December 1851)"}], how_known: "Born September 1826; thesis examined December 1851."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "The fragments are undated. B_cause 4 rests on them, but the LIO-type view anchor needs a dated statement of his own (P27), and none was read."}
  lio_views_relative_to_major_work: {value: "unclear", rationale: "Undated fragments.", certainty: 0.5, cites: [{source: S1, locator: "pp. 518–521"}], how_known: "No dates."}
  worldview_during_major_work: {value: TODO}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "partly", rationale: "He wrote of concept systems (Begriffssysteme) refined against experience (p. 521) and of the limit method (p. 519); conceptual rather than axiomatic.", certainty: 0.5, cites: [{source: S1, locator: "pp. 519, 521"}], how_known: "Coder's reading."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "p. 541"}], how_known: "Early arithmetic and geometry; nothing on method."}
  circle_present: {value: "partly", rationale: "Strict natural law together with a time-acting God who governs the world (p. 519), in an antinomy table.", certainty: 0.5, cites: [{source: S1, locator: "p. 519"}], how_known: "Coder's reading."}
  reading: "As belief, not finding: form partly present, circle partly present. The record does not test H1."
  notes: ""

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: unknown
    detail: "No adult church office. Confirmation at thirteen and a half is not adult (S1, p. 541). The God fragment is an unpublished Nachlass text (S1, p. 519)."
    cites: [{source: S1, locator: "p. 541"}]
  conformity_pressure:
    level: unknown
    evidence: "The file does not document a sanction for religious dissent."
  practice_gap:
    gap: unknown
    evidence: "No settled adult affiliation to compare."
institutions:
  - {value: "University of Göttingen", role: "Privatdozent (1854), professor (1857), chair of mathematics (1859)", years: "1849–1866", kind: university, certainty: 0.7, cites: [{source: S2, locator: "Biography (1854, 1857, 1859)"}], how_known: "MacTutor."}
  - {value: "Berlin Academy of Sciences", role: "member", years: "1859–1866", kind: "academy or learned society", certainty: 0.7, cites: [{source: S2, locator: "Biography (1859)"}], how_known: "MacTutor."}
collaborators:
  - {value: "Carl Friedrich Gauss", roster_id: gauss-carl-friedrich, relation: teacher, note: "supervised the thesis; chose the 1854 lecture", certainty: 0.7, cites: [{source: S2, locator: "Biography (1851, 1854)"}], how_known: "MacTutor alone, so 0.7 under the single-source rule (P15)."}
  - {value: "Peter Gustav Lejeune Dirichlet", relation: "influenced by", note: "main influence in Berlin", certainty: 0.7, cites: [{source: S2, locator: "Biography (Berlin)"}], how_known: "MacTutor."}
  - {value: "Wilhelm Weber", relation: "mentor or employer", note: "Riemann was his assistant for 18 months", certainty: 0.7, cites: [{source: S2, locator: "Biography (1849)"}], how_known: "MacTutor."}
  - {value: "Richard Dedekind", relation: collaborator, note: "friend; wrote the Lebenslauf and co-edited the Werke", certainty: 1.0, cites: [{source: S1, locator: "title page; p. 541"}, {source: S2, locator: "Biography (1857)"}], how_known: "Two sources."}

review:
  roster_status_reason: {value: "Core in v8 (F 5: Claude, DeepSeek, Gemini, GPT, Grok).", certainty: 0.7, cites: [{source: S3, locator: "roster.csv, rank 12"}], how_known: "Study roster."}
  controversies: []
  data_quality_flags:
    - "Worldview rests on undated unpublished fragments of his own (one laid out as an antinomy) and on Dedekind's memoir; A/B English now also checked in Cherry (S5) and Dedekind Lebenslauf in Baker (S4)."
    - "Fields resting on Dedekind's Lebenslauf alone are at 0.7 (P15): the Lebenslauf is a friend's memoir, not a primary document, and v8 confirmed 0.7 (2026-10-02). Baker S4 is the same memoir in English, not a second independent witness."
    - "Britannica was not read for Riemann; basics are MacTutor and Dedekind."
    - "Cherry Philosophical Fragments (S5) appeared in 21st Century Science & Technology (LaRouche-linked); used only as English corroboration of S1 wording, not as a critical edition."
  open_questions:
    - "Neuenschwander (CSHM 1981) family-letter selection mined 2026-10-23: little first-person religion; purely private letters were excluded from that edition — a fuller family edition could still decide CHRIST vs CLTHEI."
    - "Is the Thesis column of the antinomy table Riemann's own view? Laugwitz (S6) discusses the fragments and Christian faith vs natural science but does not settle the Thesis/Antithesis ownership question for A."
    - "Optional: Clifford English of the 1854 Hypothesen lecture for a published written_profession B on physical space (not opened this pass)."

sources:
  - id: S1
    type: primary
    kind: "scholarly edition"
    author: "Bernhard Riemann; ed. Heinrich Weber with Richard Dedekind"
    year: 1892
    citation: "Riemann, Bernhard. Gesammelte mathematische Werke und wissenschaftlicher Nachlass. Edited by Heinrich Weber with Richard Dedekind. 2nd ed. Leipzig: B. G. Teubner, 1892. Includes 'Fragmente philosophischen Inhalts' (from p. 509; section II 'Erkenntnisstheoretisches' from p. 521) and Dedekind, 'Bernhard Riemann's Lebenslauf' (from p. 539; text from p. 541 to p. 558). Internet Archive, gesammeltemathem00riemuoft (University of Toronto). https://archive.org/details/gesammeltemathem00riemuoft."
    url: "https://archive.org/details/gesammeltemathem00riemuoft"
    accessed: 2026-10-02
    reliability_note: "Scholarly edition; library scan. pp. 518, 519, 521, 541, 557 and 558 checked on the page images. Section start pages (509, 521, 539) are from the table of contents in the OCR text; only 521 and 541 were seen on images."
    source_quality: "scholarly edition or monograph"
    used_for: [identity, basics, childhood, worldview, heritage, timing, lane_b, collaborators]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "J J O'Connor and E F Robertson"
    citation: "O'Connor, J. J., and E. F. Robertson. \"Georg Friedrich Bernhard Riemann.\" MacTutor History of Mathematics, University of St Andrews. https://mathshistory.st-andrews.ac.uk/Biographies/Riemann/."
    url: "https://mathshistory.st-andrews.ac.uk/Biographies/Riemann/"
    accessed: 2026-10-02
    reliability_note: "Biography; cited by paragraph description."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, collaborators]
  - id: S3
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-10-02
    reliability_note: "Study's own roster; used only for rank, F and status."
    source_quality: "study roster"
    used_for: [identity, review]
  - id: S4
    type: secondary
    kind: "scholarly edition"
    author: "Richard Dedekind; trans. Roger Baker, Charles Christenson and Henry Orde"
    year: 2004
    citation: "Dedekind, Richard. \"The life of Bernhard Riemann.\" In Bernhard Riemann, Collected Papers, translated by Roger Baker, Charles Christenson and Henry Orde from Weber's 1892 Gesammelte mathematische Werke, 2nd ed. Heber City, UT: Kendrick Press, 2004. Internet Archive OCR: bernhard-riemann-collected-papers-volume-translated-by-roger-baker-2004-kendrick-press. Piety / daily self-examination closing the Lebenslauf at pp. 532–533 (Baker pagination)."
    url: "https://archive.org/details/bernhard-riemann-collected-papers-volume-translated-by-roger-baker-2004-kendrick-press"
    accessed: 2026-10-23
    reliability_note: "Scholarly English of Dedekind's Lebenslauf from the 1892 Werke. Translators omit the philosophical fragments (preface note: XVIII 'mechanism of the ear' and two philosophy fragments not translated). Used to corroborate the Dedekind piety / self-examination report for A, not as Riemann's own words."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview]
  - id: S5
    type: primary
    kind: other
    author: "Bernhard Riemann; trans. David Cherry"
    year: 1995
    citation: "Riemann, Bernhard. \"Philosophical Fragments.\" Translated by David Cherry. 21st Century Science & Technology, Winter 1995–96, pp. 50–ff. PDF: http://21sci-tech.com/articles/Winter_1995/Philosophical_Fragments.pdf (also Rising Tide Foundation reprint). First English of Fragmente philosophischen Inhalts from Weber/Dedekind Werke; antinomy Thesis and Naturwissenschaft passages at pp. 54–55."
    url: "http://21sci-tech.com/articles/Winter_1995/Philosophical_Fragments.pdf"
    accessed: 2026-10-23
    reliability_note: "Human English translation of the Nachlass fragments; only English found. Published in 21st Century Science & Technology (LaRouche-linked). Used as English check of S1 German wording for A Thesis and B Naturwissenschaft / concept-revision lines, not alone for lift or as a critical edition."
    source_quality: "other"
    used_for: [worldview]
  - id: S6
    type: secondary
    kind: "scholarly book"
    author: "Detlef Laugwitz; trans. Abe Shenitzer"
    year: 1999
    citation: "Laugwitz, Detlef. Bernhard Riemann 1826–1866: Turning Points in the Conception of Mathematics. Translated by Abe Shenitzer with the editorial assistance of the author. Basel: Birkhäuser, 1999. Discusses Dedekind piety / daily self-test (citing W. 557/558), the philosophical fragments, Herbart, and the relation of Christian faith to natural science."
    url: "https://link.springer.com/book/10.1007/978-0-8176-4777-3"
    accessed: 2026-10-23
    reliability_note: "Standard scholarly monograph. Read in PDF/OCR for the piety report and philosophy chapter; does not by itself settle whether the antinomy Thesis column is Riemann's settled view."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview, review]
---

# Bernhard Riemann

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter, like `[S1, p. 12]`.

## Summary

Georg Friedrich Bernhard Riemann (1826–1866), German mathematician, founded the theory of Riemann surfaces and Riemannian geometry and posed the Riemann hypothesis [S2]. The son of a Lutheran pastor, he kept a pious outlook all his life, serving his God "wenn auch nicht in derselben Form" (Dedekind) [S1, pp. 557–558; S4, pp. 532–533]; in an unpublished fragment he argued for a time-acting God who steers "Herzen und Geschicke der Menschen" alongside strict natural law [S1, p. 519; S5, pp. 54–55]. Deepen D1 (P47–P50): A 1 @ 0.5, scholarly_reconstruction, support single → corroborated (S1+S4+S5); B 4 @ 0.5, consistent_private_letters, support single → corroborated (S1+S5); primary_system BELOW_THRESHOLD (candidates CHRIST, CLTHEI; PANPSY stays a candidate); C, E below threshold; D UNKNOWN; mid_basin below threshold. Chart: faded hollow → faded filled (fill cue; darkness stays faded at 0.5).

## Life and work

Taught at home by his father, he went to school in Hanover and Lüneburg, entered Göttingen in theology in 1846, switched to mathematics, studied in Berlin, and returned to Göttingen, where he held Gauss's old chair from 1859 [S1, p. 541; S2]. He died of tuberculosis at Selasca on Lago Maggiore in 1866 [S1, pp. 557–558; S2].

## Contribution and impact

Thesis on complex functions (1851), the Riemann integral and the 1854 lecture on the foundations of geometry, abelian functions (1857) and the zeta paper (1859) [S2].

## Childhood and education

Second of six children in a parsonage; his father taught him almost alone and confirmed him at thirteen and a half [S1, p. 541].

## Adult working worldview

His notes treat natural science as grasping nature "durch genaue Begriffe", reworked whenever something unexpected occurs [S1, p. 521; S5, pp. 54–55]. A table of antinomies sets a time-acting God against a timeless providence [S1, pp. 518–519; S5, pp. 54–55]. Dedekind reports lifelong piety and daily self-examination before God [S1, pp. 557–558; S4, pp. 532–533].

## Heritage (context only)

Lutheran pastor's family in the Kingdom of Hanover [S1, p. 541; S2]. Context only.

## Timing

First lasting contribution 1851, at 25 [S2].

## Lane B notes (labeled belief model)

Everything in this section is Lane B: labeled belief, not a finding. Form partly present (concept systems [S1, p. 521]); circle partly present [S1, p. 519].

## Open questions

- Whether the Thesis column states his own view (Laugwitz S6 discusses but does not settle).
- Fuller family letters beyond Neuenschwander 1981 for CHRIST vs CLTHEI.
- Optional: Clifford Hypothesen English for published B on physical space.

## Research log

- 2026-10-02: Read MacTutor and the 1892 Werke on the Internet Archive (Toronto scan); checked pp. 518, 519, 521, 541, 557 and 558 on the page images (n-index = page + 15).
- 2026-10-02 (v8 method rulings): Reopened the fragments (pp. 507, 511, 517–519, 521) and the Lebenslauf p. 541 on the Werke scan to recheck B, the Erdseele passage and the single-source fields; searched the OCR text from p. 509 to p. 558 for revelation and scripture terms (D).
- 2026-10-02 (lens run 1): Reopened the 1892 Werke text (Internet Archive gesammeltemathem00riemuoft) at pp. 511, 517, 518–519 (antinomy table) and 521.
- 2026-10-23: Deepen D1 (queue #12). Baker Collected Papers 2004 archive OCR (S4): Dedekind Lebenslauf piety/self-examination pp. 532–533. Cherry Philosophical Fragments English (S5) pp. 54–55 for Thesis and Naturwissenschaft. Laugwitz Birkhäuser (S6) philosophy/piety. Neuenschwander CSHM 1981 letters mined (little religion). A/B support single → corroborated; chart fill hollow → filled. P47 labels. No fallacy_catalog (Jason 2026-10-23).
