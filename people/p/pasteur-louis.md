---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 9
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, third batch: physical science 1600–1950)"
  model_used: "Grok Bot executor agent; web search plus direct reads of the cited pages and library scans"
  collected_on: 2026-10-02
  last_updated: 2026-12-07
  change_log:
    - {date: 2026-12-07, by: "Grok Bot", summary: "Schema 1.4: contribution.primary_domain, contribution.era_bucket, and religion_conformity filled from the unmerged drafts (#6, #7, #8). Lane A labels only. LIO scores unchanged."}
    - {date: 2026-10-25, by: "Grok Bot", summary: "Perpetual deepen: A_locus support single→corroborated (P48) via René Dubos 1950 Free Lance of Science (S10) quoting Sur la Vie 'God as author of life' agreeing with Œuvres VII S8. B already corroborated. Certainty stays 0.5 (named Infinite alt in rationale). Chart cue: faded hollow→faded filled. No fallacy_catalog; no figures/."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Record created (third batch, RUNBOOK §1 order). Basics from Britannica (Ullmann; opening, 'Research career', 'Spontaneous generation', 'Vaccine development') and the ENS portrait page. Worldview from his Académie française reception speech of 27 April 1882, read in the 1882 Calmann Lévy printing (Wellcome Collection scan; pp. 3–4, 20, 23–24, 26 checked on the page images) and compared with the Académie française's own online text. primary_system BELOW_THRESHOLD (CHRIST considered). B 4 (0.7), D 2 (0.7); A, C, E BELOW_THRESHOLD; mid_basin BELOW_THRESHOLD. Not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Decision P9: death place now Marnes-la-Coquette (the Villeneuve-l'Étang estate) at 0.5, with Saint-Cloud as the alternative (new source S6, EPHE prosopography; certainty 0.7 → 0.5 because the sources name different communes); era 1750 to 1849 applied literally from 1848, boundary noted (unchanged); French spiritualism recorded as a named candidate without a code. No worldview score changed. Schema 1.1 → 1.2."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Lens audit, batch 3. #84 (run 2): B_cause 4 at 0.7 (written_profession) → 4 at 0.5 (scholarly_reconstruction): his own words on nature (pp. 3–4) support the named alternative 3, and the 4 rests on a passage about method (p. 4) and Britannica's account of his working science, the evidence Bohr, Chandrasekhar and Dirac score at 0.5 (§3 same pattern); 3 stays named. mid_basin unchanged (BELOW_THRESHOLD, A not scored). Death place (both runs: holds at 0.5): the uncited phrases 'the form most sources use' and 'the estate adjoins the Saint-Cloud park' were removed; a cited line now gives the Saint-Cloud link (new S7, Inventaire général du patrimoine culturel, Île-de-France: part of the Villeneuve-l'Étang park was incorporated into the national domain of Saint-Cloud in 1895); S6 (EPHE) noted as not independent of S2 (it lists the ENS portrait among its sources). Value and certainty unchanged (v8's pick, P9). Not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Stage 3 lens-audit rulings applied to the batch's other records (OPEN_DECISIONS P14–P28, v8's picks, 2026-10-02). Schema 1.2 → 1.3. One reliable source caps a fact at 0.7; derived fields take the lowest certainty of their inputs; BELOW_THRESHOLD vs UNKNOWN per P19; kind lists (P21: research institute, school stage and run_by, scholarly edition); Britannica Top Questions cites removed (P26). Full before → after list: reports/stage3_rulings_changes.csv. Not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "P30 rule 5 age sweep: ages recomputed as event year − birth year, with no month adjustment (scripts/recompute_ages.py; every change is in reports/p30_age_changes.csv). No other value changed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Span alignment (P29, P30 and its addendum): timing.major_work_period checked, 1848–1885 unchanged; worldview.working_years 1847–1895 → 1848–1885, equal to the span (P30 addendum f); evidence for every headline value checked against the span; no value or certainty changed. Listed in reports/p30_span_alignment.csv. Not reviewed."}
    - {date: 2026-10-08, by: "Grok Bot", summary: "Lens audit of batch C (dd91009), ruling R1, logged as P35 (v8's pick): B_cause 4 → 3 at 0.5, alternative 4, because B rests on his working science (Britannica's account); his own speech leans to 3 anyway. No other value changes; mid_basin unchanged."}
    - {date: 2026-10-24, by: "Grok Bot", summary: "Deepen pass D1 (queue #113 / F4 rank 114). Goals: score A if clear locus; lift B to 0.7 if own-voice P16. Read Œuvres de Pasteur vol. 7 Mélanges (IA oeuvresp07pastuoft / uvresdepasteur0007past OCR; S8) and Life of Pasteur (Gutenberg #60956) for leads only. Dual bio: Britannica (S1) + Wikipedia EN (S9) (P50). P47 source_quality on S1–S9. A BELOW→0 @0.5 support single (S8): Favé letter 22 Mar 1863 'Dieu a placé dans les êtres les plus infimes de la création' (p. 8–9, inédite) + Minister note Apr 1862 'propriétés admirables que Dieu leur a départies' (p. 6) + Sur la Vie MS 'Dieu comme auteur de la vie' stake vs spontaneous generation (p. 29); named alt 2 from 1882 Infinite-as-idea / dieu intérieur (S3). B 3 @0.5 scholarly_reconstruction→3 @0.7 written_profession support corroborated (S8+S3): own-voice lawful nature — Bernard eulogy 'harmonie inconnue des lois de l'univers' (p. 285), Sur la Vie 'lois de son développement' (p. 29), Minister 'lois de la permanence de la vie' (pp. 5–6), speech lean (S3); alt 4 kept (no stated no-exception; P35/P16). C UNKNOWN→BELOW (Arbois 1874 affirms immortal soul vs néant, pp. 294–295, but no reward/punishment ledger). D 2 @0.7 support single (S3). E BELOW; mid_basin BELOW (A at 0.5 fails P4 0.7 bar). primary BELOW unchanged (spiritualisme still no system file). first_evidence_of_lio_type_views 1882→1862. Chart-moving NO: A 0.5 < 0.7. Correspondance (Gallica) and Geison 1995 unread. No fallacy_catalog. No figures/. Draft, not reviewed."}

