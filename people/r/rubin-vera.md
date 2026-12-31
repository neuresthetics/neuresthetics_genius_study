---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 4
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, stage 3 batch AA10; deepen D1)"
  model_used: "Grok Bot executor agent; web search plus direct reads of the cited pages"
  collected_on: 2026-10-19
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Re-read the 1996 Register interview and the 2011 Chevy Chase oral history. She says religion is a moral code and a kind of history, and that she accepts religion as a concept in her life. She does not place or deny God. A stays unknown. She would not plot. Draft, not reviewed."}
    - {date: 2026-12-07, by: "Grok Bot", summary: "Schema 1.4: contribution.primary_domain, contribution.era_bucket, and religion_conformity filled from the unmerged drafts (#6, #7, #8). Lane A labels only. LIO scores unchanged."}
    - {date: 2026-10-20, by: "Grok Bot", summary: "AA10 audit fix: if the thesis result ever counts, span alternative 1950–1970 (December 1950 AAS talk), age 22."}
    - {date: 2026-10-19, by: "Grok Bot", summary: "Record created (stage 3 batch AA10, order P32: F 3, rank 221). Sources: Britannica scholars edition, signed by Kelly Gisonna (read in full); ADS record of Rubin and Ford 1970 (S3). Lasting: galaxy rotation evidence for dark matter; 'The existence of dark matter was previously only a conjecture but was confirmed through Rubin's work' (S1); the Andromeda rotation paper appeared in ApJ 159 (February 1970) (S3). The 1951 supergalactic-plane result ('now known to be evidence of the supergalactic plane') is listed as a major work, not lasting (AA10 audit: it says the result was right, not that it lasted; Mirzakhani line). If it ever counts, P30 dates it to her December 1950 AAS talk: span alternative 1950–1970, age 22. Span 1970, age 42. Scientist: B 3 at 0.5, alt 4 (P35). Worldview UNKNOWN; heritage Jewish 0.7. Not plotted. Draft, not reviewed."}
    - {date: 2026-10-24, by: "Grok Bot", summary: "Deepen D1 (queue #208/228, F 3, rank 221): firm B; seek any A; do not force plot. Read Physics Today 'A two-way galaxy' (Rubin 2007, S4); Discover 2002 interview Newton-laws quote via Wikiquote + search transcript (S5); Meyer/NC Register 1996 Pontifical Academy interview (S6); Wikipedia EN (S7); Jewish Women's Archive (S8). B 3@0.5 inference_from_work (P35)→3 @0.7 written_profession, support corroborated (S4+S5): Newton's law of gravitation for galaxies; prefers dark matter over modifying Newton; 'Newton's laws hold over a very large domain'; alt 4 kept (P16/P35). A stays UNKNOWN (religion as 'moral code and a kind of history' places no locus; Nature 2003 dinner-with-God is party-game, unused). primary stays UNKNOWN; JUDA rejected (do_not_use_when: no God/Torah/covenant in own words). Mid UNKNOWN. Not plotted. P47 source_quality on all. No fallacy_catalog; figures not refreshed. Draft, not reviewed."}

identity:
  id: rubin-vera
  display_name: "Vera Rubin"
  roster:
    canonical_name: "Vera Rubin"
    rank: 221
    F: 3
    models: [Claude, DeepSeek, Gemini]
    band: "core (3–4)"
    status: "core"
    field: "astronomy"
    field_bucket: "astronomy"
  full_name: {value: "Vera Florence Cooper Rubin", certainty: 1.0, cites: [{source: S1, locator: "Introduction"}, {source: S7, locator: "lead / Born"}], how_known: "Britannica and Wikipedia agree."}
  native_name: {value: "Vera Rubin", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "Britannica."}
  aliases:
    - {name: "Vera Cooper", kind: "birth name"}

