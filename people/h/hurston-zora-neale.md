---
record:
  record_type: person
  schema_version: "1.4"
  record_version: 2
  review_status: "draft — unreviewed"
  collected_by: "Grok Bot (agent run for Jason, 2026-12-08)"
  model_used: "Grok 4.7; direct reads of the cited pages"
  collected_on: 2026-12-08
  last_updated: 2026-12-12
  change_log:
    - {date: 2026-12-12, by: "Grok Bot", summary: "Checked the religion chapter against a transcription of the 1942 Lippincott edition. The scored sentences match. The web copy's 'Universe' is 'universe' in that text. Scores unchanged. Page images were not viewed."}
    - {date: 2026-12-08, by: "Grok Bot", summary: "Record created. Life from the Britannica scholars and students articles. Dust Tracks on a Road, the religion chapter, read as a continuous web text. primary_system BELOW_THRESHOLD. A 4 at 0.7 (alt 3). B 3 at 0.5 under P41 (alt 4). C 4 at 0.7. D 4 at 0.7 (alt 3). E 4 at 0.7. mid_basin false at 0.7. Would plot, faded and hollow. The 1942 printing was not opened. Draft, not reviewed."}

identity:
  id: hurston-zora-neale
  display_name: "Zora Neale Hurston"
  roster:
    canonical_name: "Zora Neale Hurston"
    rank: 413
    F: 2
    models: [DeepSeek, Gemini]
    band: "extended (2)"
    status: core
    field: literature-anthropology
    field_bucket: literature
  full_name: {value: "Zora Neale Hurston", certainty: 0.7, cites: [{source: S2, locator: "title"}, {source: S3, locator: "title"}], how_known: "Britannica scholars and students."}
  native_name: {value: "Zora Neale Hurston", certainty: 0.7, cites: [{source: S2, locator: "title"}], how_known: "The English name on the encyclopedia article. No other form was in the pages read."}
  aliases: []

basics:
  birth:
    date: {value: "1891-01-07", certainty: 0.7, cites: [{source: S2, locator: "born January 7, 1891"}, {source: S3, locator: "born on Jan. 7, 1891"}], how_known: "Both Britannica articles give 7 January 1891. She claimed 1901 in Eatonville. The articles say that claim was wrong."}
    place: {value: "Notasulga, Alabama", modern_name: "Notasulga, Alabama, United States", polity_then: "United States", certainty: 0.7, cites: [{source: S2, locator: "Notasulga, Alabama"}, {source: S3, locator: "Notasulga, Ala."}], how_known: "Britannica scholars and students. She moved to Eatonville, Florida, as a small child."}
  death:
    date: {value: "1960-01-28", certainty: 0.7, cites: [{source: S2, locator: "died January 28, 1960"}, {source: S3, locator: "died on Jan. 28, 1960"}], how_known: "Britannica scholars and students."}
    place: {value: "Fort Pierce, Florida", modern_name: "Fort Pierce, Florida, United States", certainty: 0.7, cites: [{source: S2, locator: "Fort Pierce, Florida"}, {source: S3, locator: "Fort Pierce, Fla."}], how_known: "Britannica scholars and students."}
  first_lasting_contribution_year: {value: 1934, certainty: 0.7, cites: [{source: S2, locator: "first novel, Jonah's Gourd Vine, 1934"}], how_known: "Britannica scholars: in 1934 she published her first novel, Jonah's Gourd Vine. Their Eyes Were Watching God (1937) is the novel the articles call her finest. The first novel is the earliest lasting book named."}
  era_bucket: {value: "1850 to 1949", certainty: 0.7, cites: [{source: S2, locator: "1934"}], how_known: "1934 is in this bucket (P2)."}
  region_of_birth: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "Alabama, U.S."}], how_known: "The United States is North America in regions.csv."}
  region_of_work: {value: "North America", certainty: 0.7, cites: [{source: S2, locator: "New York City"}, {source: S2, locator: "North Carolina College"}], how_known: "The novels and the autobiography were published from her American working years. Fieldwork in Haiti and Jamaica is named. Coder's call: the lasting books are the North American work."}
  sex_as_recorded: {value: "female", certainty: 0.7, cites: [{source: S2, locator: "she"}], how_known: "Britannica's grammar."}
  languages_of_work: {value: [English], certainty: 0.7, cites: [{source: S1, locator: "the chapter"}, {source: S2, locator: "the novels"}], how_known: "The chapter read is English. The books named are English."}
  occupations: {value: ["writer", "folklorist", "anthropologist"], certainty: 0.7, cites: [{source: S2, locator: "folklorist and writer"}, {source: S3, locator: "Writer, folklorist, and anthropologist"}], how_known: "Britannica scholars and students."}