identity:
  id: pasteur-louis
  display_name: "Louis Pasteur"
  roster:
    canonical_name: "Louis Pasteur"
    rank: 114
    F: 4
    models: [Claude, DeepSeek, Gemini, Grok]
    band: "core (3–4)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Louis Pasteur", certainty: 1.0, cites: [{source: S1, locator: "opening"}, {source: S2, locator: "paragraph 1"}], how_known: "Two sources."}
  native_name: {value: "Louis Pasteur (French)", certainty: 1.0, cites: [{source: S3, locator: "title page"}], how_known: "Same spelling in French."}
  aliases:
    - {name: "Pasteur-Louis", kind: "roster alias"}

basics:
  birth:
    date: {value: "1822-12-27", calendar: gregorian, certainty: 1.0, cites: [{source: S1, locator: "opening"}, {source: S2, locator: "paragraph 1 (year)"}], how_known: "Britannica gives the day; ENS agrees on the year and place."}
    place: {value: "Dole, Jura", modern_name: "Dole, Jura, France", polity_then: "Kingdom of France", certainty: 1.0, cites: [{source: S1, locator: "opening"}, {source: S2, locator: "paragraph 1"}], how_known: "Two sources agree."}
  death:
    date: {value: "1895-09-28", calendar: gregorian, certainty: 1.0, cites: [{source: S1, locator: "opening; 'Vaccine development'"}, {source: S2, locator: "death paragraph"}], how_known: "Two sources agree."}
    place: {value: "Marnes-la-Coquette (the Villeneuve-l'Étang estate)", modern_name: "Marnes-la-Coquette, Hauts-de-Seine, France", polity_then: "French Third Republic", certainty: 0.5, cites: [{source: S2, locator: "death paragraph ('Marnes-la-Coquette')"}, {source: S6, locator: "'Décès' line ('Villeneuve-l'Etang (act. Marnes-la-Coquette, France)')"}, {source: S7, locator: "Historique ('Pasteur y mourut en 1895'; 'En 1895, le parc est partiellement intégré au domaine national de Saint-Cloud')"}], how_known: "ENS gives Marnes-la-Coquette; the EPHE notice gives the estate, Villeneuve-l'Étang, 'act. Marnes-la-Coquette', but EPHE lists the ENS portrait among its sources, so it does not independently confirm S2. Britannica gives Saint-Cloud and does not say why. The Île-de-France heritage inventory (S7) records that Pasteur died in 1895 at the Villeneuve-l'Étang farm given to him in 1884, and that in 1895 the estate's park was partly incorporated into the national domain of Saint-Cloud, so the estate borders the Saint-Cloud domain; that is the likely reason for Britannica's form (coder's inference). Reliable sources name different communes, so 0.5 with the alternative (CODING_GUIDE §3). Value chosen by decision P9 (2026-10-02).", alternatives: [{value: "Saint-Cloud", cites: [{source: S1, locator: "opening ('Saint-Cloud')"}], note: "Britannica's form; the estate's park was partly joined to the national domain of Saint-Cloud in 1895 (S7, Historique)."}]}
  first_lasting_contribution_year: {value: 1848, certainty: 0.5, cites: [{source: S1, locator: "'Research career', paragraph 2"}], how_known: "Molecular asymmetry, which Britannica places 'soon after graduating' (doctorate 1847, Dijon post 1848) without a year; 1848 is the coder's dating."}
  era_bucket: {value: "1750 to 1849", certainty: 0.5, cites: [{source: S1, locator: "'Research career'"}], how_known: "P2 applied literally to the recorded first_lasting_contribution_year (1848), as decision P9 (2026-10-02) directs; the certainty follows the year's 0.5. He is on the boundary: a first lasting contribution dated 1850 or later (for example the 1857 germ theory of fermentation) would give 1850 to 1949. Membership in the 1600–1950 pool is not affected either way."}
  region_of_birth: {value: "Western Europe", certainty: 1.0, cites: [{source: S1, locator: "opening"}], how_known: "France is Western Europe in data/reference/regions.csv (P3)."}
  region_of_work: {value: "Western Europe", certainty: 0.7, cites: [{source: S1, locator: "'Research career'"}], how_known: "Strasbourg, Lille and Paris."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "As the sources record it."}
  languages_of_work: {value: [French], certainty: 1.0, cites: [{source: S3, locator: "title page"}], how_known: "His works and speeches are in French."}
  occupations: {value: [chemist, microbiologist, "university professor", "institute director"], certainty: 1.0, cites: [{source: S1, locator: "opening; 'Research career'"}, {source: S2, locator: "paragraphs 1–3"}], how_known: "Two sources."}