basics:
  birth:
    date: {value: "1928-07-23", certainty: 1.0, cites: [{source: S1, locator: "Introduction"}, {source: S7, locator: "lead"}], how_known: "Britannica and Wikipedia agree."}
    place: {value: "Philadelphia, Pennsylvania", modern_name: "Philadelphia, Pennsylvania, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}, {source: S7, locator: "Early life"}], how_known: "Britannica and Wikipedia agree."}
  death:
    date: {value: "2016-12-25", certainty: 1.0, cites: [{source: S1, locator: "Introduction"}, {source: S7, locator: "lead"}], how_known: "Britannica and Wikipedia agree."}
    place: {value: "Princeton, New Jersey", modern_name: "Princeton, New Jersey, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}, {source: S7, locator: "Personal life"}], how_known: "Britannica and Wikipedia agree."}
  first_lasting_contribution_year: {value: 1970, certainty: 0.7, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}, {source: S3, locator: "abstract record"}], how_known: "Work with Ford at Carnegie from 1965 (S1); published as Rubin and Ford, ApJ 159, 379, February 1970 (S3); P30 publication."}
  era_bucket: {value: "1950 on", certainty: 1.0, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}], how_known: "1970 (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "United States (P3)."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}], how_known: "Carnegie Institution, Washington, D.C."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "As recorded."}
  languages_of_work: {value: ["English"], certainty: 0.7, cites: [{source: S1, locator: "text"}], how_known: "English papers."}
  occupations: {value: ["astronomer"], certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "Britannica."}

contribution:
  primary_domain: astronomy
  era_bucket: 20c_late
  fields: {value: ["astronomy"], certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "Britannica."}
  lasting_original_contributions:
    - {value: "Flat galaxy rotation curves (Andromeda, with W. Kent Ford, then many galaxies) as evidence for dark matter halos", year: 1970, kind: "discovery", lasting: "'The existence of dark matter was previously only a conjecture but was confirmed through Rubin's work' (S1)", certainty: 0.7, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}, {source: S3, locator: "abstract record"}], how_known: "Rubin and Ford, 'Rotation of the Andromeda Nebula from a Spectroscopic Survey of Emission Regions', ApJ 159 (1970) (S3)."}
  evidence_of_impact:
    - {value: "Vera C. Rubin Observatory (renamed December 2019)", kind: "named after them", certainty: 0.7, cites: [{source: S1, locator: "Legacy and Vera C. Rubin Observatory"}], how_known: "Britannica."}
    - {value: "National Medal of Science (1993)", kind: "honours in lifetime", certainty: 0.7, cites: [{source: S1, locator: "Legacy and Vera C. Rubin Observatory"}], how_known: "Britannica."}
  major_works:
    - {value: "Master's thesis on motions of 109 galaxies ('Rotation of the Universe'), 'now known to be evidence of the supergalactic plane'", year: 1951, kind: "other", certainty: 0.7, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}], how_known: "Cornell M.A. 1951 (S1)."}
    - {value: "Doctoral dissertation on galaxy clustering (Georgetown)", year: 1954, kind: "other", certainty: 0.7, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}], how_known: "Britannica."}
    - {value: "Bright Galaxies, Dark Matters", year: 1997, kind: "book", certainty: 0.7, cites: [{source: S8, locator: "Selected Works"}], how_known: "Jewish Women's Archive bibliography."}
  honours:
    - {value: "National Medal of Science", year: 1993, certainty: 0.7, cites: [{source: S1, locator: "Legacy and Vera C. Rubin Observatory"}], how_known: "Britannica."}
  definition_fit: {value: "clearly meets", rationale: "Dark matter evidence (S1).", certainty: 0.7, cites: [{source: S1, locator: "Introduction"}], how_known: "Britannica."}

