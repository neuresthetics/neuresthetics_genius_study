---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-26)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-26
  last_updated: 2026-12-31
  change_log:
    - {date: 2026-12-31, by: "Grok Bot", summary: "Read the karamat chapter of Nafahat al-uns on Ganjoor. In his own Persian he lists breaches of custom, including raising the dead, walking on water, and flight, and he says that when God makes a friend the place of complete power, that friend can effect any change in the matter of the world, the act being God's. B moves from unknown to 2 at 0.5. A stays 2 at 0.5. mid_basin is below the bar because both axes are at 0.5. He would plot faded. The Abidi edition was not opened. Draft, not reviewed."}
    - {date: 2026-12-26, by: "Grok Bot", summary: "Record created. Life from Encyclopaedia Iranica and Britannica Kids. A 2 at 0.5 from the Lawa'ih in the 1906 Whinfield translation: the Truth transcends all manifestations, and the same treatise says the One Real Being is immanent in all substances. B UNKNOWN: the treatise does not say whether physical events have exceptions. Would not plot. Draft, not reviewed."}

identity:
  id: jami
  display_name: "Jami"
  roster:
    canonical_name: "Jami"
    rank: 851
    F: 1
    models: [Gemini]
    band: "single-source (1)"
    status: core
    field: poetry
    field_bucket: literature
  full_name: {value: "Abd al-Rahman Nur al-Din Jami", certainty: 1.0, cites: [{source: S1, locator: "Jami"}, {source: S3, locator: "Mowlanā Nūr Od-dīn"}], how_known: "Iranica and Britannica Kids agree on the name, with different transliteration."}
  native_name: {value: UNKNOWN, how_known: "The Persian printing was not opened."}
  aliases:
    - {name: "Jami", kind: "pen or art name", cites: [{source: S2, locator: "penname"}]}
    - {name: "Nur al-Din Abd al-Rahman", kind: "title or honorific", cites: [{source: S3, locator: "Nūr Od-dīn"}]}

basics:
  birth:
    date: {value: "1414-11-07", certainty: 1.0, cites: [{source: S1, locator: "November 7, 1414"}, {source: S3, locator: "Nov. 7, 1414"}], how_known: "Iranica and Britannica Kids agree."}
    place: {value: "Kharjerd, near Jam", modern_name: "Kharjerd, Iran", polity_then: "Timurid Khorasan", certainty: 0.5, cites: [{source: S2, locator: "Ḵarjerd"}, {source: S3, locator: "district of Jam"}], how_known: "Iranica says he was born in the hamlet of Kharjerd. Britannica Kids says the district of Jam. The modern country was not settled from a gazetteer on the pages used. Held at 0.5.", alternatives: [{value: "district of Jam", cites: [{source: S3, locator: "district of Jam"}], note: "Britannica Kids."}]}
  death:
    date: {value: "1492-11-09", certainty: 1.0, cites: [{source: S2, locator: "November 9, 1492"}, {source: S3, locator: "Nov. 9, 1492"}], how_known: "Iranica and Britannica Kids agree."}
    place: {value: "Herat", modern_name: "Herat, Afghanistan", polity_then: "Timurid Herat", certainty: 1.0, cites: [{source: S2, locator: "Herat"}, {source: S3, locator: "Herāt"}], how_known: "Iranica and Britannica Kids agree."}
  first_lasting_contribution_year: {value: 1463, certainty: 0.7, cites: [{source: S2, locator: "1463"}], how_known: "Iranica says he first compiled his divan in 1463. The 1452 treatise on riddles is named as an early surviving work and was not listed as a lasting contribution."}
  era_bucket: {value: "1400 to 1599", certainty: 0.7, cites: [{source: S2, locator: "1463"}], how_known: "1463 is in this bucket (P2)."}
  region_of_birth: {value: "Middle East and North Africa", certainty: 0.5, cites: [{source: S2, locator: "Ḵarjerd"}], how_known: "Kharjerd is placed in Khorasan between Mashhad and Herat. If the hamlet is in modern Iran, the region is Middle East and North Africa. Held at 0.5 because the modern country was not confirmed on a gazetteer.", alternatives: [{value: "South Asia", cites: [{source: S2, locator: "between Mashad and Herat"}], note: "If Kharjerd is on the Afghan side, the region is South Asia. Afghanistan stays South Asia in regions.csv."}]}
  region_of_work: {value: "South Asia", certainty: 0.7, cites: [{source: S2, locator: "Herat"}, {source: S3, locator: "Herāt"}], how_known: "The long work is at Herat. Herat is in modern Afghanistan. Afghanistan stays South Asia in regions.csv."}
  sex_as_recorded: {value: "male", certainty: 0.7, cites: [{source: S2, locator: "he"}], how_known: "Iranica uses he."}
  languages_of_work: {value: [Persian, Arabic], certainty: 0.7, cites: [{source: S2, locator: "Persian and Arabic"}], how_known: "Iranica."}
  occupations: {value: ["poet", "scholar", "Sufi"], certainty: 0.7, cites: [{source: S1, locator: "poet, scholar, and Sufi"}], how_known: "Iranica."}