contribution:
  primary_domain: biology
  era_bucket: 19c
  fields: {value: [chemistry, microbiology, immunology], certainty: 1.0, cites: [{source: S1, locator: "opening; 'Vaccine development'"}, {source: S2, locator: "paragraphs 2–5"}], how_known: "Two sources."}
  lasting_original_contributions:
    - {value: "Molecular asymmetry (optical isomerism of tartrates), the foundation of stereochemistry", year: "c. 1848", kind: discovery, lasting: "foundation of stereochemistry", certainty: 0.7, cites: [{source: S1, locator: "'Research career', paragraph 2"}], how_known: "Britannica; year is the coder's dating."}
    - {value: "Germ theory of fermentation; aerobic and anaerobic life", year: "1857–1861", kind: theory, lasting: "basis of microbiology", certainty: 1.0, cites: [{source: S1, locator: "'Research career', paragraphs 4–5"}, {source: S2, locator: "paragraph 2"}], how_known: "Two sources."}
    - {value: "Experimental refutation of spontaneous generation (swan-neck flasks)", year: "1859–1864", kind: discovery, lasting: "grounded sterile technique and bacteriology", certainty: 1.0, cites: [{source: S1, locator: "'Spontaneous generation', paragraph 1"}, {source: S3, locator: "pp. 3–4"}], how_known: "Britannica and his own account."}
    - {value: "Pasteurization", year: "1863–1865", kind: invention, lasting: "in universal use", certainty: 1.0, cites: [{source: S1, locator: "'Research career'"}, {source: S2, locator: "pasteurization paragraph (1865 patent)"}], how_known: "Two sources."}
    - {value: "Attenuated vaccines (chicken cholera, anthrax, rabies) and the general principle of vaccination", year: "1879–1885", kind: method, lasting: "foundation of immunology", certainty: 1.0, cites: [{source: S1, locator: "'Vaccine development'"}, {source: S2, locator: "vaccination paragraph"}], how_known: "Two sources."}
  evidence_of_impact:
    - {value: "Some 30 institutes and many hospitals, schools and streets bear his name", kind: "named after them", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "Britannica."}
  major_works:
    - {value: "Discours de réception à l'Académie française (eulogy of Littré)", year: 1882, kind: "other", certainty: 1.0, cites: [{source: S3, locator: "title page"}], how_known: "Library scan of the 1882 printing."}
  honours:
    - {value: "Elected to the Académie des sciences", year: 1862, certainty: 0.7, cites: [{source: S1, locator: "'Spontaneous generation', paragraph 2"}], how_known: "Britannica."}
    - {value: "Elected to the Académie française (seat of Littré)", year: 1882, certainty: 1.0, cites: [{source: S1, locator: "'Vaccine development'"}, {source: S4, locator: "page heading"}], how_known: "Two sources."}
    - {value: "Legion of Honour", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "Britannica (no year given)."}
  definition_fit: {value: "clearly meets", rationale: "Founder of medical microbiology.", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "Sources agree."}