contribution:
  primary_domain: literature
  era_bucket: 20c_early
  fields: {value: ["fiction", "folklore", "anthropology"], certainty: 0.7, cites: [{source: S2, locator: "first novel, 1934"}, {source: S2, locator: "Mules and Men, 1935"}], how_known: "The dated books run from Jonah's Gourd Vine (1934) through Seraph on the Suwanee (1948). Those years are inside 1900-1949."}
  lasting_original_contributions:
    - {value: "Jonah's Gourd Vine, her first novel", year: 1934, kind: work, lasting: "Britannica scholars: the first novel, well received for its portrayal of African American life.", certainty: 0.7, cites: [{source: S2, locator: "1934"}], how_known: "The novel was not read. Fiction is not scored (P42)."}
    - {value: "Their Eyes Were Watching God", year: 1937, kind: work, lasting: "Britannica students: widely considered her finest novel.", certainty: 0.7, cites: [{source: S3, locator: "1937"}, {source: S2, locator: "1937"}], how_known: "The novel was not read. Fiction is not scored (P42)."}
    - {value: "Dust Tracks on a Road, an autobiography, including the chapter on religion", year: 1942, kind: work, lasting: "Britannica: the autobiography is highly regarded.", certainty: 0.7, cites: [{source: S2, locator: "Dust Tracks on a Road (1942)"}, {source: S1, locator: "the religion chapter"}], how_known: "The religion chapter was read as a web text. The 1942 printing was not opened."}
  evidence_of_impact:
    - {value: "Library of America published a two-volume set of her work in 1995", kind: other, certainty: 0.7, cites: [{source: S2, locator: "1995"}], how_known: "Britannica scholars."}
  major_works:
    - {value: "Jonah's Gourd Vine", year: 1934, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1934"}], how_known: "First novel."}
    - {value: "Mules and Men", year: 1935, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1935"}], how_known: "A study of folkways in Florida."}
    - {value: "Their Eyes Were Watching God", year: 1937, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1937"}], how_known: "A novel. Not read."}
    - {value: "Dust Tracks on a Road", year: 1942, kind: book, certainty: 0.7, cites: [{source: S2, locator: "1942"}], how_known: "Autobiography. The religion chapter was read on the web."}
  honours: []
  definition_fit: {value: "clearly meets", rationale: "The novels and the folklore book are lasting original work. The autobiography is the text scored for the axes.", certainty: 0.7, cites: [{source: S2, locator: "major author"}], how_known: "Britannica scholars: the 1937-1939 books firmly established her as a major author."}

childhood:
  family_religion: {value: "Her father was a preacher and her mother was superintendent of the Sunday school.", certainty: 0.7, cites: [{source: S1, locator: "father a preacher"}], how_known: "Her chapter. The denomination is not named there. Britannica does not name it."}
  family_religious_practice: {value: "She took part in church, revivals, and baptisms in the lake. She says she was moved by the drama, not by the spirit.", certainty: 0.7, cites: [{source: S1, locator: "revivals and baptisms"}], how_known: "Her chapter, describing childhood."}
  parents_and_household: []
  household_circumstances: {value: "After her mother's death in 1904, home life became increasingly difficult.", certainty: 0.7, cites: [{source: S2, locator: "death of her mother (1904)"}], how_known: "Britannica scholars. The father's name is not in the pages read."}
  schooling: []
  early_mathematics: {value: UNKNOWN, how_known: "Not stated."}
  early_geometric_style_reasoning: {value: UNKNOWN, how_known: "Not stated."}
  early_science_exposure: []
  key_early_reading: []
  childhood_mentors: []
  languages_in_childhood: {value: UNKNOWN, how_known: "Not stated."}
  notable_events:
    - {value: "She attended school in Eatonville until age 13, and at 16 joined a traveling theatrical company.", certainty: 0.7, cites: [{source: S2, locator: "age 13"}, {source: S2, locator: "at 16"}], how_known: "Britannica scholars."}

worldview:
  unit: "adult working worldview"
  working_years: {value: "1934-1948", certainty: 0.7, cites: [{source: S2, locator: "1934"}, {source: S2, locator: "1948"}], how_known: "From the first novel to Seraph on the Suwanee, the last book Britannica names in her lifetime. Dust Tracks (1942) falls inside that span."}
  nominal_affiliations: []
  self_described_science_religion_relation: {value: "She bows to the laws of the universe and calls prayer an attempt to avoid those rules. She does not state a method of science.", certainty: 0.7, cites: [{source: S1, locator: "bow to its laws"}], how_known: "The religion chapter. She is not scored as a scientist."}
  primary_system: {value: BELOW_THRESHOLD, how_known: "The chapter states her own view. She does not say there is no God, so not ATHE. She does not say God is the world, so not PANT. She does not reject revelation in the words P27 requires, so not DEISM. She does not suspend judgment, so not AGNOS. No code reaches 0.5."}
  secondary_system: {value: UNKNOWN, how_known: "No second system in the pages read."}
  candidate_codes_considered:
    - {code: ATHE, reason: "Against: she writes 'If He has a plan' and 'I do not pretend to read God's mind.' She does not say there is no God."}
    - {code: PANT, reason: "Against: 'one with the infinite' and 'part and parcel of the world' place her in the world. They do not say God is nature."}
    - {code: DEISM, reason: "Against: P27. She sets organized creeds aside for herself. She does not say revelation is rejected as a source."}
    - {code: AGNOS, reason: "Against: she states what she holds. She does not say she cannot tell."}
  lio_axes:
    A_locus: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "part and parcel of the world"}, {source: S1, locator: "one with the infinite"}], how_known: "The 1942 Lippincott text, in the Gutenberg Canada transcription. Certainty stays at 0.7 because of the named alternative, not because the printing was unread. Page images were not viewed.", alternatives: [{value: 3, note: "She is part of the world and also 'one with the infinite.' If the infinite is not the same as the world, A is 3.", cites: [{source: S1, locator: "one with the infinite"}]}], rationale: "LIO pole: when consciousness ceases she will still be part and parcel of the world. The stuff of her being is matter, never lost. She is one with the infinite and needs no other assurance. The conditional 'If He has a plan' is why she will not pray. It does not place a God outside the world."}
    B_cause: {value: 3, basis: written_profession, certainty: 0.5, cites: [{source: S1, locator: "bow to its laws"}], how_known: "Scored on her account of nature (P6, P16). She is not a scientist (P30): the lasting works are novels and folklore, and the novel was not scored (P42). P41: she rejects prayer as a way around the rules and does not say the rules have no exceptions, so 3 at 0.5, alternative 4. The 1942 transcription has the same sentences.", alternatives: [{value: 4, note: "She bows to the laws and calls prayer trickery against the rules as laid down. If that is a claim that the rules are never broken, B is 4.", cites: [{source: S1, locator: "rules of the game as laid down"}]}], rationale: "She has made her peace with the universe as she finds it and bows to its laws. Prayer seems to her a cry of weakness and an attempt to avoid, by trickery, the rules of the game as laid down. She does not say those rules cannot be broken. 'If He has a plan of the universe worked out to the smallest detail' is a condition, not a statement that the plan is so."}
    C_ledger: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "nothing is destructible"}], how_known: "The 1942 transcription. Certainty stays at 0.7. No alternative is named, and the page images were not viewed, so it is not raised to 1.0.", rationale: "Nothing is destructible. Things change forms. When the consciousness we know as life ceases, she will still be part and parcel of the world. That is impersonal continuation as matter, not reward or punishment of a person."}
    D_authority: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "creeds are collections of words around a wish"}], how_known: "The 1942 transcription. Alternative 3 if refusing to read God's mind leaves that mind as a domain she will not judge.", alternatives: [{value: 3, note: "'I do not pretend to read God's mind' can be read as leaving God's mind outside the reach of her judgment. If that domain stays, D is 3.", cites: [{source: S1, locator: "I do not pretend to read God's mind"}]}], rationale: "Organized creeds are collections of words around a wish, and she feels no need for them. What seemed true to her came from the tongues of people and the lips of books. Religion keeps no domain of its own in the account she gives of herself."}
    E_scope: {value: 4, basis: written_profession, certainty: 0.7, cites: [{source: S1, locator: "single me out"}], how_known: "Scored on the world's order (P7). The 1942 transcription. Page images were not viewed, so certainty is not raised to 1.0.", rationale: "She does not expect God to single her out and grant her advantages over her fellow men. She bows to the laws of the universe she finds. No hidden exemption for a favoured group is stated. Reward after death is scored on C."}
  mid_basin: {value: false, certainty: 0.7, cites: [{source: S1, locator: "part and parcel of the world"}], how_known: "A is 4, which is at least 3, at 0.7. That branch uses A only (P10).", rationale: "She places herself in the world and in matter. The test is false on A. B is not needed for this branch."}
  statements:
    - text: "Prayer seems to me a cry of weakness, and an attempt to avoid, by trickery, the rules of the game as laid down. I do not choose to admit weakness. I accept the challenge of responsibility. Life, as it is, does not frighten me, since I have made my peace with the universe as I find it, and bow to its laws."
      cites: [{source: S1, locator: "the close of the religion chapter"}]
      date: "1942"
      context: "Dust Tracks on a Road, the chapter on religion, stating why she does not pray."
      axes: [B_cause]
      kind: autobiography
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "Gutenberg Canada's transcription of the 1942 Lippincott edition, chapter XV. The same words are on the earlier web copy. Page images were not viewed."
    - text: "I know that nothing is destructible; things merely change forms. When the consciousness we know as life ceases, I know that I shall still be part and parcel of the world. ... The stuff of my being is matter, ever changing, ever moving, but never lost. ... I am one with the infinite and need no other assurance."
      cites: [{source: S1, locator: "the last paragraphs of the religion chapter"}]
      date: "1942"
      context: "The chapter's closing account of what remains when life ceases."
      axes: [A_locus, C_ledger]
      kind: autobiography
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "Ellipses mark sentences left out. The 1942 transcription has 'whirling rubble in space' in the sentence before 'Why fear?' Page images were not viewed."
    - text: "If He has a plan of the universe worked out to the smallest detail, it would be folly for me to presume to get down on my knees and attempt to revise it. That, to me, seems the highest form of sacrilege. So I do not pray. ... I do not expect God to single me out and grant me advantages over my fellow men."
      cites: [{source: S1, locator: "why she does not pray"}]
      date: "1942"
      context: "The same chapter, just before the sentence on prayer as weakness."
      axes: [B_cause, E_scope]
      kind: autobiography
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "The 1942 transcription prints 'universe' with a small u. An earlier web copy had a capital U. The 'if' is in the text. It is not read as a claim that such a plan exists. Page images were not viewed."
    - text: "It seems to me that organized creeds are collections of words around a wish. I feel no need for such."
      cites: [{source: S1, locator: "creeds"}]
      date: "1942"
      context: "She says she would not try to take that consolation from someone else."
      axes: [D_authority]
      kind: autobiography
      verified_against: "primary transcription"
      verified_on: 2026-12-12
      note: "The 1942 transcription, chapter XV. Page images were not viewed."
  changes_over_life: []
  coder_notes: "Coder's call: no worldview code reaches 0.5. The axes are scored from the chapter anyway. Coder's call: A 4 rather than a transcendent reading of 'If He has a plan,' because the plan sentence is conditional and the closing sentences place her in the world. Coder's call: B 3 at 0.5 under P41, not 4, because she does not say the laws cannot be broken. Coder's call: the first lasting year is 1934, the first novel, not 1937. A sentence about an accusing God beyond the stars, reported on a secondary page, is not in the chapter text that was read, and was not scored. P50 was lifted on 2026-12-06."