childhood:
  family_religion: {value: "Jewish", certainty: 0.7, cites: [{source: S1, locator: "Family and childhood"}, {source: S7, locator: "Early life ('Jewish family')"}], how_known: "Britannica: daughters of Jewish immigrants; Wikipedia: Jewish family with Eastern European roots."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated beyond Jewish family background."}
  parents_and_household:
    - {value: "Younger of two daughters of Jewish immigrants: father Philip Cooper (born Pesach Kobchefski, Vilnius), electrical engineer at Bell Telephone; mother Rose Applebaum (from Bessarabia)", role: "family", certainty: 0.7, cites: [{source: S1, locator: "Family and childhood"}, {source: S7, locator: "Early life"}], how_known: "Britannica and Wikipedia."}
  household_circumstances: {value: UNKNOWN, how_known: "Not stated."}
  schooling:
    - {value: "Vassar College (B.A. astronomy 1948); Cornell (M.A. 1951); Georgetown (Ph.D. 1954, adviser George Gamow)", certainty: 0.7, cites: [{source: S1, locator: "Education and early career; The supergalactic plane"}], how_known: "Britannica."}
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1970", certainty: 0.7, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}], how_known: "Equals timing.major_work_period."}
  nominal_affiliations:
    - {value: "Jewish (self-described; religion as moral code and history)", certainty: 0.7, cites: [{source: S6, locator: "Meyer interview quotation"}, {source: S7, locator: "Personal life"}], how_known: "Own words in 1996 Register/EWTN interview: 'I'm Jewish, and so religion to me is a kind of moral code and a kind of history' (S6); Wikipedia and JWA repeat (S7, S8)."}
  self_described_science_religion_relation: {value: "Separate in her own life: science and religion are separate; religion is a moral code and a kind of history; science ideally helps us understand our role in the universe", certainty: 0.7, cites: [{source: S6, locator: "Meyer interview quotation"}, {source: S8, locator: "Reflecting on her Jewish identity"}], how_known: "Own words to Meyer (1996); JWA quotes the same lines."}
  primary_system: {value: UNKNOWN, how_known: "Own words self-identify as Jewish with religion as moral code and history (S6), not God/Torah/covenant belief. JUDA rejected under do_not_use_when (descent/cultural identity alone is not a code). No ATHE/AGNOS/SECHUM self-label read."}
  secondary_system: {value: UNKNOWN, how_known: "None."}
  candidate_codes_considered:
    - {code: JUDA, reason: "Rejected: JUDA do_not_use_when — Jewish descent or upbringing alone is never a code; her own words frame religion as 'a kind of moral code and a kind of history' without God, Torah, or covenant (S6). Heritage stays in heritage fields.", cites: [{source: S6, locator: "Meyer interview"}, {source: S1, locator: "Family and childhood"}]}
  lio_axes:
    A_locus: {value: UNKNOWN, how_known: "Sought own words on God/divine locus (P19). The 1996 interview places religion as moral code and history and separates science from religion (S6) — no transcendent, immanent, or denial locus. Nature 2003 'dinner next to God' party answer unused (hypothetical game, not a profession). Do not force plot."}
    B_cause:
      value: 3
      basis: written_profession
      certainty: 0.7
      support: corroborated
      cites: [{source: S4, locator: "Newton's law of gravitation MG = V²r; dilemma: modify Newton vs dark matter; most chose dark matter"}, {source: S5, locator: "'Newton's laws hold over a very large domain' (Discover 2002 interview)"}, {source: S1, locator: "The supergalactic plane, dark matter, and legacy"}]
      how_known: "Own signed Physics Today column (S4) plus Discover interview quotation (S5); working science in S1. Named alt 4; certainty 0.7. Independent source ids → corroborated (P48)."
      rationale: "Scored on her account of nature (P6). Leans to law: she applies Newton's law of gravitation (MG = V²r) to galactic orbits and treats flat rotation curves as requiring either more mass or a change in the law; she reports that most astronomers (and she with them in practice) accept invisible matter rather than modify Newton (S4). Interview: 'we know that Newton's laws hold over a very large domain' and nearly all of the community believes in non-radiating matter (S5). No miracle, petition, or stated limited exception inside her account of nature. Named alternative 4: if 'hold over a very large domain' plus rejection of modifying Newton is read as a no-exception claim (P16 Hilbert / P35 leftover). Independent source ids → corroborated (P48)."
      alternatives:
        - {value: 4, note: "Lawful-order affirmation without an explicit no-exception sentence stays 3 at most under P16/P35; a reviewer who reads the Newton-holds-and-dark-matter choice as exceptionless could score 4.", cites: [{source: S4, locator: "modify Newton's law vs dark matter"}, {source: S5, locator: "Newton's laws hold over a very large domain"}]}
    C_ledger: {value: UNKNOWN, how_known: "Nothing on personal reward/punishment read this pass (P19)."}
    D_authority: {value: UNKNOWN, how_known: "Science/religion separation (S6) suggests domains but is not scored as a clean D statement this pass (P19)."}
    E_scope: {value: UNKNOWN, how_known: "Nothing on in-group favour vs one order for all events scored this pass (P7/P19)."}
  mid_basin: {value: UNKNOWN, how_known: "A_locus is UNKNOWN, so the P4 test cannot be applied (P19)."}
  statements:
    - text: "There is one alternative to dark matter, and that is the assumption that Newton's laws don't hold over distances as great as galaxies. But we know that Newton's laws hold over a very large domain. And virtually one hundred percent of the physics and astronomy community believes that there is matter in the universe that does not radiate."
      cites: [{source: S5, locator: "Discover Magazine interview, 1 June 2002 (Wikiquote / search transcript)"}]
      date: "2002-06-01"
      context: "Discover Magazine interview with Josie Glausiusz; answering whether a flaw in gravity could explain flat rotation curves."
      axes: [B_cause]
      kind: "recorded interview"
      verified_against: "secondary quotation"
      verified_on: 2026-10-24
    - text: "Two explanations were examined: Modify Newton's law to make it valid over distances as great as galactic dimensions, or accept the concept that invisible matter surrounds a galaxy, far beyond the optical image. Most astronomers chose the latter explanation, thus acknowledging that most of the matter in a galaxy is dark—that is, it is not radiating at any wavelength of the electromagnetic spectrum."
      cites: [{source: S4, locator: "Physics Today, Sep 2007, 'A two-way galaxy'"}]
      date: "2007-09-01"
      context: "Signed Physics Today column by Vera Rubin on Newton's law of gravitation and flat rotation curves."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "primary facsimile"
      verified_on: 2026-10-24
    - text: "In my own life, my science and my religion are separate. I'm Jewish, and so religion to me is a kind of moral code and a kind of history. I try to do my science in a moral way, and, I believe that, ideally, science should be looked upon as something that helps us understand our role in the universe."
      cites: [{source: S6, locator: "Meyer, National Catholic Register / EWTN, Dec 1996"}, {source: S8, locator: "Reflecting on her Jewish identity (Meyer)"}]
      date: "1996-12"
      context: "Interview on appointment to the Pontifical Academy of Sciences."
      axes: [D_authority]
      kind: "recorded interview"
      verified_against: "secondary quotation"
      verified_on: 2026-10-24
  changes_over_life: []
  coder_notes: "Leads still useful: Lightman and Brawer, Origins (1990); Bright Galaxies, Dark Matters (1997) full text; AIP oral histories 1989/2007. Nature 2003 dinner-with-God answer deliberately unused for A."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Jewish (Eastern European immigrant parents)", certainty: 0.7, cites: [{source: S1, locator: "Family and childhood"}, {source: S7, locator: "Early life"}], how_known: "Britannica and Wikipedia."}
  religious_heritage_by_birth: {value: "Jewish", certainty: 0.7, cites: [{source: S1, locator: "Family and childhood"}, {source: S7, locator: "Early life"}], how_known: "'daughters of Jewish immigrants from eastern Europe' (S1); Wikipedia Jewish family."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Not stated."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1970", certainty: 0.7, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}], how_known: "The one lasting item (P29, P30). Alternative 1950–1970 only if the thesis result were counted as lasting (December 1950 AAS talk)."}
  age_at_first_lasting_contribution: {value: 42, certainty: 0.7, cites: [{source: S1, locator: "Introduction"}, {source: S3, locator: "abstract record"}], how_known: "1970 − 1928 = 42 (P30 year difference)."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "B statements are post-span (2002, 2007); under P31 they count for B if no change of view is documented, but they are not dated inside the 1970 span as first evidence."}
  lio_views_relative_to_major_work: {value: "after major work", certainty: 0.7, cites: [{source: S4, locator: "2007"}, {source: S5, locator: "2002"}], how_known: "Clearest B statements are 2002/2007; working science of 1970 already implied lawful gravitation. No change of view documented (P31)."}
  worldview_during_major_work: {value: UNKNOWN, how_known: "No in-span own words on belief read; B continuity under P31 rests on post-span statements plus 1970 working science."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "Galaxy dynamics (S1).", certainty: 0.5, cites: [{source: S1, locator: "text"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "Not applicable."}
  circle_present: {value: "unclear", rationale: "Not assessed.", certainty: 0.5, cites: [{source: S1, locator: "text"}], how_known: "Coder's reading."}
  reading: "Lane B only: Jewish family background and later moral-code self-description are consistent with cultural Jewish identity; they do not decide mid_basin."
  notes: "Do not treat heritage as an outcome."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: jewish
    detail: "Own words, 1996: 'I'm Jewish, and so religion to me is a kind of moral code and a kind of history' (S6)."
    cites: [{source: S6, locator: "Meyer, National Catholic Register / EWTN, Dec 1996"}]
  conformity_pressure:
    level: unknown
    evidence: "The file does not document a sanction for religious dissent."
  practice_gap:
    gap: aligned
    evidence: "S6 states Jewish identity and that definition of religion together. The file has no contrary membership."
    cites: [{source: S6, locator: "Meyer, National Catholic Register / EWTN, Dec 1996"}]
institutions:
  - {value: "Carnegie Institution, Department of Terrestrial Magnetism", role: "astronomer", years: "1965–UNKNOWN", kind: "research institute", certainty: 0.7, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}], how_known: "Britannica."}
  - {value: "Pontifical Academy of Sciences", role: "member", years: "1996–2016", kind: "other", certainty: 0.7, cites: [{source: S6, locator: "appointment coverage"}, {source: S7, locator: "Awards (Member, Pontifical Academy)"}], how_known: "Meyer interview; Wikipedia."}