childhood:
  family_religion: {value: "Catholic", certainty: 0.7, cites: [{source: S9, locator: "'Early life and education'"}], how_known: "Wikipedia EN; practice detail not in sources read."}
  family_religious_practice: {value: TODO}
  parents_and_household:
    - {value: "Father, Jean-Joseph Pasteur, tanner and decorated sergeant major of the Napoleonic Wars", name: "Jean-Joseph Pasteur", role: father, certainty: 0.7, cites: [{source: S1, locator: "'Early education'"}], how_known: "Britannica."}
  household_circumstances: {value: "Tanner's family; the family moved from Dole to Arbois", certainty: 0.7, cites: [{source: S1, locator: "'Early education'; opening"}], how_known: "Britannica."}
  schooling:
    - {value: "Primary school, Arbois", stage: "elementary school", years: TODO, certainty: 0.7, cites: [{source: S1, locator: "'Early education'"}], how_known: "Britannica; nearest stage."}
    - {value: "Collège royal (lycée), Besançon: bachelier ès lettres 1840; bachelier ès sciences 1842 (Besançon per Britannica, Dijon per ENS)", stage: "grammar or secondary school", years: "–1842", certainty: 0.7, cites: [{source: S1, locator: "'Early education'"}, {source: S2, locator: "paragraph 1"}], how_known: "Two sources, which differ on where the science degree was taken."}
    - {value: "École normale supérieure, Paris (entered 1843; licence 1845; doctorate 1847), assistant to Dumas", stage: university, years: "1843–1847", certainty: 1.0, cites: [{source: S1, locator: "'Research career', paragraph 1"}, {source: S2, locator: "paragraph 1"}], how_known: "Two sources."}
  early_mathematics: {value: TODO}
  early_geometric_style_reasoning: {value: TODO}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: [French], certainty: 0.7, cites: [{source: S1, locator: "'Early education'"}], how_known: "Jura family."}
  notable_events:
    - {value: "Pastels and portraits of his parents and friends made at 15, later kept at the Pasteur Institute museum", year: "c. 1838", certainty: 0.7, cites: [{source: S1, locator: "'Early education'"}], how_known: "Britannica."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1848–1885", certainty: 0.7, cites: [{source: S1, locator: "'Research career' to 'Vaccine development'"}], how_known: "Equal to timing.major_work_period (P30 addendum f; span check 2026-10-02). Was 1847–1895: From his doctorate to his death."}
  nominal_affiliations: []
  self_described_science_religion_relation:
    value: "Two orders kept apart: experimental science 'jamais [...] ne fait intervenir la considération de l'essence des choses, de l'origine du monde et de ses destinées' and has nothing to learn from metaphysics; but the questions of God and the soul seem to him 'd'essence éternelle', and the notion of the infinite, which imposes itself and is incomprehensible, puts 'le surnaturel [...] au fond de tous les cœurs'."
    certainty: 1.0
    cites: [{source: S3, locator: "pp. 20, 23–24"}]
    how_known: "His own public speech, read in the 1882 printing (library scan) and matching the Académie française's online text."
  primary_system:
    value: BELOW_THRESHOLD
    cites: [{source: S3, locator: "pp. 3–4, 20, 23–26"}]
    how_known: "The speech defends 'la doctrine spiritualiste' and the reality of the infinite against positivism, treats the idea of God as 'une forme de l'idée de l'infini' whatever its name ('Brahma, Allah, Jéhova ou Jésus'), and counts the 'vertus de l'Évangile' as one ideal among four. It affirms the supernatural infinite but no particular doctrine of God, so no system file fits at 0.5."
    note: "Candidates: CHRIST (draft) and IDEAL (stub). Named candidate without a code: French spiritualism (spiritualisme, Victor Cousin's school: God, the soul, freedom), which the 1882 speech defends by name ('la doctrine spiritualiste', S3, pp. 3–4). It has no system file; under decision S4 it cannot be coded in v8, and decision P9 (2026-10-02) lists it in systems/README.md under 'Systems to consider'. Œuvres VII adds creator-agent language and immortal-soul affirmation but still no particular doctrine of God at 0.5. Correspondance (Gallica) and Geison 1995 remain open."
  secondary_system: {value: UNKNOWN, how_known: "No second system in what was read."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Leading candidate, not coded (BELOW_THRESHOLD): 'idéal des vertus de l'Évangile' (S3, p. 26), admiration for the 'fervente catholique' Mme Littré (S3, p. 26), Catholic birth family (S9), and creator-agent language in Œuvres VII (S8). The speech's God is still any name for the infinite (S3, p. 24). Notre-Dame funeral (S1) is not his act. CHRIST is a draft system file.", cites: [{source: S3, locator: "pp. 24, 26"}, {source: S8, locator: "pp. 6, 8–9"}, {source: S9, locator: "'Early life and education'; 'Faith and spirituality'"}]}
    - {code: IDEAL, reason: "Considered: the 'conception de l'idéal' as a 'reflet de l'infini' and the ideals as a 'dieu intérieur' (pp. 24, 26). Not coded: the speech is not a philosophical idealism about mind and world. IDEAL is a stub system file (flag).", cites: [{source: S3, locator: "pp. 24, 26"}]}
    - {code: DEISM, reason: "Rejected: Œuvres VII has creator-agent language but no design argument from the world and no rejection of revelation; DEISM is a draft.", cites: [{source: S3, locator: "pp. 23–24"}, {source: S8, locator: "pp. 6, 8–9, 29"}]}
  lio_axes:
    A_locus:
      value: 0
      basis: consistent_private_letters
      certainty: 0.5
      support: corroborated
      cites: [{source: S8, locator: "pp. 6, 8–9, 29"}, {source: S10, locator: "pp. 395–396 (English of Sur la Vie: 'God as author of life would then no longer be needed')"}]
      how_known: "Two private/official texts in Œuvres VII (Favé letter 1863; Minister note 1862) plus an unpublished Sur la Vie MS name God as agent who places or bestows properties in creation and as 'auteur de la vie'. Perpetual deepen 2026-10-25: René Dubos 1950 (S10) independently quotes the same Sur la Vie Author-of-life line in English — scholarly secondary agreeing with primary → corroborated (P48). Named alternative from the 1882 speech (Infinite-as-idea, S3) keeps certainty at 0.5."
      rationale: "Leans to the transcendent-person / creator pole. Own voice: 'Dieu a placé dans les êtres les plus infimes de la création des propriétés extraordinaires' (Favé, 22 Mar 1863, S8 pp. 8–9; letter inédite printed in the Œuvres); microbes act 'grâce aux propriétés admirables que Dieu leur a départies' (Minister note, Apr 1862, S8 p. 6); if spontaneous generation succeeded, 'Dieu comme auteur de la vie devient inutile' (Sur la Vie, undated MS, S8 p. 29). God is an agent outside the organisms who authors life and confers properties — not identified with Nature. Named alternative: 2, because the 1882 reception speech treats 'L'idée de Dieu' as 'une forme de l'idée de l'infini' and enthousiasme as 'un dieu intérieur' (S3, pp. 24, 26), which undercuts a clear personal-transcendent locus and could support a mixed reading. Not 4: no God=Nature circle (S6 two-part test fails). Certainty 0.5: private documents (Favé and Sur la Vie inédits; Minister note published only posthumously) plus the contested Infinite reading."
    B_cause:
      value: 3
      basis: written_profession
      certainty: 0.7
      support: corroborated
      cites: [{source: S8, locator: "pp. 5–6, 29, 285"}, {source: S3, locator: "pp. 3–4, 20"}]
      how_known: "Own published and manuscript statements on lawful nature (P16) in Œuvres VII, corroborated by the 1882 speech lean. Named alternative 4 keeps certainty at 0.7. Independent source ids S8+S3 → corroborated (P48)."
      rationale: "Scored on his account of nature (P6). Own-voice P16 beyond working science: the matter of living beings returns to its sources 'sans autre terme que celui qui peut être dans les desseins de la création et dans l'harmonie inconnue des lois de l'univers' (Claude Bernard eulogy, Moniteur 1867, S8 p. 285); the germ 'obéir aux lois de son développement' and vital acts are 'phénomènes physiques et chimiques' whose succession is a law (Sur la Vie, S8 p. 29); destruction and return of organic matter is 'dans les lois de la permanence de la vie à la surface de la terre' (Minister note, Apr 1862, S8 pp. 5–6). The 1882 speech leans the same way (life never shown as a product of the forces that govern matter; experimental method free of metaphysical prejudice, S3 pp. 3–4, 20). No miracle, petition or exemption in his account of nature. So 3. Named alternative: 4, if a statement of his own shows no exception (P35 still bars scoring 4 from working science alone; the new statements affirm lawful order without a no-exception claim). 'Desseins de la création' is creation-edge language like Faraday's creation-of-force limit, not a stated in-nature miracle exemption."
    C_ledger: {value: BELOW_THRESHOLD, how_known: "Arbois prize speech (8 Aug 1874) affirms 'l'âme est immortelle' against the materialist 'La mort, c'est le néant!' (S8, pp. 294–295), and the 1882 speech names the soul's 'hautes préoccupations' (S3, p. 20), but nothing read states reward or punishment of persons (C's scale). Evidence bears on personal afterlife only indirectly for the ledger → BELOW (P19), not UNKNOWN."}
    D_authority:
      value: 2
      basis: written_profession
      certainty: 0.7
      support: single
      cites: [{source: S3, locator: "pp. 4, 20, 23–24"}]
      how_known: "His own public speech; a named alternative, so 0.7. Single source id → single (P48)."
      rationale: "Two domains, each with its own authority, so D 2 (same-pattern rule). Experimental science 'n'aurait rien à apprendre d'aucune spéculation métaphysique' and never considers the essence of things or the origin and destiny of the world (p. 20); but no discovery 'philosophique ou scientifique' can remove the questions of God and the soul (p. 20), and before the infinite 'il faut demander grâce à sa raison' (p. 24). Named alternative: 3, because the second domain is reached by reason's own question ('Qu'y a-t-il au delà ?', p. 23), not by revelation, which the speech never invokes. Arbois 1874 likewise separates free scientific inquiry from faith's supernatural word (S8, pp. 293–295) but does not change the two-domain reading."
    E_scope: {value: BELOW_THRESHOLD, how_known: "Scored on the world's order (P7). Nothing read addresses favour for a group in events. That 'tous les hommes sont égaux' before the infinite (p. 25) concerns human dignity and the moral community, which belongs on C, not E."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A_locus is 0 at 0.5 and B_cause is 3 at 0.7; the P4 mid-basin test needs both at certainty ≥ 0.7, so A fails the bar → BELOW_THRESHOLD."}
  statements:
    - text: "Je serai peu à peu en mesure de démontrer ce que j'ai pressenti [...], que Dieu a placé dans les êtres les plus infimes de la création des propriétés extraordinaires qui en font les agents de la destruction de tout ce qui a cessé de vivre."
      cites: [{source: S8, locator: "pp. 8–9"}]
      date: "1863-03-22"
      context: "Letter to Colonel Favé from the École Normale; editor marks the letter inédite."
      axes: [A_locus]
      kind: "private letter"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-10-24
    - text: "De petits êtres microscopiques sont les agents cachés de ce phénomène naturel, grâce aux propriétés admirables que Dieu leur a départies."
      cites: [{source: S8, locator: "p. 6"}]
      date: "1862-04"
      context: "Note to the Minister on the physiological role of the infinitely small."
      axes: [A_locus, B_cause]
      kind: "document in own hand"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-10-24
    - text: "Dieu comme auteur de la vie devient inutile. La matière le remplace. Dieu ne serait plus invoqué que comme auteur des mouvements des mondes dans l'univers."
      cites: [{source: S8, locator: "p. 29"}]
      context: "Undated manuscript note [Sur la Vie] on what spontaneous generation would imply for God as author of life."
      axes: [A_locus]
      kind: "unpublished manuscript"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-10-24
    - text: "toute cette matière, après avoir satisfait aux mystérieux phénomènes de la vie et de la pensée, retourne, sous les formes les plus simples, à ses sources premières, d'où elle sort de nouveau pour rentrer dans un cercle pareil, et toujours ainsi, sans autre terme que celui qui peut être dans les desseins de la création et dans l'harmonie inconnue des lois de l'univers."
      cites: [{source: S8, locator: "p. 285"}]
      date: "1867-11-07"
      context: "Notice on Claude Bernard (Moniteur universel); Pasteur describing the chemical statics of living beings."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-10-24
    - text: "Est-ce qu'au chevet de l'être aimé que la mort vient de frapper vous ne sentez pas au dedans de vous quelque chose qui vous crie que l'âme est immortelle? C'est insulter au cœur de l'homme que de dire avec le matérialiste : «La mort, c'est le néant!»"
      cites: [{source: S8, locator: "pp. 294–295"}]
      date: "1874-08-08"
      context: "Prize-day speech at the collège d'Arbois; against free-thought materialism."
      axes: [C_ledger]
      kind: "written profession (public)"
      verified_against: "archive scan (OCR only)"
      verified_on: 2026-10-24
    - text: "En prouvant que, jusqu'à ce jour, la vie ne s'est jamais montrée à l'homme comme un produit des forces qui régissent la matière, j'ai pu servir la doctrine spiritualiste fort délaissée ailleurs, mais assurée du moins de trouver dans vos rangs un glorieux refuge."
      cites: [{source: S3, locator: "pp. 3–4"}]
      date: "1882-04-27"
      context: "Opening of his reception speech at the Académie française, on what his work on the origin of microscopic life had served."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-10-02
    - text: "Admirable et souveraine méthode, qui a pour guide et pour contrôle incessant l'observation et l'expérience, dégagées, comme la raison qui les met en œuvre, de tout préjugé métaphysique; méthode si féconde que des intelligences supérieures, éblouies par les conquêtes que lui doit l'esprit humain, ont cru qu'elle pouvait résoudre tous les problèmes."
      cites: [{source: S3, locator: "p. 4"}]
      date: "1882-04-27"
      context: "On the experimental method of Galileo, Pascal and Newton; the next sentence says Littré shared 'cette illusion'."
      axes: [B_cause, D_authority]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-10-02
    - text: "Quant à moi, qui juge que les mots progrès et invention sont synonymes, je me demande au nom de quelle découverte nouvelle, philosophique ou scientifique, on peut arracher de l'âme humaine ces hautes préoccupations. Elles me paraissent d'essence éternelle, parce que le mystère qui enveloppe l'univers et dont elles sont une émanation est lui-même éternel de sa nature."
      cites: [{source: S3, locator: "p. 20"}]
      date: "1882-04-27"
      context: "After describing Littré's positivist refusal to consider 'ni de Dieu, ni de l'âme'."
      axes: [D_authority]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-10-02
    - text: "La science expérimentale est essentiellement positiviste en ce sens que, dans ses conceptions, jamais elle ne fait intervenir la considération de l'essence des choses, de l'origine du monde et de ses destinées. Elle n'en a nul besoin. Elle sait qu'elle n'aurait rien à apprendre d'aucune spéculation métaphysique."
      cites: [{source: S3, locator: "p. 20"}]
      date: "1882-04-27"
      context: "Distinguishing the experimental method from Comte's system."
      axes: [D_authority]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-10-02
    - text: "Celui qui proclame l'existence de l'infini, et personne ne peut y échapper, accumule dans cette affirmation plus de surnaturel qu'il n'y en a dans tous les miracles de toutes les religions; car la notion de l'infini a ce double caractère de s'imposer et d'être incompréhensible."
      cites: [{source: S3, locator: "pp. 23–24"}]
      date: "1882-04-27"
      context: "On 'la grande et visible lacune' of positivism: it ignores the notion of the infinite."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-10-02
    - text: "Par elle, le surnaturel est au fond de tous les cœurs. L'idée de Dieu est une forme de l'idée de l'infini. Tant que le mystère de l'infini pèsera sur la pensée humaine, des temples seront élevés au culte de l'infini, que le Dieu s'appelle Brahma, Allah, Jéhova ou Jésus."
      cites: [{source: S3, locator: "p. 24"}]
      date: "1882-04-27"
      context: "Continuing on the notion of the infinite. The 1882 printing has 'Jéhova'; the Académie française's online text has 'Jehova'."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-10-02
  changes_over_life: []
  coder_notes: "CHRIST and DEISM are drafts; IDEAL is a stub system file (flag). The Faraday anecdote in the speech (S3, p. 20) reports Faraday's words and is not scored as Pasteur's view. Not used: 'Plus je sais, plus ma foi est celle du paysan breton' and 'The more I study nature, the more I stand amazed at the work of the Creator' — Wikipedia and Pasteur Vallery-Radot treat the Breton line as apocryphal (S9 'Faith and spirituality'); Literary Digest attributions not traced to a primary. Vallery-Radot's 'absolute faith in God and in Eternity' (Life of Pasteur) is biographer narration of the last weeks, not scored for A. Renan's reply is not Pasteur's view. changes_over_life is empty: no dated change in what was read."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "French (Jura artisan family)", certainty: 0.7, cites: [{source: S1, locator: "'Early education'"}], how_known: "Britannica."}
  religious_heritage_by_birth: {value: "Catholic family", certainty: 0.7, cites: [{source: S9, locator: "'Early life and education': 'born ... to a Catholic family'"}], how_known: "Wikipedia EN (dual bio, P50); practice not stated."}
  baptism_or_initiation: {value: TODO}
  childhood_catechism: {value: TODO}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1848–1885", certainty: 0.7, cites: [{source: S1, locator: "'Research career' to 'Vaccine development'"}], how_known: "Molecular asymmetry to the rabies vaccine."}
  age_at_first_lasting_contribution: {value: 26, certainty: 0.5, cites: [{source: S1, locator: "'Research career'"}], how_known: "Computed from the coder's 1848. P30 (rule 5): 1848 − 1822 = 26, with no month adjustment; was 25 until the P30 age sweep (2026-10-02)."}
  first_evidence_of_lio_type_views: {value: "Note to the Minister on the role of the infinitely small (lois de la permanence de la vie)", year: 1862, certainty: 0.7, cites: [{source: S8, locator: "pp. 5–6"}], how_known: "Earliest dated own-voice statement now used for a scored LIO axis at 3 or 4 (B_cause). Favé letter is 1863; Arbois speech 1874; Académie speech 1882."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1862–1882 statements fall inside the 1848–1885 major-work span.", certainty: 0.7, cites: [{source: S8, locator: "pp. 5–6"}, {source: S3, locator: "p. 3"}], how_known: "Dates of the statements used for B and A."}
  worldview_during_major_work: {value: TODO}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "He describes his method as experiment and observation with hypotheses held 'sous la réserve d'un sévère contrôle' (S3, pp. 20–21), not deduction from definitions.", certainty: 0.5, cites: [{source: S3, locator: "pp. 20–21"}], how_known: "Coder's reading."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "'Early education'"}], how_known: "Nothing on method in childhood."}
  circle_present: {value: "no", rationale: "The infinite is 'surnaturel' and incomprehensible (S3, pp. 23–24), not identified with Nature.", certainty: 0.5, cites: [{source: S3, locator: "pp. 23–24"}], how_known: "Coder's reading of one speech."}
  reading: "As belief, not finding: form absent (experimental method), circle absent (a supernatural infinite). The record does not test H1."
  notes: ""

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: other_stated
    detail: "Public 1882 speech: he served 'la doctrine spiritualiste' (S3, pp. 3–4). 1874 Arbois speech affirms an immortal soul (S8). No adult church roll; Catholic birth is heritage."
    cites: [{source: S3, locator: "pp. 3–4"}]
  conformity_pressure:
    level: unknown
    evidence: "The file does not document a sanction for religious dissent."
  practice_gap:
    gap: aligned
    evidence: "S3 and the Arbois speech (S8, pp. 294–295) match that stance. S8 p. 29 states what spontaneous generation would imply, not a denial."
    cites: [{source: S3, locator: "pp. 3–4"}]