heritage:
  use: "context only — never an outcome and never a worldview code"
  ethnic_or_communal_heritage: {value: "African American", certainty: 0.7, cites: [{source: S2, locator: "African American culture of the rural South"}], how_known: "Britannica scholars describe her as celebrating African American culture, and the first novel as a portrayal of African American life. That is the reference's term."}
  religious_heritage_by_birth: {value: "A preacher's household. Her father was a preacher and her mother superintendent of the Sunday school.", certainty: 0.7, cites: [{source: S1, locator: "father a preacher"}], how_known: "Her chapter. The denomination is not named. This is not the adult code."}
  baptism_or_initiation: {value: UNKNOWN, how_known: "She describes baptisms in the lake as something she liked to watch. The pages read do not say she was baptized."}
  childhood_catechism: {value: UNKNOWN, how_known: "No catechism text is named. She describes sermons, revivals, and testimony."}

timing:
  lane: "A — descriptive facts; Lane B's H1 timing test reads them"
  major_work_period: {value: "1934-1948", certainty: 0.7, cites: [{source: S2, locator: "1934"}, {source: S2, locator: "1948"}], how_known: "Same span as working_years."}
  age_at_first_lasting_contribution: {value: 43, certainty: 0.7, cites: [{source: S2, locator: "1891"}, {source: S2, locator: "1934"}], how_known: "1934 minus 1891, no month adjustment (P30)."}
  first_evidence_of_lio_type_views: {value: "1942: Dust Tracks on a Road, the chapter on religion (age 51)", certainty: 0.7, cites: [{source: S1, locator: "the chapter"}, {source: S2, locator: "1942"}], how_known: "The chapter is the dated evidence. Earlier letters were not opened."}
  lio_views_relative_to_major_work: {value: "during major work", rationale: "1942 sits inside 1934-1948.", certainty: 0.7, cites: [{source: S2, locator: "1942"}], how_known: "The autobiography is inside the span."}
  worldview_during_major_work: {value: "In Dust Tracks she says she is part of the world, that her being is matter, and that she bows to the laws of the universe and does not pray.", certainty: 0.7, cites: [{source: S1, locator: "the chapter"}], how_known: "1942 is inside the span. No change of view after that year was read."}