collaborators:
  - {value: "W. Kent Ford", relation: "collaborator", note: "Andromeda rotation work", certainty: 0.7, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}], how_known: "Britannica."}
  - {value: "George Gamow", relation: "teacher", note: "doctoral adviser", certainty: 0.7, cites: [{source: S1, locator: "The supergalactic plane, dark matter, and legacy"}], how_known: "Britannica."}

review:
  roster_status_reason: {value: "Core in v8 (F 3).", certainty: 0.7, cites: [{source: S2, locator: "roster.csv, rank 221"}], how_known: "Study roster."}
  controversies: []
  data_quality_flags:
    - "Discover 2002 page returned 403 this pass; Newton quote taken from Wikiquote + search transcript of the same interview (P47 unofficial / secondary quotation)."
    - "1951 supergalactic result not listed as lasting (P13 borderline)."
    - "A and primary still UNKNOWN after deepen (do not force plot)."
  open_questions:
    - "Lightman and Brawer Origins (1990) interview; Bright Galaxies, Dark Matters (1997) full text; AIP oral histories for any A."
    - "If the thesis result ever counts as lasting: dated by her talk at the 84th AAS meeting, Haverford, 27–29 December 1950 (P30), so span alternative 1950–1970, age 22 (AA10 audit)."

sources:
  - id: S1
    type: tertiary
    kind: "encyclopedia"
    author: "Kelly Gisonna"
    citation: "Gisonna, Kelly. 'Vera Rubin.' Encyclopaedia Britannica (scholars edition). https://kids.britannica.com/scholars/article/Vera-Rubin/635711"
    url: "https://kids.britannica.com/scholars/article/Vera-Rubin/635711"
    accessed: 2026-10-19
    reliability_note: "Signed article, scholars edition, read in full."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, heritage, timing, institutions, collaborators, worldview]
  - id: S2
    type: secondary
    kind: "database"
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-10-19
    reliability_note: "Study's own roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S3
    type: secondary
    kind: "database"
    author: "NASA ADS"
    citation: "Rubin, V. C., and W. K. Ford Jr. 'Rotation of the Andromeda Nebula from a Spectroscopic Survey of Emission Regions.' Astrophysical Journal 159 (1970): 379–403. doi:10.1086/150317. ADS record https://ui.adsabs.harvard.edu/abs/1970ApJ...159..379R/abstract"
    url: "https://ui.adsabs.harvard.edu/abs/1970ApJ...159..379R/abstract"
    accessed: 2026-10-19
    reliability_note: "Bibliographic record and abstract read."
    source_quality: "reference entry"
    used_for: [contribution, timing]
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "Vera Rubin"
    year: 2007
    citation: "Rubin, Vera. 'A two-way galaxy.' Physics Today 60, no. 9 (September 2007): 8–9. https://physicstoday.aip.org/opinion/a-two-way-galaxy"
    url: "https://physicstoday.aip.org/opinion/a-two-way-galaxy"
    accessed: 2026-10-24
    reliability_note: "Signed Physics Today column; read in full this pass."
    source_quality: "scholarly edition or monograph"
    used_for: [worldview, timing]
  - id: S5
    type: secondary
    kind: "other"
    author: "Josie Glausiusz (interviewing Vera Rubin); Wikiquote"
    year: 2002
    citation: "Glausiusz, Josie. 'Astronomer Vera Rubin—The Doyenne of Dark Matter.' Discover Magazine (1 June 2002). Newton's-laws quotation as on Wikiquote 'Vera Rubin' and in search transcript of the same article. https://www.discovermagazine.com/astronomer-vera-rubinthe-doyenne-of-dark-matter-39564 ; https://en.wikiquote.org/wiki/Vera_Rubin"
    url: "https://en.wikiquote.org/wiki/Vera_Rubin"
    accessed: 2026-10-24
    reliability_note: "Discover page 403 this pass; quotation corroborated via Wikiquote + search index transcript of the Discover interview. Secondary quotation (P47)."
    source_quality: "unofficial web copy"
    used_for: [worldview]
  - id: S6
    type: secondary
    kind: "other"
    author: "Gabriel Meyer (interviewing Vera Rubin)"
    year: 1996
    citation: "Meyer, Gabriel. 'Pontifical Science Academy Banks on Stellar Cast.' National Catholic Register / EWTN (1–7 December 1996). https://www.ewtn.com/catholicism/library/pontifical-science-academy-banks-on-stellar-cast-11056"
    url: "https://www.ewtn.com/catholicism/library/pontifical-science-academy-banks-on-stellar-cast-11056"
    accessed: 2026-10-24
    reliability_note: "Contemporary interview quotation of Rubin's own words on science and religion; read this pass."
    source_quality: "unofficial web copy"
    used_for: [worldview, institutions]
  - id: S7
    type: tertiary
    kind: "encyclopedia"
    author: "Wikipedia contributors"
    citation: "Wikipedia. 'Vera Rubin.' https://en.wikipedia.org/wiki/Vera_Rubin"
    url: "https://en.wikipedia.org/wiki/Vera_Rubin"
    accessed: 2026-10-24
    reliability_note: "P50 dual bio with Britannica; used for bio corroboration and Meyer quotation cross-check — not alone for axis values."
    source_quality: "reference entry"
    used_for: [identity, basics, childhood, heritage, worldview, institutions]
  - id: S8
    type: secondary
    kind: "encyclopedia"
    author: "Kristine Larsen"
    citation: "Larsen, Kristine. 'Vera Cooper Rubin.' Jewish Women: A Comprehensive Historical Encyclopedia. Jewish Women's Archive. https://jwa.org/encyclopedia/article/rubin-vera-cooper"
    url: "https://jwa.org/encyclopedia/article/rubin-vera-cooper"
    accessed: 2026-10-24
    reliability_note: "Signed encyclopedia entry; quotes Meyer interview on Jewish identity."
    source_quality: "reference entry"
    used_for: [contribution, worldview]