institutions:
  - {value: "University of Strasbourg", role: "professor of chemistry", years: "1849–1854", kind: university, certainty: 0.7, cites: [{source: S1, locator: "'Research career', paragraph 1"}], how_known: "Britannica; end year from the 1854 Lille appointment."}
  - {value: "University of Lille", role: "professor of chemistry and dean of the science faculty", years: "1854–1857", kind: university, certainty: 1.0, cites: [{source: S1, locator: "'Research career', paragraph 3"}, {source: S2, locator: "paragraph 2"}], how_known: "Two sources."}
  - {value: "École normale supérieure", role: "administrator and director of scientific studies; laboratory of physiological chemistry", years: "1857–1867", kind: university, certainty: 1.0, cites: [{source: S1, locator: "'Research career', paragraph 4"}, {source: S2, locator: "paragraphs 2–3"}], how_known: "Two sources."}
  - {value: "Sorbonne", role: "professor of chemistry", years: "1867–", kind: university, certainty: 0.7, cites: [{source: S1, locator: "'Spontaneous generation', paragraph 3"}], how_known: "Britannica."}
  - {value: "Académie des sciences", role: member, years: "1862–1895", kind: "academy or learned society", certainty: 0.7, cites: [{source: S1, locator: "'Spontaneous generation', paragraph 2"}], how_known: "Britannica."}
  - {value: "Académie française", role: member, years: "1881–1895", kind: "academy or learned society", certainty: 0.7, cites: [{source: S4, locator: "page heading"}, {source: S1, locator: "'Vaccine development'"}], how_known: "Received 1882; election year 1881 is general knowledge (flag)."}
  - {value: "Institut Pasteur, Paris", role: "founder and director", years: "1888–1895", kind: "research institute", certainty: 0.7, cites: [{source: S1, locator: "'Vaccine development' (inaugurated 14 Nov 1888)"}], how_known: "Britannica gives the inauguration; his directorship is general knowledge (flag)."}