lane_b:
  label: "Lane B — labeled belief model, not a finding"
  geometric_form_present: {value: "no", rationale: "The chapter is a narrative of how she came to the view, not a definition-to-consequence system.", certainty: 0.5, cites: [{source: S1, locator: "the chapter"}], how_known: "Coder's reading."}
  form_acquired: {value: UNKNOWN, how_known: "No geometric form was found."}
  circle_present: {value: "no", rationale: "She says she is part of the world and one with the infinite. She does not say God is the world.", certainty: 0.7, cites: [{source: S1, locator: "part and parcel of the world"}], how_known: "Her sentences."}
  reading: "Lane B, as belief, not a finding. A person who takes herself to be matter in the world, and who bows to laws she will not ask to be bent. The fear hypothesis is not applied."
  notes: "The code is below the bar. The axes are not."

religion_conformity:
  lane: "A — public record only; not inner belief; does not feed Lane B"
  stated_affiliation:
    label: none_stated
    detail: "In Dust Tracks she says organized creeds are not for her. She does not name atheism, agnosticism, or another affiliation."
    cites: [{source: S1, locator: "I feel no need for such"}]
  conformity_pressure:
    level: unknown
    evidence: "The pages read do not document a legal sanction for religious dissent in her American working years."
  practice_gap:
    gap: unknown
    evidence: "No adult affiliation is stated, so there is nothing to compare."

