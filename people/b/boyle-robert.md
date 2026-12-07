---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 8
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, fourth batch: physical science 1600–1950)"
  model_used: "Grok Bot executor agent; web search plus direct reads of the cited pages"
  collected_on: 2026-10-02
  last_updated: 2026-12-07
  change_log:
    - {date: 2026-12-07, by: "Grok Bot", summary: "Schema 1.4: contribution.primary_domain, contribution.era_bucket, and religion_conformity filled from the unmerged drafts (#6, #7, #8). Lane A labels only. LIO scores unchanged."}
    - {date: 2026-10-25, by: "Grok Bot", summary: "Perpetual deepen: religious_heritage_by_birth / family_religion TODO→Protestant (Church of Ireland / Anglo-Irish) @0.7 from new Wikipedia S6 + Britannica. Baptism/catechism UNKNOWN. Chart-moving NO. No figures/; no fallacy_catalog."}
    - {date: 2026-10-24, by: "Grok Bot", summary: "Deepen D1 (queue #201/228, F 3, rank 214). Goal: corroborate A (was dark hollow — A 0@0.7 single S3 only; B already corroborated). Re-read Free Enquiry S3 p.158 A warrant; added Christian Virtuoso S4 corroboration: World 'framed by an Author supremely Powerful, Wise, and Good' (p. 14); 'Supreme Lord and Governor of the World' / 'supremely perfect Author' (p. 33); 'Formation of the World out of the Universal Matter' by 'an Incorporeal Substance' giving Motion to a Body (p. 28). SEP §3.4/§5.2 (S2) also notes God as Author distinct from created machine. A cites S3+S4 → support single→corroborated; value/certainty hold A 0 @0.7 (alt 1 named, cites only S3 subset). B 3 @0.7 corroborated unchanged; mid_basin true @0.7 (P4) unchanged; primary CHRIST @0.7 unchanged. Chart-moving YES for fill cue only: dark hollow → dark filled when figures next refresh (values unchanged). P47 source_quality on S1–S5. No fallacy_catalog. No figures/. Draft, not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Record created (fourth batch, RUNBOOK §1 order). Basics from Britannica (Principe) and the Stanford Encyclopedia of Philosophy (MacIntosh and Anstey). Worldview from his own A Free Enquiry into the Vulgarly Receiv'd Notion of Nature (1686) and The Christian Virtuoso (1690), read in the Text Creation Partnership transcriptions of the EEBO page images. primary_system CHRIST at 0.7 (CLTHEI named alternative; CLASS_THEISM rejected). A 0, B 3, C 0, D 2, E 3, all at 0.7; mid_basin true (0.7). Not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Lens audit, batch 4 (two blind runs at b21655b). Decision P11: TCP transcriptions are authoritative copies under CODING_GUIDE §7, so the open question on S3/S4 is closed (coder notes, the self-described relation's how_known and both reliability notes cite P11; no value change). Decision P12: first_lasting_contribution_year 1660 → 1659 (start of the listed 1659–1660 air-pump item; Britannica), age 33 → 32; era unchanged. Small fixes on claims that hold: #22 comma restored in 'divers times, (and perhaps oftner' (TCP A28982, p. 160); #34 Church of England affiliation 1.0 → 0.7 (only Britannica names the church). Not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Stage 3 lens-audit rulings applied to the batch's other records (OPEN_DECISIONS P14–P28, v8's picks, 2026-10-02). Schema 1.2 → 1.3. One reliable source caps a fact at 0.7; derived fields take the lowest certainty of their inputs. Full before → after list: reports/stage3_rulings_changes.csv. Not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "Span alignment (P29, P30 and its addendum): timing.major_work_period 1659–1668 → 1659–1666; worldview.working_years 1644–1691 → 1659–1666, equal to the span (P30 addendum f); lasting item added: The Origine of Formes and Qualities (1666); 7 headline values rest on evidence outside the span and are left unchanged for a ruling (open questions). Listed in reports/p30_span_alignment.csv. Not reviewed."}
    - {date: 2026-10-02, by: "Grok Bot", summary: "P31 (continuity rule, v8's pick, 2026-10-02): the 7 values the span check flagged as resting on evidence outside the span are resolved, since changes_over_life documents no change of view between the span and that evidence; no value or certainty changed; the Open questions pointer line was removed. Listed in reports/p30_span_alignment.csv. Not reviewed."}

identity:
  id: boyle-robert
  display_name: "Robert Boyle"
  roster:
    canonical_name: "Robert Boyle"
    rank: 214
    F: 3
    models: [Claude, DeepSeek, Grok]
    band: "core (3–4)"
    status: core
    field: chemistry
    field_bucket: chemistry
  full_name: {value: "Robert Boyle", certainty: 1.0, cites: [{source: S1, locator: "opening"}, {source: S2, locator: "§1 Life"}], how_known: "Two sources."}
  native_name: {value: "Robert Boyle (English)", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "English name."}
  aliases: []

basics:
  birth:
    date: {value: "1627-01-25", calendar: julian, certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "Britannica; England and Ireland used the Julian calendar in 1627, and Britannica does not say which style it gives."}
    place: {value: "Lismore Castle, County Waterford", modern_name: "Lismore, County Waterford, Ireland", polity_then: "Kingdom of Ireland", certainty: 1.0, cites: [{source: S1, locator: "opening"}, {source: S2, locator: "§1 Life"}], how_known: "Two sources."}
  death:
    date: {value: "1691-12-31", calendar: julian, certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "Britannica; calendar style as for the birth date."}
    place: {value: "London", modern_name: "London, England, UK", polity_then: "Kingdom of England", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "Britannica."}
  first_lasting_contribution_year: {value: 1659, certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 1 ('In 1659 he and Robert Hooke [...] completed the construction of their famous air pump and used it to study pneumatics')"}], how_known: "The air-pump experiments with Hooke, the earliest listed contribution (1659–1660), taken at the start year (decisions P12, P13): Britannica dates the completed pump and its use to 1659; the results appeared in New Experiments Physico-Mechanicall (1660). Was 1660 (the publication year) until the batch 4 lens audit."}
  era_bucket: {value: "1600 to 1749", certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 1"}], how_known: "From first_lasting_contribution_year (P2)."}
  region_of_birth: {value: "Northern Europe", certainty: 1.0, cites: [{source: S1, locator: "opening"}], how_known: "Ireland is Northern Europe in data/reference/regions.csv (P3)."}
  region_of_work: {value: "Northern Europe", certainty: 0.7, cites: [{source: S1, locator: "'Scientific career'; 'Mature years in London'"}], how_known: "Oxford and London."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "As the sources record it."}
  languages_of_work: {value: [English, Latin], certainty: 0.7, cites: [{source: S3, locator: "title page"}, {source: S2, locator: "§1 Life"}], how_known: "His books were written in English (S3, S4); Latin editions and his French (S2) noted; Latin as a working language is the coder's reading of the period, not checked title by title."}
  occupations: {value: ["natural philosopher", "chemist", "theological writer"], certainty: 1.0, cites: [{source: S1, locator: "opening"}, {source: S2, locator: "§1 Life"}], how_known: "Two sources."}

contribution:
  primary_domain: chemistry
  era_bucket: early_modern
  fields: {value: ["chemistry", "pneumatics", "experimental philosophy", "natural theology"], certainty: 1.0, cites: [{source: S1, locator: "opening"}, {source: S2, locator: "opening"}], how_known: "Two sources."}
  lasting_original_contributions:
    - {value: "Air-pump experiments with Robert Hooke on air pressure and the vacuum (air's role in combustion, respiration and sound)", year: "1659–1660", kind: discovery, lasting: "founding work of experimental pneumatics", certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 1"}], how_known: "Britannica."}
    - {value: "Boyle's law: pressure and volume of a gas vary inversely", year: "1662", kind: "law or principle", lasting: "standard physics and chemistry", certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 1"}], how_known: "Britannica."}
    - {value: "The Sceptical Chymist: critique of Aristotelian and Paracelsian elements and of chemical analysis; corpuscular chemistry", year: "1661", kind: work, lasting: "earned him the name 'father of chemistry'", certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 2"}], how_known: "Britannica."}
    - {value: "The Origine of Formes and Qualities: chemical experiments used to support the corpuscular (mechanical) hypothesis of matter", year: 1666, kind: "work", lasting: "the corpuscular, mechanical account of matter that later chemistry built on", certainty: 0.7, cites: [{source: S1, locator: "paragraph on the mechanical philosophy ('Among his most influential writings were The Sceptical Chymist (1661) [...] and the Origine of Formes and Qualities (1666), which used chemical phenomena to support the corpuscularian hypothesis')"}], how_known: "One encyclopedia article names it among his most influential writings, so 0.7. Added 2026-10-02 under the P30 addendum (the latest lasting work must be listed)."}
  evidence_of_impact:
    - {value: "Called 'the leading natural philosopher in England before Newton' and 'the father of experimental philosophy'", kind: "scholarly consensus", certainty: 1.0, cites: [{source: S2, locator: "§1 Life and opening"}, {source: S1, locator: "'Scientific career', paragraph 2 ('father of chemistry')"}], how_known: "Two sources."}
  major_works:
    - {value: "New Experiments Physico-Mechanicall, Touching the Spring of the Air and Its Effects", year: 1660, kind: book, certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 1"}], how_known: "Britannica."}
    - {value: "The Sceptical Chymist", year: 1661, kind: book, certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 2"}], how_known: "Britannica."}
    - {value: "The Origine of Formes and Qualities", year: 1666, kind: book, certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 2"}], how_known: "Britannica."}
    - {value: "A Free Enquiry into the Vulgarly Receiv'd Notion of Nature", year: 1686, kind: book, certainty: 1.0, cites: [{source: S3, locator: "title page"}], how_known: "The book itself."}
    - {value: "The Christian Virtuoso", year: 1690, kind: book, certainty: 1.0, cites: [{source: S4, locator: "title page"}, {source: S1, locator: "'Theological activities'"}], how_known: "Two sources."}
  honours:
    - {value: "Founding member of the Royal Society of London", year: 1660, certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "Britannica ('In 1660 he helped found the Royal Society')."}
  definition_fit: {value: "clearly meets", rationale: "Founder of experimental pneumatics and of modern chemistry's corpuscular programme; Boyle's law.", certainty: 0.7, cites: [{source: S1, locator: "opening"}], how_known: "Britannica."}

childhood:
  family_religion: {value: "Protestant (Church of Ireland / Anglo-Irish aristocracy)", certainty: 0.7, cites: [{source: S6, locator: "lead: Anglo-Irish; devout and pious Anglican"}, {source: S1, locator: "Early life and education (Lismore; Earl of Cork)"}], how_known: "Wikipedia: Anglo-Irish Boyle of Cork; adult devout Anglican. Earl of Cork household = Protestant Ascendancy milieu (Church of Ireland). Context only."}
  family_religious_practice: {value: TODO}
  parents_and_household:
    - {value: "Father, Richard Boyle, 1st Earl of Cork", name: "Richard Boyle", role: father, certainty: 1.0, cites: [{source: S1, locator: "'Early life and education'"}, {source: S2, locator: "§1 Life"}], how_known: "Two sources."}
    - {value: "Mother, Catherine Fenton, daughter of Sir Geoffrey Fenton, secretary of state for Ireland", name: "Catherine Boyle (née Fenton)", role: mother, certainty: 1.0, cites: [{source: S1, locator: "'Early life and education'"}, {source: S2, locator: "§1 Life"}], how_known: "Two sources."}
  household_circumstances: {value: "One of the wealthiest families in Britain; he was the 14th child and 7th son (SEP: second youngest of fifteen)", certainty: 1.0, cites: [{source: S1, locator: "'Early life and education'"}, {source: S2, locator: "§1 Life"}], how_known: "Two sources."}
  schooling:
    - {value: "Eton College, from age eight", stage: "grammar or secondary school", years: "1635–1638", certainty: 0.7, cites: [{source: S1, locator: "'Early life and education'"}], how_known: "Britannica gives 'at age eight'; end year is the coder's reading (grand tour from 1639)."}
    - {value: "Grand tour with his brother Francis and tutor Isaac Marcombes; studies in Geneva; in Florence when Galileo died", stage: tutor, years: "1639–1644", certainty: 1.0, cites: [{source: S1, locator: "'Early life and education'"}, {source: S2, locator: "§1 Life"}], how_known: "Two sources."}
  early_mathematics: {value: TODO, note: "Not stated in the sources read."}
  early_geometric_style_reasoning: {value: TODO}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors:
    - {value: "Isaac Marcombes, tutor on the grand tour and in Geneva", certainty: 0.7, cites: [{source: S1, locator: "'Early life and education'"}], how_known: "Britannica."}
  languages_in_childhood: {value: [English, French], certainty: 0.7, cites: [{source: S2, locator: "§1 Life ('mastered the French language')"}], how_known: "SEP; French learned in Geneva in his teens."}
  notable_events:
    - {value: "Christian conversion experience in Geneva during the grand tour", year: "1639–1644", certainty: 0.7, cites: [{source: S2, locator: "§1 Life"}], how_known: "SEP; year range from the Geneva stay (S1)."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1659–1666", certainty: 0.7, cites: [{source: S1, locator: "'Scientific career' (air pump, 1659); paragraph on the mechanical philosophy (Origine of Formes and Qualities, 1666)"}], how_known: "Equal to timing.major_work_period (P30 addendum f; span check 2026-10-02). Was 1644–1691: Return to England and Stalbridge to death."}
  nominal_affiliations:
    - {value: "Church of England ('a devout and pious Anglican')", years: "–1691", role: "member", certainty: 0.7, cites: [{source: S1, locator: "'Theological activities'"}, {source: S2, locator: "§1 Life ('Christian Virtuoso because of his piety')"}], how_known: "One source names the church: Britannica ('a devout and pious Anglican'; he declined a bishopric). SEP confirms his Christian piety but does not name the Church of England, so 0.7 (CODING_GUIDE §3, other facts)."}
  self_described_science_religion_relation:
    value: "Mutually supporting: studying nature as God's handiwork is a religious duty; nature is matter moved by laws God established and upholds by his 'ordinary and general concourse'; God's providence over bodies can be 'a Bridge' from natural to revealed religion."
    certainty: 1.0
    cites: [{source: S3, locator: "pp. 8, 10–11"}, {source: S4, locator: "p. 42"}, {source: S1, locator: "'Theological activities'"}]
    how_known: "His own published books in the Text Creation Partnership transcriptions, an authoritative copy under CODING_GUIDE §7 (decision P11), agreeing with Britannica's summary."
  primary_system:
    value: CHRIST
    basis: written_profession
    certainty: 0.7
    cites: [{source: S3, locator: "pp. 15–16, 157–160"}, {source: S4, locator: "pp. 41–42, 117–118"}, {source: S1, locator: "'Theological activities'"}]
    how_known: "His own published books: Christ's and the apostles' miracles 'pleaded by Christians on the behalf of their Religion' (S3, pp. 15–16), revealed religion with its explicit law, penalties and rewards (S4, pp. 41–42), and a Divine testimony to be 'Believ'd, in what it clearly Teaches' (S4, p. 118)."
    rationale: "CHRIST: a Christian apologist writing as a Christian (the Christian Virtuoso), with revealed religion, scripture and miracles affirmed. Named alternative: CLTHEI, since his God is a free personal Lord who can 'recede' from the laws of nature in miracles and who intervenes 'divers times, (and perhaps oftner than mere Philosophers imagine)' (S3, pp. 160, 239–240). CLASS_THEISM rejected: he attacks the Aristotelian and scholastic 'Nature' (S3) and makes the laws God's free gift 'to Matter, not to Himself' (S3, p. 158), which is voluntarist, not Thomist. Capped at 0.7 for the CLTHEI alternative."
  secondary_system: {value: UNKNOWN, how_known: "No second system: his natural philosophy is written inside his Christian theology."}
  candidate_codes_considered:
    - {code: CHRIST, reason: "Coded at 0.7: revealed Christianity, miracles of Christ and the apostles, revealed law with rewards and penalties.", cites: [{source: S3, locator: "pp. 15–16"}, {source: S4, locator: "pp. 41–42, 117–118"}]}
    - {code: CLTHEI, reason: "Named alternative, not coded: a free personal God who works miracles and providential interpositions where men are 'nearly and highly concern'd'. Not coded because his books argue for revealed Christianity specifically, not a generic interventionist God.", cites: [{source: S3, locator: "pp. 157–160, 239–240"}]}
    - {code: CLASS_THEISM, reason: "Rejected: he rejects the scholastic notion of Nature and grounds laws in God's free will (voluntarism), not in Aristotelian-Thomist natures.", cites: [{source: S3, locator: "pp. 8, 158"}, {source: S2, locator: "§3.4.1"}]}
    - {code: DEISM, reason: "Rejected: he affirms revelation and miracles.", cites: [{source: S3, locator: "pp. 157, 160"}]}
  lio_axes:
    A_locus:
      value: 0
      basis: written_profession
      certainty: 0.7
      support: corroborated
      cites: [{source: S3, locator: "p. 158"}, {source: S4, locator: "pp. 14, 28, 33"}]
      how_known: "Two of his own published books (Free Enquiry + Christian Virtuoso); named alternative, so 0.7. Deepen D1: support single→corroborated (P48)."
      rationale: "Transcendent person outside the world: Free Enquiry — God is 'the Supream and Absolute Lord, and, if I may so speak, the Proprietor of the whole Creation', who 'established the Laws of Motion' and 'gave them to Matter, not to Himself' (S3, p. 158); the world is his artefact, not his body. Christian Virtuoso corroborates: the World was 'framed by an Author supremely Powerful, Wise, and Good' (S4, p. 14); God is 'the Supreme Lord and Governor of the World' and 'supremely perfect Author' of the works of Nature (S4, p. 33); 'Formation of the World out of the Universal Matter' required that 'an Incorporeal Substance gave Motion to a Body' (S4, p. 28). Named alternative: 1, since God continues his 'ordinary and general concourse' in the world (S3, p. 10)."
      alternatives:
        - {value: 1, note: "Ordinary and general concourse read as immanent presence rather than mere conservation of a distinct creation.", cites: [{source: S3, locator: "p. 10"}]}
    B_cause:
      value: 3
      basis: written_profession
      certainty: 0.7
      support: corroborated
      cites: [{source: S3, locator: "pp. 8, 10–11, 160, 239–240"}, {source: S1, locator: "'Scientific career', paragraph 2"}]
      how_known: "His own book; a named alternative, so 0.7."
      rationale: "Scored on his account of nature (P6). Law and regularity with a stated, limited exception. Brute matter 'managed by certain Laws of Local Motion, and upheld by his ordinary and general concourse' does what was designed (p. 8); the world was so contrived that 'there will be no necessity of extraordinary interpositions' (p. 10); his working science is mechanical and experimental (S1). The exception is stated: God 'sometimes (as in Divine Miracles)' recedes 'from what Men call the Laws of Nature' (p. 160). Named alternative: 2, since he also says God acts by miracles and, 'perhaps oftner than mere Philosophers imagine', through rational minds 'where Men [...] are nearly and highly concern'd' (pp. 239–240)."
    C_ledger:
      value: 0
      basis: written_profession
      certainty: 0.7
      cites: [{source: S4, locator: "pp. 41–42"}]
      how_known: "His own book, but the passage states the content of revealed law rather than arguing it, so 0.7 (indirect)."
      rationale: "Reward and punishment of persons: God has given man 'an explicite and positive Law, enforc'd by Threatning severe Penalties to the Stubborn Transgressors; and Promising, to the sincere Obeyers, Rewards' (pp. 41–42)."
    D_authority:
      value: 2
      basis: written_profession
      certainty: 0.7
      cites: [{source: S4, locator: "pp. 117–118"}, {source: S2, locator: "§4.8"}]
      how_known: "His own book; a named alternative, so 0.7."
      rationale: "Mixed. Reason keeps the judging role: the understanding is to 'Examine, whether the Testimony be indeed Divine', and reason takes help 'from Experience, whether Natural, or Supernatural' (p. 118); in nature, experiment rules (S1). But once a testimony is judged divine it 'ought to be [...] Believ'd, in what it clearly Teaches' (p. 118), including truths above reason such as the resurrection (S2, §4.8). Two domains, each with its own authority, so D 2 (same-pattern rule). Named alternative: 1, if the duty to believe a divine testimony above reason is read as revelation outranking observation."
    E_scope:
      value: 3
      basis: written_profession
      certainty: 0.7
      cites: [{source: S3, locator: "pp. 15–16, 160, 239–240"}]
      how_known: "His own book; a named alternative, so 0.7."
      rationale: "Scored on the world's order (P7). The same mechanical laws govern all bodies (pp. 8, 10–11), with a stated exception for people: miracles 'in reference to Man, the Noblest Visible Object of His Providence' (p. 160) and miracles 'pleaded by Christians on the behalf of their Religion' (pp. 15–16). Named alternative: 2, given the further providential interventions 'where Men [...] are nearly and highly concern'd' (pp. 239–240). The revealed law's rewards and penalties are scored on C."
  mid_basin:
    value: true
    certainty: 0.7
    cites: [{source: S3, locator: "pp. 8, 10–11, 158, 160"}]
    how_known: "P4 test: A_locus = 0 (≤ 1) at 0.7 and B_cause = 3 (≥ 3) at 0.7, B scored on his account of nature (P6). Both at certainty ≥ 0.7, so true. Certainty 0.7: no surer than the less certain of A and B (CODING_GUIDE §3). F = 3, so first-rank is met. If B's named alternative (2) were taken, the test would have no branch (TODO)."
  statements:
    - text: "if He but continue his ordinary and general concourse, there will be no necessity of extraordinary interpositions"
      cites: [{source: S3, locator: "p. 10"}]
      date: "1686"
      context: "Free Enquiry, Section II: the wisdom of God in the first fabric of the universe, against the scholastic idea of Nature as an intelligent overseer."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-10-02
    - text: "who is not only a self-existent and Independent Being, but the Supream and Absolute Lord, and, if I may so speak, the Proprietor of the whole Creation"
      cites: [{source: S3, locator: "p. 158"}]
      date: "1686"
      context: "Free Enquiry, on why God was not bound to make or govern bodies 'after the best manner'."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-10-02
    - text: "And Who, when He made the World, and established the Laws of Motion, gave them to Matter, not to Himself."
      cites: [{source: S3, locator: "p. 158"}]
      date: "1686"
      context: "Same passage."
      axes: [A_locus, B_cause]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-10-02

    - text: "That this vast, beautiful, orderly, and (in a word) many ways admirable System of things, that we call the World, was fram'd by an Author supremely Powerful, Wise, and Good, can scarce be deny'd by an intelligent and unprejudic'd Considerer."
      cites: [{source: S4, locator: "p. 14"}]
      date: "1690"
      context: "Christian Virtuoso: natural religion from the frame of the world."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-10-24
    - text: "God hath planted Notions and Principles in the Mind of Man, fit to make him sensible, that he ought to Adore God, as the most Perfect of Beings, the Supreme Lord and Governor of the World, the Author of his own Nature, and all his Enjoyments."
      cites: [{source: S4, locator: "p. 33"}]
      date: "1690"
      context: "Christian Virtuoso: natural religion; God as Author distinct from the world he governs."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-10-24
    - text: "the Formation of the World out of the Universal Matter, though this Action required, that an Incorporeal Substance gave Motion to a Body"
      cites: [{source: S4, locator: "p. 28"}]
      date: "1690"
      context: "Christian Virtuoso: articles of natural theology that exceed easy modus explanations; Incorporeal Substance as world-former."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-10-24
    - text: "in sometimes (as in Divine Miracles) receding from what Men call the Laws of Nature, as He did at first in establishing them"
      cites: [{source: S3, locator: "p. 160"}]
      date: "1686"
      context: "Free Enquiry: God may show as much wisdom and providence 'in reference to Man, the Noblest Visible Object of His Providence' in miracles as in setting the laws."
      axes: [B_cause, E_scope]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-10-02
    - text: "an explicite and positive Law, enforc'd by Threatning severe Penalties to the Stubborn Transgressors; and Promising, to the sincere Obeyers, Rewards suitable to his own Greatness and Goodness"
      cites: [{source: S4, locator: "p. 42"}]
      date: "1690"
      context: "Christian Virtuoso: what God has 'vouchsafed to Man' beyond natural religion; the passage continues that providence in bodies may be 'a Bridge' to revealed religion."
      axes: [C_ledger]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-10-02
    - text: "For here also the Understanding is to Examine, whether the Testimony be indeed Divine; and, whether a Divine Testimony ought to be (as It will easily perceive it should) Believ'd, in what it clearly Teaches"
      cites: [{source: S4, locator: "pp. 117–118"}]
      date: "1690"
      context: "Christian Virtuoso: the use of reason applied to supernatural revelation."
      axes: [D_authority]
      kind: "written profession (public)"
      verified_against: "primary transcription"
      verified_on: 2026-10-02
  changes_over_life:
    - {value: "Christian conversion experience in Geneva in his teens; devotional writing first, then mature works on reason, nature and revelation", year: "1639–1690", certainty: 1.0, cites: [{source: S2, locator: "§1 Life"}, {source: S1, locator: "'Theological activities'"}], how_known: "Two sources."}
  coder_notes: "Deepen D1 (2026-10-24): A support filled via S4 Christian Virtuoso (pp. 14, 28, 33) alongside Free Enquiry S3 p. 158; scores unchanged. Chart fill cue dark hollow→dark filled pending figures refresh. S3 and S4 are read in the Text Creation Partnership's keyboarded transcriptions of the EEBO page images (released CC0 on the TCP GitHub). Under decision P11 (2026-10-02) TCP transcriptions are authoritative copies under CODING_GUIDE §7 (scholarly keyed transcriptions of the named 1686 and 1690 editions, tied to their page images), so they are marked primary transcription and the 0.7 web-copy cap does not apply; the question the batch 4 coding run left open is settled; the long s (s) and spelling of S4 are kept as transcribed. Page numbers are the printed page numbers that TCP records. Every axis names an alternative score, so all are at 0.7 even though the basis would allow 1.0. CLTHEI and CLASS_THEISM are draft system files; CHRIST is a draft. Long s (ſ) in the TCP quotations is normalised to s (CODING_GUIDE §7); otherwise TCP spelling is kept."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Anglo-Irish aristocracy", certainty: 1.0, cites: [{source: S1, locator: "opening; 'Early life and education'"}, {source: S2, locator: "§1 Life"}], how_known: "Two sources."}
  religious_heritage_by_birth: {value: "Protestant (Church of Ireland / Anglo-Irish)", certainty: 0.7, cites: [{source: S6, locator: "lead / Early years: Anglo-Irish; Lismore Castle; Earl of Cork; devout Anglican"}, {source: S1, locator: "Early life and education"}], how_known: "Born at Lismore to the 1st Earl of Cork (Protestant Anglo-Irish aristocracy); Wikipedia marks him Anglo-Irish and a devout Anglican. Childhood parish practice not narrated in detail; heritage is the Ascendancy Protestant default. Context only (P19)."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "Protestant infant baptism expected for Cork family; no baptism register opened."}
  childhood_catechism: {value: UNKNOWN, how_known: "No childhood catechism curriculum named in S1–S6."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1659–1666", certainty: 0.7, cites: [{source: S1, locator: "'Scientific career' (air pump, 1659); paragraph on the mechanical philosophy (Origine of Formes and Qualities, 1666)"}], how_known: "From the air pump (1659–1660) to The Origine of Formes and Qualities (1666), the first and last listed lasting contributions (P29). Span check 2026-10-02 (P29, P30 and its addendum): was 1659–1668 ('the Oxford years'). The list ended in 1662, and S1 names the Origine of Formes (1666) among his most influential writings, so it was added and the span ends there."}
  age_at_first_lasting_contribution: {value: 32, certainty: 0.7, cites: [{source: S1, locator: "opening; 'Scientific career', paragraph 1"}], how_known: "Born 25 January 1627; air pump completed and used in 1659 (month not given), so 32 for all but the first weeks of the year."}
  first_evidence_of_lio_type_views: {value: "Free Enquiry: laws of motion upheld by God's ordinary concourse", year: 1686, certainty: 1.0, cites: [{source: S3, locator: "pp. 8, 10"}], how_known: "Earliest dated statement read; his earlier theological writings were not read."}
  lio_views_relative_to_major_work: {value: "unclear", rationale: "The texts read (1686, 1690) are after the Oxford work; when they were drafted was not checked.", certainty: 0.5, cites: [{source: S3, locator: "title page (1685/6)"}, {source: S4, locator: "title page (1690)"}], how_known: "Dates of the texts read."}
  worldview_during_major_work: {value: TODO}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "His method relies on experiment and observation and is reluctant to formulate general theories (S1).", certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 2"}], how_known: "Britannica."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S1, locator: "'Early life and education'"}], how_known: "Nothing on method in his schooling."}
  circle_present: {value: "no", rationale: "God is the Lord and Proprietor of a creation distinct from him; the laws were given 'to Matter, not to Himself' (S3, p. 158).", certainty: 0.7, cites: [{source: S3, locator: "p. 158"}], how_known: "His own words."}
  reading: "As belief, not finding: form absent (experimental method); circle absent (creator distinct from creation). The record does not test H1."
  notes: ""

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: christian_protestant
    detail: "Britannica calls him a devout Anglican and says he declined a bishopric. The Christian Virtuoso is his published Christian argument."
    cites: [{source: S1, locator: "Theological activities"}]
  conformity_pressure:
    level: unknown
    evidence: "No sanction for religious dissent is documented in the sources read."
  practice_gap:
    gap: aligned
    evidence: "The Christian Virtuoso calls God the supreme Lord who framed the world. No adult text in the file withdraws the Anglican record."
    cites: [{source: S4, locator: "p. 14"}]
institutions:
  - {value: "Hartlib Circle", role: "member and correspondent", years: "1647–c.1655", kind: other, certainty: 0.7, cites: [{source: S1, locator: "'Early life and education'"}], how_known: "Britannica."}
  - {value: "University of Oxford (Experimental Philosophy Club)", role: "resident natural philosopher; the club met at times in his lodgings", years: "c.1656–1668", kind: university, certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 1"}], how_known: "Britannica."}
  - {value: "Royal Society of London", role: "founding member; declined the presidency (1680)", years: "1660–1691", kind: "academy or learned society", certainty: 0.7, cites: [{source: S1, locator: "opening; 'Mature years in London'"}], how_known: "Britannica."}
collaborators:
  - {value: "Robert Hooke", roster_id: hooke-robert, relation: "student or assistant", note: "built the air pump with him (1659); later curator of experiments of the Royal Society", certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 1"}], how_known: "Britannica."}
  - {value: "George Starkey", relation: collaborator, note: "chemist of the Hartlib Circle who heightened his interest in experimental chemistry", certainty: 0.7, cites: [{source: S1, locator: "'Early life and education'"}], how_known: "Britannica."}
  - {value: "John Locke", roster_id: locke-john, relation: collaborator, note: "fellow member of the Oxford group", certainty: 0.7, cites: [{source: S1, locator: "'Scientific career', paragraph 1"}], how_known: "Britannica names Locke among the Oxford natural philosophers he was associated with."}
  - {value: "Katherine Jones, Viscountess Ranelagh", relation: family, note: "his sister; he lived and worked in her London house from 1668", certainty: 0.7, cites: [{source: S1, locator: "'Mature years in London'"}], how_known: "Britannica."}

review:
  roster_status_reason: {value: "Core in v8 (F 3: Claude, DeepSeek, Grok).", certainty: 0.7, cites: [{source: S5, locator: "roster.csv, rank 214"}], how_known: "Study roster."}
  controversies: []
  data_quality_flags:
    - "Birth and death dates as printed by Britannica, which does not say whether they are Old Style; Old Style is assumed in the calendar field."
    - "S3 and S4 read in TCP transcriptions, not in the page images; gaps marked 〈gap〉 by TCP (Hebrew in S3, p. 158) are not quoted."
    - "A support corroborated this deepen (S3+S4); chart fill dark hollow→dark filled deferred until figures refresh."
  open_questions:
    - "Read the Hunter and Davis Works of Robert Boyle (BW) text of the Free Enquiry and Christian Virtuoso for the modern edition's pages."
    - "Read Boyle's Account of Philaretus (autobiography) for the Geneva conversion in his own words."
    - "Settled this deepen: A support single→corroborated (S3+S4); hollow→filled when figures next refresh; values unchanged."

sources:
  - id: S1
    type: tertiary
    kind: encyclopedia
    author: "Lawrence M. Principe"
    citation: "Principe, Lawrence M. \"Robert Boyle.\" Encyclopaedia Britannica. https://www.britannica.com/biography/Robert-Boyle."
    url: "https://www.britannica.com/biography/Robert-Boyle"
    accessed: 2026-10-02
    reliability_note: "Signed article by a leading Boyle scholar (one page). Sections cited by heading."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, timing, lane_b, institutions, collaborators]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "J. J. MacIntosh and Peter Anstey"
    citation: "MacIntosh, J. J., and Peter Anstey. \"Robert Boyle.\" The Stanford Encyclopedia of Philosophy (first published 2002; substantive revision 2025). https://plato.stanford.edu/entries/boyle/."
    url: "https://plato.stanford.edu/entries/boyle/"
    accessed: 2026-10-02
    reliability_note: "Peer-reviewed reference article. Cited by section number."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, heritage, timing]
  - id: S3
    type: primary
    kind: "published work by the subject"
    author: "Robert Boyle"
    year: 1686
    citation: "Boyle, Robert. A Free Enquiry into the Vulgarly Receiv'd Notion of Nature. London: printed by H. Clark for John Taylor, 1685/6 [i.e. 1686]; published as 'by R.B., Fellow of the Royal Society'. Text Creation Partnership transcription of the EEBO page images, TCP A28982, https://raw.githubusercontent.com/textcreationpartnership/A28982/master/A28982.xml."
    url: "https://github.com/textcreationpartnership/A28982"
    accessed: 2026-10-02
    reliability_note: "His own book in the TCP keyboarded transcription (CC0), an authoritative copy under CODING_GUIDE §7 (decision P11). Page numbers are the printed numbers recorded by TCP."
    source_quality: "scholarly edition or monograph"
    used_for: [basics, contribution, worldview, timing, lane_b]
  - id: S4
    type: primary
    kind: "published work by the subject"
    author: "Robert Boyle"
    year: 1690
    citation: "Boyle, Robert. The Christian Virtuoso. London: printed by Edw. Jones for John Taylor, 1690; published as 'by T.H.R.B., Fellow of the Royal Society'. Text Creation Partnership transcription of the EEBO page images, TCP A28945, https://raw.githubusercontent.com/textcreationpartnership/A28945/master/A28945.xml."
    url: "https://github.com/textcreationpartnership/A28945"
    accessed: 2026-10-24
    reliability_note: "His own book in the TCP keyboarded transcription (CC0), with long s as printed; an authoritative copy under CODING_GUIDE §7 (decision P11). Page numbers are the printed numbers recorded by TCP. Deepen D1: A-locus corroboration from pp. 14, 28, 33."
    source_quality: "scholarly edition or monograph"
    used_for: [contribution, worldview]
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
    type: tertiary
    kind: encyclopedia
    author: "Wikipedia contributors"
    citation: "Wikipedia. \"Robert Boyle.\" English Wikipedia. https://en.wikipedia.org/wiki/Robert_Boyle. Read 2026-10-25 (lead: Anglo-Irish, devout Anglican; Early years: Lismore Castle, Earl of Cork)."
    url: "https://en.wikipedia.org/wiki/Robert_Boyle"
    accessed: 2026-10-25
    reliability_note: "Used for heritage/context (Anglo-Irish Protestant / Anglican) dual with Britannica; worldview scores rest on primary S3/S4 and SEP/Britannica already on file."
    source_quality: "reference entry"
    used_for: [heritage, basics]
---

# Robert Boyle

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter, like `[S1, p. 12]`.

## Summary

Robert Boyle (1627–1691), Anglo-Irish natural philosopher, built the air pump with Hooke, gave his name to the gas law and attacked the Aristotelian and Paracelsian theories of matter in The Sceptical Chymist [S1]. A devout Anglican and Christian apologist [S1; S2], he held that God made the world a lawful machine upheld by his "ordinary and general concourse" and sometimes recedes from its laws in miracles [S3, pp. 10, 160]. primary_system CHRIST at 0.7 (CLTHEI named). A 0 @0.7 support corroborated (S3+S4), B 3 @0.7 corroborated, C 0, D 2, E 3, all at 0.7; mid_basin true (0.7). Deepen D1: A hollow→filled pending figures refresh.

## Life and work

Eton, a grand tour with a tutor (Geneva, Florence), Stalbridge and the Hartlib Circle, Oxford (c.1656–68), then London with his sister Lady Ranelagh [S1].

## Contribution and impact

Air-pump experiments (1659–60), Boyle's law (1662), The Sceptical Chymist (1661) and the corpuscular philosophy [S1].

## Childhood and education

Fourteenth child of the 1st Earl of Cork; a Christian conversion in Geneva in his teens [S1; S2, §1].

## Adult working worldview

Laws of motion given by God "to Matter, not to Himself" [S3, p. 158]; Christian Virtuoso: World framed by a supreme Author / Incorporeal Substance [S4, pp. 14, 28, 33]; miracles as the stated exception [S3, p. 160]; revealed law with rewards and penalties [S4, p. 42]; reason judges whether a testimony is divine, then believes what it clearly teaches [S4, pp. 117–118].

## Heritage (context only)

Anglo-Irish aristocracy [S1]. Context only.

## Timing

First lasting contribution 1659, the air pump completed with Hooke, at about 32 [S1]. The worldview texts read are from 1686 and 1690.

## Lane B notes (labeled belief model)

Everything in this section is Lane B: labeled belief, not a finding. Form absent; circle absent.

## Open questions

- The Hunter and Davis edition; the Account of Philaretus.
- Settled D1: A support corroborated (S3+S4); dark hollow→dark filled when figures next refresh.

## Research log

- 2026-10-24: Deepen D1. Corroborated A 0 via Christian Virtuoso TCP (pp. 14, 28, 33) beside Free Enquiry p. 158. B/mid/primary unchanged. Chart-moving YES (fill only). P47 on S1–S5. No fallacy_catalog; figures not refreshed.
- 2026-10-02: Read Britannica (Principe), SEP (MacIntosh and Anstey), and the TCP transcriptions of the Free Enquiry (A28982) and The Christian Virtuoso (A28945).