contribution:
  primary_domain: literature
  era_bucket: medieval
  fields: {value: ["Persian poetry", "Sufi prose"], certainty: 0.7, cites: [{source: S2, locator: "Haft owrang"}, {source: S3, locator: "Haft Awrang"}], how_known: "The divan, the Haft Awrang, and the Sufi treatises. The coarse band is medieval."}
  lasting_original_contributions:
    - {value: "Divan, first compiled in 1463", year: 1463, kind: work, lasting: "Iranica says the first compilation was dedicated to Abu Sa'id, and that the lyric corpus remained the core of the later recensions.", certainty: 0.7, cites: [{source: S2, locator: "1463"}], how_known: "Iranica. The poems were not opened."}
    - {value: "Yusuf and Zuleykha, in the Haft Awrang", year: 1483, kind: work, lasting: "Iranica calls it the most celebrated of his mathnawis. Britannica Kids names the Haft Awrang as the most famous collection.", certainty: 1.0, cites: [{source: S2, locator: "1483"}, {source: S3, locator: "Yūsof o-Zalīkhā"}], how_known: "Iranica and Britannica Kids."}
    - {value: "Final recension of the divan", year: 1491, kind: work, lasting: "Iranica says the final recension was prepared at the request of Ali Shir Nava'i in 1491.", certainty: 0.7, cites: [{source: S2, locator: "1491"}], how_known: "Iranica. This is the latest listed lasting contribution."}
  evidence_of_impact:
    - {value: "Iranica says that at his death he was the most renowned writer in the Persian-speaking world.", kind: other, certainty: 0.7, cites: [{source: S2, locator: "most renowned writer"}], how_known: "Iranica."}
  major_works:
    - {value: "Divan", year: 1463, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1463"}], how_known: "Iranica."}
    - {value: "Yusuf and Zuleykha", year: 1483, kind: book, certainty: 1.0, cites: [{source: S2, locator: "1483"}, {source: S3, locator: "Yūsof o-Zalīkhā"}], how_known: "Iranica and Britannica Kids."}
    - {value: "Lawa'ih", year: 1465, kind: book, certainty: 0.5, cites: [{source: S2, locator: "1465-66"}], how_known: "Iranica dates the composition 1465-66. A later paragraph of the same article ties a dedication to the 1472 journey. Held at 0.5.", alternatives: [{value: "1472", cites: [{source: S2, locator: "Lawāyehá"}], note: "The pilgrimage paragraph."}]}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The divan and Yusuf and Zuleykha are lasting original work in Persian poetry.", certainty: 0.7, cites: [{source: S2, locator: "most celebrated"}], how_known: "Iranica."}

childhood:
  family_religion: {value: UNKNOWN, how_known: "Iranica says his father's house was frequented by the learned and the pious. It does not name a family confession beyond that."}
  family_religious_practice: {value: UNKNOWN, how_known: "Not stated."}
  parents_and_household:
    - {value: "Father Ahmad Dashti, a prominent member of the community at Jam.", role: father, certainty: 0.7, cites: [{source: S2, locator: "Aḥmad Dašti"}], how_known: "Iranica."}
  household_circumstances: {value: "Iranica says the father had the learning and the means to give Jami his earliest education in Persian and Arabic.", certainty: 0.7, cites: [{source: S2, locator: "earliest education"}], how_known: "Iranica."}
  schooling:
    - {value: "Further study in Herat, then Samarqand, in theology, Arabic grammar, and literature.", stage: other, certainty: 0.7, cites: [{source: S2, locator: "Samarqand"}], how_known: "Iranica."}
  early_mathematics: {value: "advanced mathematics", certainty: 0.5, cites: [{source: S2, locator: "astronomy and mathematics"}], how_known: "Iranica says his studies in his twenties included astronomy and mathematics. Held at 0.5 because the childhood syllabus is not separated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: ["Persian", "Arabic"], certainty: 0.7, cites: [{source: S2, locator: "Persian and Arabic letters"}], how_known: "Iranica."}
  notable_events: []

worldview:
  unit: "adult working worldview"
  working_years: {value: "1463-1491", certainty: 0.7, cites: [{source: S2, locator: "1463"}, {source: S2, locator: "1491"}], how_known: "Equals timing.major_work_period."}
  nominal_affiliations:
    - {value: "Naqshbandi Sufi order", certainty: 0.7, cites: [{source: S4, locator: "Naqšbandiya"}], how_known: "Iranica, Jami ii. Membership is not itself the worldview code."}
  self_described_science_religion_relation: {value: UNKNOWN, how_known: "The Lawa'ih criticizes theologians and philosophers beside the Sufis. That is a ranking of knowers, not a sentence on how science stands to religion."}
  primary_system: {value: ISLAM, basis: written_profession, certainty: 0.5, cites: [{source: S5, locator: "Musulman"}], how_known: "The Lawa'ih opens with prayers to the Lord and asks to be made a Muslim. Sufi practice stays under ISLAM, as in the Rumi and Ghazali records. Certainty 0.5 because the page is an unofficial web copy of the 1906 translation, and because the preface says he is a mouthpiece. Alternative PANENT if the wahdat sentences are the working metaphysics rather than the confession.", alternatives: [{value: PANENT, note: "If the Lawa'ih doctrine that the Truth transcends manifestations and is the inner reality of the universe is the system, the code is PANENT. The prayers still sit inside Islam.", cites: [{source: S5, locator: "transcends all manifestations"}]}]}
  secondary_system: {value: UNKNOWN, how_known: "No second system. The Sufi writing stays under ISLAM."}
  candidate_codes_considered:
    - {code: ISLAM, reason: "The Lawa'ih prayers and the Muslim confession."}
    - {code: PANENT, reason: "The alternative. The treatise keeps a Truth that transcends manifestations and is the inner reality of the universe."}
    - {code: PANT, reason: "Against: he says the Truth transcends all manifestations, and that the Truth remains when the world is gathered back. That is not the circle in which God is the world and nothing beyond it."}
    - {code: CLASS_THEISM, reason: "Against: the Lawa'ih criticizes the philosophers."}
  lio_axes:
    A_locus: {value: 2, basis: written_profession, certainty: 0.5, cites: [{source: S5, locator: "transcends all manifestations"}, {source: S5, locator: "immanent in all these substances"}], how_known: "Scored on the locus. Flash XIII says the Truth transcends all manifestations, and is unknowable and invisible. Flash XVII says the One Real Being is for ever immanent in all these substances. Flash XXV says the universe is the outward expression of the Truth, and that the Truth remains when the world is gathered back. Certainty 0.5 because the Persian was not opened, the page is an unofficial web copy of the 1906 translation, and the preface says he is a mouthpiece. Alternative 1 if transcendence is the locus and immanence is only presence in the manifestations. Alternative 3 if 'in the world He is the world' identifies the Truth with the world.", alternatives: [{value: 1, note: "If immanence is only manifestation and the locus is the transcendent Truth, A is 1.", cites: [{source: S5, locator: "transcends all manifestations"}]}, {value: 3, note: "If the identity sentences make the Truth the world, A is 3. Flash XXV also says the Truth remains when the world is gathered back.", cites: [{source: S5, locator: "identical with the universe"}]}], rationale: "Mixed: the Truth transcends all manifestations, and the same treatise places the One Real Being in all substances and calls the universe His outward expression. Not only outside the world, and not only the world."}
    B_cause:
      value: 2
      basis: written_profession
      certainty: 0.5
      support: single
      cites: [{source: S7, locator: "انواع خوارق عادات"}, {source: S7, locator: "در هیولای عالم هر نوع تصرفی"}]
      rationale: "Scored on the account of nature (P6). He is not a scientist under P30. In the opening of Nafahat al-uns he lists kinds of breach of custom: raising the dead, walking on water, flight in the air, presence in two places at once, and food brought with no apparent cause. He then says that when God makes one of His friends the place of complete power, that friend can effect whatever change he wills in the matter of the world, and that the act is God's. That is miracles as a live part of how events go, so B is 2. Alternative 3 if the list is only a traditional taxonomy and the later quotation, in which the elite treat popular wonders as a breach of custom rather than the true karamat, is his last word. Iranica says he disdained miraculous feats as something to aspire to; that is about the Sufi's aim, not a denial that such events occur. Certainty 0.5 because the page is an unofficial web copy, the Abidi edition was not opened, and the alternative is named."
      how_known: "His Persian, read on Ganjoor. One source. The Arabic quotation that follows is reported speech and is not the scoring sentence (P42)."
      alternatives:
        - {value: 3, note: "If the list only names a received category, and the quoted preference for inner karamat limits the exception, B is 3.", cites: [{source: S7, locator: "قال بعض کبراء العارفین"}, {source: S4, locator: "disdain for miraculous visions and feats"}]}
    C_ledger: {value: UNKNOWN, how_known: "The flashes read do not state a ledger of reward or punishment."}
    D_authority: {value: UNKNOWN, how_known: "The treatise prefers Sufi insight to the theologians and the philosophers. It does not rank revelation against observation of nature."}
    E_scope: {value: UNKNOWN, how_known: "Nothing read on whether one order covers every kind of being (P7)."}
  mid_basin: {value: BELOW_THRESHOLD, how_known: "A is 2 at 0.5 and B is 2 at 0.5. A needed axis is scored only at 0.5, so the test stays below the bar (P4, P10). A at 2 would also fall between the branches if both axes reached 0.7.", note: "He would plot faded."}
  statements:
    - text: "The essence of the 'Truth' most glorious and most exalted is nothing but Being. His Being is not subject to defect or diminution. He is untouched by change or variation, and is exempt from plurality and multiplicity; He transcends all manifestations, and is unknowable and invisible."
      cites: [{source: S5, locator: "Flash XIII"}]
      date: "1465"
      context: "Lawa'ih, Flash XIII, in the Whinfield and Kazvini English of 1906. The composition year follows Iranica's 1465-66 date, held with that date's caveat."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The Persian was not opened. The preface says the author plays the part of interpreter."
    - text: "The Majesty of the One Real Being, viewed under the aspect of the 'Unity of the Whole,' which comprehends all His modes, both Divine and mundane, is for ever immanent in all these substances, and manifesting Himself in them."
      cites: [{source: S5, locator: "Flash XVII"}]
      date: "1465"
      context: "Lawa'ih, Flash XVII, same translation."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "Read with Flash XIII. The two sentences together are why A is 2."
    - text: "Therefore the universe is the outward visible expression of the 'Truth,' and the 'Truth' is the inner unseen reality of the universe. The universe before it was evolved to outward view was identical with the 'Truth'; and the 'Truth' after this evolution is identical with the universe."
      cites: [{source: S5, locator: "Flash XXV"}]
      date: "1465"
      context: "Lawa'ih, Flash XXV. The next verse says the Truth would still remain if the world were gathered back into the Whole."
      axes: [A_locus]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-26
      note: "The identity sentence is the alternative reading toward A 3. It was not taken as the value."
    - text: "انواع خوارق عادات بسیار است، چون ایجاد معدوم و اعدام موجود و اظهار امری مستور و ستر امری ظاهر و استجابت دعا و قطع مسافت بعیده در مدت اندک و اطلاع بر امور غایبه از حس و اخبار از آن و حاضر شدن در زمان واحد در امکنهٔ مختلفه و احیای موتی و اماتهٔ احیا و سماع کلام حیوانات و نباتات و جمادات از تسبیح و غیر آن و احضار طعام و شراب در وقت حاجت بی‌سببی ظاهر، و غیر ذلک من فنون الأعمال النّاقضة للعادة، کالمشی علی الماء و السّیاحة فی الهواء"
      cites: [{source: S7, locator: "opening list of breaches of custom"}]
      date: "1478"
      context: "Nafahat al-uns, the chapter on the kinds of karamat and breaches of custom. Completed in 883 AH, inside the working years."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Coder's translation: the kinds of breach of custom are many, including raising the dead, walking on water, and flight in the air. The Abidi edition was not opened."
    - text: "و بالجمله چون حضرت حق - سبحانه و تعالی - یکی از دوستان خود را مظهر قدرت کاملهٔ خود گرداند، در هیولای عالم هر نوع تصرفی که خواهد تواند کرد، و بالحقیقه آن تأثیر و تصرّف حضرت حق است - سبحانه و تعالی - که در وی ظاهر می‌شود و وی در میان نی."
      cites: [{source: S7, locator: "هیولای عالم"}]
      date: "1478"
      context: "Same chapter, immediately after the list and before the quotation from some of the great knowers."
      axes: [B_cause]
      kind: "written profession (public)"
      verified_against: "unofficial web copy"
      verified_on: 2026-12-31
      note: "Coder's translation: when God makes one of His friends the place of His complete power, that friend can effect whatever change he wills in the matter of the world, and in truth the act is God's."
  changes_over_life: []
  coder_notes: "Coder's call: A 2 at 0.5 from the Lawa'ih, with 1 and 3 as alternatives. B 2 at 0.5 from the Nafahat chapter on breaches of custom, with 3 as the alternative. primary_system ISLAM at 0.5, alternative PANENT. He would plot faded. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "Persian, of a family that had come from the Dasht district of Isfahan.", certainty: 0.7, cites: [{source: S2, locator: "Dašt"}], how_known: "Iranica. Context only."}
  religious_heritage_by_birth: {value: UNKNOWN, how_known: "Not stated."}
  baptism_or_initiation: {value: "Initiation under Sa'd al-Din Kashghari, after a return from Samarqand.", certainty: 0.5, cites: [{source: S2, locator: "Saʿd-al-Din"}], how_known: "Iranica. The dream story is questioned by the article. Held at 0.5. Context only."}
  childhood_catechism: {value: UNKNOWN, how_known: "Not stated."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1463-1491", certainty: 0.7, cites: [{source: S2, locator: "1463"}, {source: S2, locator: "1491"}], how_known: "From the first divan to the final recension."}
  age_at_first_lasting_contribution: {value: 49, certainty: 0.7, cites: [{source: S1, locator: "1414"}, {source: S2, locator: "1463"}], how_known: "1463 minus 1414."}
  first_evidence_of_lio_type_views: {value: UNKNOWN, how_known: "A is 2, which is not 3 or 4. B is 2, which is not 3 or 4."}
  lio_views_relative_to_major_work: {value: "no LIO-type views found", rationale: "A is 2, and B is 2. Neither axis is 3 or 4.", certainty: 0.5, cites: [{source: S5, locator: "Flash XIII"}, {source: S7, locator: "خوارق عادات"}], how_known: "The Lawa'ih and the Nafahat."}
  worldview_during_major_work: {value: "The Lawa'ih states the mixed locus. The Nafahat, completed in 1478, treats breaches of custom as acts God works through His friends.", certainty: 0.5, cites: [{source: S5, locator: "Flash XIII"}, {source: S7, locator: "هیولای عالم"}], how_known: "Both works fall in the working years. The Lawa'ih date is held with the 1465-66 caveat."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The listed work is poetry and Sufi prose. No geometric form of nature was read.", certainty: 0.5, cites: [{source: S2, locator: "poet"}], how_known: "Iranica. Lane B only."}
  form_acquired: {value: "unclear", certainty: 0.5, cites: [{source: S2, locator: "mathematics"}], how_known: "The twenties included mathematics. That is not a documented geometric form of nature. Lane B only."}
  circle_present: {value: "unclear", rationale: "The Lawa'ih places the Truth in the world and also says the Truth remains when the world is gathered back. That is not scored here as the circle.", certainty: 0.5, cites: [{source: S5, locator: "Flash XXV"}], how_known: "The treatise. Lane B only."}
  reading: "Lane B, as belief, not a finding. A mixed locus with B unknown is not a completed mid-basin case. The fear hypothesis is not applied."
  notes: "The Lawa'ih is Lane A."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: muslim
    detail: "The Lawa'ih asks the Lord to make him a Muslim, and the prayers address the Lord."
    cites: [{source: S5, locator: "Musulman"}]
  conformity_pressure:
    level: moderate
    evidence: "Iranica says verses from the Chain of Gold led to a public assembly in Baghdad at which he had to defend himself. He was able to clear himself."
    cites: [{source: S2, locator: "public assembly"}]
  practice_gap:
    gap: aligned
    evidence: "The Lawa'ih prayers match the Muslim affiliation. The Baghdad verses are an intra-Muslim dispute, not a departure from Islam."
    cites: [{source: S5, locator: "Musulman"}, {source: S2, locator: "rawāfeż"}]

institutions: []
collaborators:
  - {value: "Ali Shir Nava'i, vizier and disciple", relation: "student or assistant", certainty: 0.7, cites: [{source: S2, locator: "ʿAlišir"}], how_known: "Iranica. No roster id was checked."}
  - {value: "Ubayd Allah Ahrar, Naqshbandi guide", relation: mentor or employer, certainty: 0.7, cites: [{source: S2, locator: "Aḥrār"}], how_known: "Iranica. No roster id was checked."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 1.", certainty: 0.7, cites: [{source: S6, locator: "roster.csv rank 851"}], how_known: "The study roster."}
  controversies:
    - {value: "Iranica records a public assembly in Baghdad over verses that attack religious dissenters.", certainty: 0.7, cites: [{source: S2, locator: "Baghdad"}], how_known: "Iranica."}
  data_quality_flags:
    - "The Lawa'ih was read in an unofficial web copy of the 1906 English, not in Persian."
    - "The Nafahat chapter was read on Ganjoor. The Abidi critical edition was not opened."
    - "The birth hamlet's modern country was not confirmed on a gazetteer."
    - "The Lawa'ih date differs between 1465-66 and the pilgrimage dedication on the same Iranica page."
  open_questions:
    - "The Abidi edition of the Nafahat chapter, checked against the Ganjoor copy."
    - "The Persian of Flash XIII and Flash XVII, checked against the translation."

sources:
  - id: S1
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Iranica"
    citation: "Encyclopaedia Iranica. Jami. Overview. Born Kharjerd-e Jam, 7 November 1414. Died Herat, 9 November 1492. Persian poet, scholar, and Sufi. https://www.iranicaonline.org/articles/jami/"
    url: "https://www.iranicaonline.org/articles/jami/"
    accessed: 2026-12-26
    reliability_note: "The signed overview page. Used with the life article for the dates."
    source_quality: "reference entry"
    used_for: [identity, basics]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Paul E. Losensky, Encyclopaedia Iranica"
    citation: "Losensky, Paul E. Jami i. Life and Works. Encyclopaedia Iranica. Published 15 December 2008, updated 15 October 2012. Born Kharjerd. Died Herat, 9 November 1492. Divan first compiled 1463. Yusuf and Zuleykha 1483. Final divan 1491. Lawa'ih 1465-66. Baghdad assembly. https://www.iranicaonline.org/articles/jami-i/"
    url: "https://www.iranicaonline.org/articles/jami-i/"
    accessed: 2026-12-26
    reliability_note: "A signed scholarly encyclopedia entry. Used for the life and the works. Not used alone for the locus score."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, worldview, timing, collaborators, heritage, religion_conformity, review]
  - id: S3
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Britannica Kids. Jami. Born 7 November 1414, district of Jam. Died 9 November 1492, Herat. Haft Awrang, including Yusuf and Zuleykha. Lawa'ih. https://kids.britannica.com/scholars/article/J%C4%81m%C4%AB/43323"
    url: "https://kids.britannica.com/scholars/article/J%C4%81m%C4%AB/43323"
    accessed: 2026-12-26
    reliability_note: "An unsigned Britannica Kids page. Used as a second source for the dates and the famous works."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S4
    type: secondary
    kind: encyclopedia
    author: "Hamid Algar, Encyclopaedia Iranica"
    citation: "Algar, Hamid. Jami ii. And Sufism. Encyclopaedia Iranica. Published 15 December 2008. Naqshbandi affiliation. Lawa'ih as an exposition of wahdat al-wujud. https://www.iranicaonline.org/articles/jami-ii/"
    url: "https://www.iranicaonline.org/articles/jami-ii/"
    accessed: 2026-12-26
    reliability_note: "A signed scholarly encyclopedia entry. Used for the order. The locus score uses the treatise, not this summary."
    source_quality: "reference entry"
    used_for: [worldview]
  - id: S5
    type: primary
    kind: published work by the subject
    author: "Abd al-Rahman Jami, translated by E. H. Whinfield and Mirza Muhammad Kazvini"
    citation: "Jami. Lawa'ih. Translated by E. H. Whinfield and Mirza Muhammad Kazvini. London: Royal Asiatic Society, 1906. Read in the Mashraba Reader web copy. Flash XIII: the Truth transcends all manifestations. Flash XVII: the One Real Being is for ever immanent in all these substances. Flash XXV: the universe is the outward expression of the Truth. Preface: the author is a mouthpiece. https://www.mashraba.org/read/lawaih"
    url: "https://www.mashraba.org/read/lawaih"
    accessed: 2026-12-26
    reliability_note: "The person's treatise in a public-domain translation, read in an unofficial web copy. The Persian was not opened. Capped at 0.5 for the locus."
    source_quality: "unofficial web copy"
    used_for: [worldview, religion_conformity, timing]
  - id: S6
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-26
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
  - id: S7
    type: primary
    kind: published work by the subject
    author: "Abd al-Rahman Jami"
    citation: "Jami. Nafahat al-uns, the chapter on the kinds of karamat and breaches of custom. Completed 883/1478. Read on Ganjoor: https://ganjoor.net/jami/nafahat/sh9. The list includes raising the dead, walking on water, and flight. He says the friend of God can effect any change in the matter of the world, and that the act is God's."
    url: "https://ganjoor.net/jami/nafahat/sh9"
    accessed: 2026-12-31
    reliability_note: "His Persian, read in an unofficial web copy. The Abidi edition of 1991 was not opened. Capped at 0.5."
    source_quality: "unofficial web copy"
    used_for: [worldview, timing]
  - id: S8
    type: secondary
    kind: encyclopedia
    author: "Süleyman Uludağ, TDV İslâm Ansiklopedisi"
    citation: "Uludağ, Süleyman. Nefehâtü'l-üns. TDV İslâm Ansiklopedisi. The work was written in 883/1478 at the request of Ali Shir Nava'i. The introduction explains walaya, miracle, karamat, and istidraj. https://islamansiklopedisi.org.tr/nefehatul-uns"
    url: "https://islamansiklopedisi.org.tr/nefehatul-uns"
    accessed: 2026-12-31
    reliability_note: "A signed encyclopedia entry. Used for the date and the place of the chapter. The B score uses the Persian, not this summary."
    source_quality: "reference entry"
    used_for: [worldview, timing]
---

# Jami

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Jami was born on 7 November 1414 at Kharjerd and died at Herat on 9 November 1492 [S1][S2][S3]. The divan was first compiled in 1463, and Yusuf and Zuleykha is 1483 [S2]. In the Lawa'ih he says the Truth transcends all manifestations, and that the One Real Being is immanent in all substances [S5]. In the Nafahat he lists breaches of custom and says the friend of God can change the matter of the world [S7]. A is 2 at 0.5. B is 2 at 0.5. He would plot faded. The chart image was not redrawn.

## Life and work

Kharjerd, Jam, Herat, Samarqand, and the pilgrimage [S2].

## Contribution and impact

The span used is 1463 to 1491 [S2].

## Childhood and education

The father gave the earliest education in Persian and Arabic [S2].

## Adult working worldview

The Lawa'ih states both transcendence and immanence [S5]. The Nafahat treats breaches of custom as acts God works through His friends [S7]. A is 2 at 0.5. B is 2 at 0.5. He would plot faded.

## Heritage (context only)

Persian, of a family from the Dasht district [S2].

## Timing

The age at the first lasting work is 49. No axis was scored at 3 or 4. The Nafahat was completed in 1478, inside the working years [S8].

## Lane B notes (labeled belief model)

The listed work is poetry and Sufi prose [S2]. The circle was not scored. Belief, not a finding.

## Open questions

The Abidi edition of the Nafahat chapter. The Persian of the scored flashes.

## Research log

- 2026-12-26: Read Encyclopaedia Iranica, Jami, Jami i, and Jami ii.
- 2026-12-26: Read Britannica Kids on Jami.
- 2026-12-26: Read the Lawa'ih in the Mashraba copy of the 1906 translation, Flashes XIII, XVII, and XXV.
- 2026-12-31: Read the karamat chapter of Nafahat al-uns on Ganjoor, and Uludag on the date. B moves from unknown to 2 at 0.5. He would plot faded.