institutions:
  - {value: "Howard University", role: "student", kind: university, years: "1921-1924", certainty: 0.7, cites: [{source: S2, locator: "1921 to 1924"}], how_known: "Britannica scholars."}
  - {value: "Barnard College", role: "student of anthropology under Franz Boas", kind: university, years: "graduated 1928", certainty: 0.7, cites: [{source: S2, locator: "Barnard College"}], how_known: "Britannica scholars. She won a scholarship in 1925."}
  - {value: "North Carolina College for Negroes (now North Carolina Central University), Durham", role: "faculty", kind: university, years: "for a number of years", certainty: 0.7, cites: [{source: S2, locator: "faculty"}], how_known: "Britannica scholars. The years are not given."}
collaborators:
  - {value: "Franz Boas", relation: teacher, certainty: 0.7, cites: [{source: S2, locator: "anthropology under Franz Boas"}], how_known: "Britannica scholars. No person file, so no roster_id."}
  - {value: "Langston Hughes", relation: collaborator, certainty: 0.7, cites: [{source: S2, locator: "1930, Mule Bone"}], how_known: "Britannica scholars: a play with Hughes, never finished, published in 1991. No person file, so no roster_id."}

review:
  roster_status_reason: {value: "Core in the v8 roster at F 2.", certainty: 0.7, cites: [{source: S4, locator: "roster.csv rank 413"}], how_known: "The study roster."}
  controversies: []
  data_quality_flags:
    - "The religion chapter was checked in Gutenberg Canada's transcription of the 1942 Lippincott edition. Page images were not viewed. An earlier web copy matched, except that it capitalized Universe."
    - "A secondary page reports a sentence about an accusing God beyond the stars. That sentence is not in the chapter text that was read, and it was not scored."
    - "She claimed a 1901 birth in Eatonville. Both Britannica articles give 7 January 1891 in Notasulga."
  open_questions:
    - "Page images of the 1942 Lippincott printing, if the transcription dropped a word."
    - "A letter that names atheism, or that says the laws cannot be broken, could move the code or B."