---

## Summary

Vera Rubin (1928–2016), astronomer [S1]. Deepen D1: B 3 @ 0.7 corroborated; A UNKNOWN; primary UNKNOWN (JUDA rejected). Mid UNKNOWN. Not plotted.

## Life and work

Philadelphia; Washington, D.C. (Carnegie DTM); Pontifical Academy of Sciences 1996 [S1, S6, S7].

## Contribution and impact

Flat galaxy rotation curves / dark matter evidence 1970 [S1, S3].

## Childhood and education

Jewish immigrant family; Vassar; Cornell; Georgetown [S1, S7].

## Adult working worldview

Own signed Physics Today column and Discover interview affirm Newton's law for galaxies and prefer dark matter over modifying the law [S4, S5]. Religion: 'I'm Jewish… religion to me is a kind of moral code and a kind of history'; science and religion separate [S6]. No scored A locus. Lane A public record only.

## Heritage (context only)

Jewish (Eastern European immigrant parents) [S1, S7]. Context only — never an outcome.

## Timing

1970, age 42 [S1]. Clearest B statements 2002/2007 (after major work; P31 continuity).

## Lane B notes (labeled belief model)

Everything in this section is Lane B: labeled belief, not a finding. Cultural Jewish identity does not decide mid_basin.

## Open questions

- Origins (Lightman/Brawer); Bright Galaxies, Dark Matters full text; AIP oral histories for any A.
- 1951 lasting question.

## Research log

- 2026-10-20: AA10 audit fix: if the thesis result ever counts, span alternative 1950–1970 (December 1950 AAS talk), age 22.
- 2026-10-20: Read Britannica (Gisonna, scholars edition); ADS record.
- 2026-10-24: Deepen D1 — Physics Today 2007 (S4); Discover 2002 via Wikiquote/search (S5); Meyer 1996 (S6); Wikipedia (S7); JWA (S8). Person-file only commit; drafts/ and reports/ left uncommitted; figures/ untouched.
- 2026-12-31: Re-read the 1996 interview and the 2011 oral history. A stays unknown. She would not plot.