collaborators:
  - {value: "Jean-Baptiste Dumas", relation: teacher, note: "lecturer at the ENS; Pasteur was his assistant; later urged the silkworm work", certainty: 0.7, cites: [{source: S1, locator: "'Research career', paragraph 1; 'Spontaneous generation', paragraph 2"}], how_known: "Britannica (two passages)."}
  - {value: "Robert Koch", roster_id: koch-robert, relation: "rival or critic", note: "independent proof of the anthrax bacillus", certainty: 0.7, cites: [{source: S1, locator: "'Vaccine development', paragraph 3"}], how_known: "Britannica describes parallel work; the rivalry is general knowledge (flag)."}
  - {value: "Émile Littré", relation: other, note: "predecessor in his Académie française seat; the reception speech is his eulogy and a critique of his positivism", certainty: 1.0, cites: [{source: S3, locator: "pp. 4–26"}], how_known: "The speech."}
  - {value: "Ernest Renan", relation: other, note: "replied to his reception speech", certainty: 1.0, cites: [{source: S3, locator: "title page"}], how_known: "The 1882 printing includes Renan's reply."}

review:
  roster_status_reason: {value: "Core in v8 (F 4: Claude, DeepSeek, Gemini, Grok); field tie across models.", certainty: 0.7, cites: [{source: S5, locator: "roster.csv, rank 114"}], how_known: "Study roster."}
  controversies: []
  data_quality_flags:
    - "Death place differs: Marnes-la-Coquette (ENS; EPHE: Villeneuve-l'Étang estate) vs Saint-Cloud (Britannica, which gives no reason; S7 shows the estate's park was partly joined to the Saint-Cloud national domain in 1895). EPHE lists the ENS portrait among its sources, so S6 is not independent of S2. Value Marnes-la-Coquette at 0.5 with Saint-Cloud as the alternative (decision P9)."
    - "first_lasting_contribution_year 1848 is the coder's dating, on the era-bucket boundary (1849/1850); era applied literally from 1848 (decision P9)."
    - "The ENS page says pasteurization came from a request of 'Napoléon Bonaparte'; Britannica says Napoleon III. The ENS slip is not used."
    - "Small differences between the 1882 printing and the Académie française web text ('Jéhova'/'Jehova'; in the Faraday quotation 'joies'/'voies'); quotations follow the 1882 printing."
  open_questions:
    - "Read Correspondance de Pasteur (ed. Pasteur Vallery-Radot; Gallica vols I–IV) for further private God-locus letters that could raise A above 0.5 or corroborate A (P48)."
    - "Geison, The Private Science of Louis Pasteur (1995; IA privatescienceof0000geis), unread this pass."
    - "Trace the Académie de Médecine 'two men in each of us' / immortal-force passage (quoted in Life of Pasteur) to a primary printing for C or A."
    - "Family religious practice beyond Wikipedia's Catholic birth family (S9)."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Agnes Ullmann"
    citation: "Ullmann, Agnes. \"Louis Pasteur.\" Encyclopaedia Britannica. https://www.britannica.com/biography/Louis-Pasteur (with the section pages 'Research-career', 'Spontaneous-generation' and 'Vaccine-development')."
    url: "https://www.britannica.com/biography/Louis-Pasteur"
    accessed: 2026-10-02
    reliability_note: "Signed article by an Institut Pasteur scientist; all four section pages read. Cited by section heading."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, timing, lane_b, institutions, collaborators, review]
  - id: S2
    type: secondary
    kind: "institutional page"
    author: "École normale supérieure"
    citation: "École normale supérieure – PSL. \"Louis Pasteur (1822–1895).\" Portraits de normaliens. https://www.ens.psl.eu/portraits-de-normaliens/louis-pasteur-1822-1895."
    url: "https://www.ens.psl.eu/portraits-de-normaliens/louis-pasteur-1822-1895"
    accessed: 2026-10-02
    reliability_note: "Institutional portrait; paragraphs counted from 'Louis Pasteur est né'. Contains at least one slip (see flags)."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Louis Pasteur"
    year: 1882
    citation: "Pasteur, Louis. Discours de réception de M. Louis Pasteur [...] Réponse de M. Ernest Renan. Séance de l'Académie française du 27 avril 1882. Paris: Calmann Lévy, 1882. Wellcome Collection scan on the Internet Archive: https://archive.org/details/b30478145."
    url: "https://archive.org/details/b30478145"
    accessed: 2026-10-02
    reliability_note: "Library scan of the 1882 printing. Pages 3–4, 20–21, 23–26 checked on the page images (leaf = page + 7)."
    source_quality: "primary / own words"
    used_for: [identity, contribution, worldview, timing, lane_b, collaborators]
  - id: S4
    type: primary
    kind: "institutional page"
    author: "Académie française"
    citation: "Académie française. \"Discours de réception de Louis Pasteur.\" https://www.academie-francaise.fr/discours-de-reception-de-louis-pasteur."
    url: "https://www.academie-francaise.fr/discours-de-reception-de-louis-pasteur"
    accessed: 2026-10-02
    reliability_note: "Official site of the institution; the text matches S3 except for small variants noted in the flags."
    source_quality: "primary / own words"
    used_for: [contribution, institutions]
  - id: S5
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-10-02
    reliability_note: "Study's own roster; used only for rank, F and status."
    source_quality: "study roster"
    used_for: [identity, review]
  - id: S6
    type: secondary
    kind: database
    author: "Thierry Dupressoir"
    citation: "Dupressoir, Thierry. \"Louis Pasteur.\" Dictionnaire prosopographique de l'EPHE, École pratique des hautes études (updated 16 February 2021). https://prosopo.ephe.psl.eu/louis-pasteur."
    url: "https://prosopo.ephe.psl.eu/louis-pasteur"
    accessed: 2026-10-02
    reliability_note: "Signed notice in an institutional prosopographical dictionary; used only for the place of death. It lists the ENS portrait (S2) among its 'Sites internet référents', so it is not independent of S2."
    source_quality: "reference entry"
    used_for: [basics]
  - id: S7
    type: secondary
    kind: "institutional page"
    author: "Guillemette Andreu (Inventaire général, Région Île-de-France)"
    year: 1988
    citation: "Andreu, Guillemette. \"Château puis institut de recherche, dit Château de Villeneuve l'Etang, puis Institut Pasteur.\" Inventaire général du patrimoine culturel, Région Île-de-France, dossier IA00051396 (survey 1987, written 1988). https://inventaire.iledefrance.fr/dossier/IA00051396."
    url: "https://inventaire.iledefrance.fr/dossier/IA00051396"
    accessed: 2026-10-02
    reliability_note: "Official regional heritage inventory record; read on the web page ('Historique'). Used only for the estate's history and its link to the Saint-Cloud national domain."
    source_quality: "reference entry"
    used_for: [basics]
  - id: S8
    type: primary
    kind: "published work by the subject"
    author: "Louis Pasteur"
    year: 1922
    citation: "Pasteur, Louis. Œuvres de Pasteur, tome VII: Mélanges scientifiques et littéraires. Réunies par Pasteur Vallery-Radot. Paris: Masson, 1922. Internet Archive OCR: oeuvresp07pastuoft / uvresdepasteur0007past. Key loci: Note to the Minister (Apr 1862), pp. 3–7; Letter to Colonel Favé (22 Mar 1863), pp. 8–9; [Sur la Vie] (undated MS), p. 29; Discours, collège d'Arbois (8 Aug 1874), pp. 292–295; Claude Bernard notice (Moniteur universel, 7 Nov 1867), pp. 284–285; Littré reception speech reprint, pp. 335–339."
    url: "https://archive.org/details/oeuvresp07pastuoft"
    accessed: 2026-10-24
    reliability_note: "Posthumous collected edition; Favé letter and Sur la Vie are marked inédits by the editor; Minister note was an Archives Nationales MS published at the 1923 centenary (editor's note). OCR from IA djvu.txt; French quotes checked against the OCR pages cited. Page numbers are the Mélanges running heads."
    source_quality: "primary / own words"
    used_for: [worldview, timing, lane_b, review]
  - id: S9
    type: tertiary
    kind: encyclopedia
    author: "Wikipedia contributors"
    citation: "Wikipedia. \"Louis Pasteur.\" English Wikipedia. https://en.wikipedia.org/wiki/Louis_Pasteur. Read live 2026-10-24."
    url: "https://en.wikipedia.org/wiki/Louis_Pasteur"
    accessed: 2026-10-24
    reliability_note: "Crowdsourced; used for dual bio (P50), Catholic birth family, death at Marnes-la-Coquette, and the Faith and spirituality section's pointer that the Breton-peasant quote is treated as apocryphal. Body facts cross-checked against S1 where cited. Contested faith claims (last sacraments, crucifix) not scored."
    source_quality: "reference entry"
    used_for: [identity, basics, childhood, heritage, worldview, review]
  - id: S10
    type: secondary
    kind: scholarly book
    author: "René Dubos"
    year: 1950
    citation: "Dubos, René. Louis Pasteur: Free Lance of Science. Boston: Little, Brown, 1950. Internet Archive OCR: louispasteurfree009068mbp. Key locus: pp. 395–396 (Sur la Vie translation)."
    url: "https://archive.org/details/louispasteurfree009068mbp"
    accessed: 2026-10-25
    source_quality: "scholarly edition or monograph"
    reliability_note: "Standard mid-century scientific biography; English of Sur la Vie checked against Œuvres VII (S8). Used to corroborate A (P48), not to set values. Not used for the Literary Digest 'work of the Creator' line (provenance disputed on Wikipedia)."
    used_for: [worldview]