sources:
  - id: S1
    type: primary
    kind: "published work by the subject"
    author: "Hurston, Zora Neale"
    citation: "Hurston, Zora Neale. Dust Tracks on a Road. Philadelphia: J. B. Lippincott, 1942. Chapter XV, Religion. Transcription: Project Gutenberg Canada ebook 1490, which states that the 1942 Lippincott edition is its base. http://gutenberg.ca/ebooks/hurstonzn-dusttracksonaroad/hurstonzn-dusttracksonaroad-00-t.txt"
    url: "http://gutenberg.ca/ebooks/hurstonzn-dusttracksonaroad/hurstonzn-dusttracksonaroad-00-t.txt"
    accessed: 2026-12-12
    reliability_note: "A keyed transcription of the 1942 first edition, as the ebook states. Page images were not viewed. The scored sentences were compared with an earlier web copy of the chapter. They match, except that the web copy capitalized Universe where this text has universe."
    source_quality: "primary / own words"
    used_for: [worldview, timing, lane_b, religion_conformity, heritage, childhood]
  - id: S2
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Zora Neale Hurston.' Britannica Scholars. https://kids.britannica.com/scholars/article/Zora-Neale-Hurston/41614"
    url: "https://kids.britannica.com/scholars/article/Zora-Neale-Hurston/41614"
    accessed: 2026-12-08
    reliability_note: "The scholars article. Used for birth, death, the first novel in 1934, Dust Tracks in 1942, and the later books through 1948."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution, childhood, institutions, collaborators, timing]
  - id: S3
    type: secondary
    kind: encyclopedia
    author: "Encyclopaedia Britannica"
    citation: "Encyclopaedia Britannica. 'Zora Neale Hurston.' Britannica Students. https://kids.britannica.com/students/article/Zora-Neale-Hurston/311769"
    url: "https://kids.britannica.com/students/article/Zora-Neale-Hurston/311769"
    accessed: 2026-12-08
    reliability_note: "The students article. Same publisher as S2. Used to check the birth and death dates and the 1934 and 1937 books."
    source_quality: "reference entry"
    used_for: [identity, basics, contribution]
  - id: S4
    type: secondary
    kind: database
    author: "Neuresthetics Genius Study"
    citation: "Neuresthetics Genius Study. data/roster/roster.csv (v8 roster)."
    url: "https://github.com/neuresthetics/neuresthetics_genius_study/blob/main/data/roster/roster.csv"
    accessed: 2026-12-08
    reliability_note: "The study roster."
    source_quality: "study roster"
    used_for: [review]
---

# Zora Neale Hurston

> Status: draft — unreviewed. Cite every factual sentence with a source id from the front matter.

## Summary

Zora Neale Hurston was born in Notasulga, Alabama, on 7 January 1891 and died in Fort Pierce, Florida, on 28 January 1960 [S2, S3]. Her first novel, Jonah's Gourd Vine, was published in 1934 [S2]. In Dust Tracks on a Road (1942) she says she is part and parcel of the world, that the stuff of her being is matter, and that she bows to the laws of the universe and does not pray [S1, S2]. primary_system is below the bar. A 4 at 0.7 (alternative 3). B 3 at 0.5 (alternative 4). C 4 at 0.7. D 4 at 0.7 (alternative 3). E 4 at 0.7. mid_basin false at 0.7. She would plot, faded and hollow. The chart image was not redrawn.

## Life and work

Britannica gives the birth in Notasulga and the death in Fort Pierce, and says she claimed to have been born in 1901 in Eatonville [S2, S3]. She studied anthropology under Franz Boas at Barnard and graduated in 1928 [S2]. In 1930 she collaborated with Langston Hughes on a play that was not finished [S2].

## Contribution and impact

The first novel is Jonah's Gourd Vine (1934) [S2]. Their Eyes Were Watching God (1937) is the novel the students article calls her finest [S3]. Dust Tracks on a Road (1942) is the autobiography [S2]. The coarse band of 1934 through 1948 is 20c_early. The novels were not scored [S2].

## Childhood and education

She attended school in Eatonville until age 13. Her mother died in 1904 [S2]. In the autobiography her father is a preacher and her mother superintendent of the Sunday school [S1].

## Adult working worldview

In the religion chapter she says that if God has a plan worked out to the smallest detail, prayer would be an attempt to revise it, so she does not pray [S1]. Prayer seems to her a way to avoid the rules of the game, and she bows to the laws of the universe [S1]. When consciousness ceases she will still be part and parcel of the world, and the stuff of her being is matter [S1]. Organized creeds are words around a wish, and she feels no need for them [S1]. She does not say there is no God, and she does not say God is the world, so no code is scored [S1].

## Heritage (context only)

The chapter places her in a preacher's household [S1]. That is not the adult code. Britannica describes the work as a portrayal of African American life [S2].

## Timing

The span used is 1934 to 1948. She was 43 in 1934 [S2]. The chapter is 1942, inside the span [S1, S2].

## Lane B notes (labeled belief model)

She takes herself to be matter in the world and will not ask the laws to bend. Not a claim that God is the world. Belief, not a finding. The missing code does not change the axes.

## Open questions

The 1942 text was checked in a transcription. Page images were not viewed. A letter that names atheism, or that says the laws cannot be broken, could move the code or B.

## Research log

- 2026-12-08: Read the Britannica scholars article and the Britannica students article. Read the religion chapter of Dust Tracks as one continuous web text, from the unseen spirit through the last sentence, "I am one with the infinite and need no other assurance." Did not open the 1942 Lippincott printing or the Library of America volume. A sentence about an accusing God beyond the stars was reported elsewhere and is not in this text, so it was not scored.
- 2026-12-12: Read Gutenberg Canada's transcription of the 1942 Lippincott edition, chapter XV. The scored sentences match the earlier web copy. That copy capitalized Universe. This text has universe. Scores unchanged. Page images were not viewed.
---