---

# Louis Pasteur

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter, like `[S1, p. 12]`.

## Summary

Louis Pasteur (1822–1895), French chemist and microbiologist, discovered molecular asymmetry, founded the germ theory of fermentation, refuted spontaneous generation and developed the anthrax and rabies vaccines [S1; S9]. In Œuvres VII he names God as the agent who placed properties in the humblest creatures and as "auteur de la vie" [S8, pp. 6, 8–9, 29]; the 1882 Académie speech still treats the idea of God as a form of the idea of the infinite [S3, p. 24]. primary_system BELOW_THRESHOLD; A 0 (0.5, alternative 2), B 3 (0.7, alternative 4), D 2 (0.7); C and E below threshold; mid_basin below threshold.

## Life and work

Born in Dole, he studied at Besançon and the École normale supérieure, taught at Strasbourg and Lille, directed scientific studies at the ENS from 1857 and founded the Institut Pasteur, inaugurated in 1888 [S1; S2].

## Contribution and impact

Molecular asymmetry, fermentation, the refutation of spontaneous generation, pasteurization and attenuated vaccines [S1, 'Research career' to 'Vaccine development'].

## Childhood and education

Son of a tanner who had been a decorated sergeant major; an average pupil gifted in drawing [S1, 'Early education'].

## Adult working worldview

Creator-agent language in private/official texts ("Dieu a placé...", "Dieu leur a départies"; "Dieu comme auteur de la vie") [S8, pp. 6, 8–9, 29] beside the 1882 Infinite-as-idea profession [S3, p. 24]. Own-voice lawful nature: "harmonie inconnue des lois de l'univers" [S8, p. 285]; "lois de la permanence de la vie" [S8, pp. 5–6]. Scores: A 0 (0.5, alt 2), B 3 (0.7, alt 4), D 2 (0.7); C and E below threshold.

## Heritage (context only)

French, from a Jura artisan family [S1]. Catholic birth family [S9]. Context only.

## Timing

First lasting contribution about 1848 (coder's dating, 0.5) [S1]. First LIO-type evidence now 1862 (Minister note) [S8]; 1882 speech remains the fullest public profession [S3].

## Lane B notes (labeled belief model)

Everything in this section is Lane B: labeled belief, not a finding. Form absent; circle absent.

## Open questions

- Correspondance (Gallica) and Geison (1995); Académie de Médecine "two men" primary; family practice beyond Catholic birth.

## Research log

- 2026-10-02: Read Britannica (Ullmann, all four section pages), the ENS portrait, the 1882 printing of the reception speech (Wellcome scan; pp. 3–4, 20–21, 23–26 checked on the images) and the Académie française's online text. MacTutor has no Pasteur page (404); the Institut Pasteur history page did not return article text.
- 2026-10-24: Deepen D1. Read Œuvres VII Mélanges (IA OCR) for Favé/Minister/Sur la Vie/Arbois/Bernard loci; Life of Pasteur (Gutenberg) for leads only; Wikipedia EN dual bio. A 0 @0.5; B lift to 0.7; C UNKNOWN→BELOW. Chart-moving NO.
