#!/usr/bin/env python3
"""Write the progress status table in README.md from the repo's own files.

Usage:
    python scripts/progress_status.py            # rewrite the table in README.md
    python scripts/progress_status.py --stdout   # print the table instead
    python scripts/progress_status.py --check    # exit 1 if the README table is out of date

The table sits between the markers <!-- BEGIN GENERATED: progress --> and
<!-- END GENERATED: progress --> in README.md. The caption of the person chart sits between
<!-- BEGIN GENERATED: people_chart_caption --> and <!-- END GENERATED: people_chart_caption -->;
it is computed by lib.records.people_chart_caption() from the same records the chart plots.
The not-scorable person list sits between
<!-- BEGIN GENERATED: not_scorable --> and <!-- END GENERATED: not_scorable -->;
it is computed by lib.records.not_scorable_readme_list().
Everything outside the markers is hand-written.

Where each row comes from:
    roster counts      data/roster/roster.csv (status column)
    people coded       person files in people/ whose roster status is core
    systems sourced    systems/*.md whose review_status is not "stub"
    decisions          the summary table in docs/OPEN_DECISIONS.md (rows marked "decided")
    latest tag         `git tag --sort=-creatordate` (falls back to "none" outside a git checkout)
    audits, next steps MANUAL: the AUDITS and NEXT_STEPS constants below. Update them by hand.
"""
import argparse, collections, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.records import REPO, read_record, read_csv, person_files, system_files, people_chart_caption, not_scorable_readme_list  # noqa: E402

README = os.path.join(REPO, "README.md")
BEGIN, END = "<!-- BEGIN GENERATED: progress -->", "<!-- END GENERATED: progress -->"
CAP_BEGIN, CAP_END = "<!-- BEGIN GENERATED: people_chart_caption -->", "<!-- END GENERATED: people_chart_caption -->"
NS_BEGIN, NS_END = "<!-- BEGIN GENERATED: not_scorable -->", "<!-- END GENERATED: not_scorable -->"

# MANUAL rows. No file in the repo records these as data, so they are kept here by hand.
# Keep these short: point to reports/, docs/, and CHANGELOG.md for the long batch trail.
AUDITS = (
    "Early work: 9 blind lens runs on four claim packets — see "
    "[reports/audit_2026-10-02.md](reports/audit_2026-10-02.md). "
    "Stage 3 person batches and belief-system batches S1–S12 were each blind-audited with fixes applied. "
    "Rulings live in [docs/OPEN_DECISIONS.md](docs/OPEN_DECISIONS.md); "
    "batch-by-batch history is in [CHANGELOG.md](CHANGELOG.md)."
)
NEXT_STEPS = (
    "Schema 1.4 on this branch carries primary_domain, contribution.era_bucket, and religion_conformity together. "
    "It supersedes open PRs #6, #7, and #8, which are not merged. "
    "Jason lifted the P50 freeze on 2026-12-06 at 7:09 PM Pacific. The 2026-10-21 text is kept as history. "
    "Fourteen new core records were added on 2026-12-07, including Marcus Aurelius, Benjamin Franklin, Seneca, "
    "Abdus Salam, and Alessandro Volta. On 2026-12-08 Marcus Aurelius's B fell below the bar, Seneca's eternal-law "
    "paragraph was re-read and kept. Florence Nightingale, John Dewey, Walt Whitman, Ayn Rand, Mark Twain, and Charles Dickens were added. "
    "On 2026-12-08 Salam's laws sentence was read in his 1980 speech, Seneca's Natural Questions 2.45 moved A from 3 to 4, Mill's Logic scored B at 3, Hurston was added from Dust Tracks, and Lincoln was added from the Second Inaugural. "
    "The score charts were regenerated on 2026-12-08. "
    "The face strip and brain-mountain image were left as they were. "
    "On 2026-12-12 Jocelyn Bell Burnell, Frank Wilczek, Rita Levi-Montalcini, Thomas Nagel, Abraham Maslow, Alasdair MacIntyre, Hilary Putnam, Hans Eysenck, and Emile Durkheim were added. Maslow's where-God axis stays below the bar. MacIntyre's mid_basin has no branch because B is 2. "
    "The score charts were regenerated on 2026-12-12. The face strip and the brain-mountain image were left as they were. "
    "Later on 2026-12-12 Edmund Husserl was added. He would not plot: the 21 April 1938 letter says God has received him in grace, which is a locus, and it is not a statement about physical events. "
    "Edith Stein was added. She would not plot: the 1936 book says that from God's point of view nothing in her life is accidental, which is a locus, and it is not a statement about physical events. "
    "Linus Torvalds, Ahmed Zewail, Anthony Leggett, Desmond Tutu, Maria Gaetana Agnesi, Eric Kandel, W.V.O. Quine, bell hooks, Saul Kripke, Albrecht von Haller, Aldous Huxley, Auguste Rodin, Giovanni Boccaccio, Andrea Palladio, and Allen Newell were added. Agnesi, Haller, and Palladio would plot dark. Newell would not plot: the world governed by physics is B 3 at 0.5, and apostate Christian is not a locus. Palladio's mid_basin is true at 0.7: the world is a machine whose motion preserves itself, completed by one word. Torvalds, Zewail, and Kandel would plot faded. Leggett, Tutu, Quine, hooks, Kripke, Huxley, Rodin, and Boccaccio would not plot: a needed axis stays unsettled. Huxley's where-God axis is 2, transcendent and immanent at once. Haller's mid_basin stays below the bar because one reading of motion derived from God is B 2. Agnesi's mid_basin stays below the bar because one reading of providence is B 2. Simon Schaffer was added. He would not plot: he says he is an atheist, and he does not say whether events have exceptions. mid_basin is false because A is 4. John Dupré was added. He would plot faded: a refusal of deities is A 4 at 0.5, and B is 3 at 0.5 because that refusal is not a stated ban on every exception. Antonin Scalia was added. He would plot dark, on the interventionist side: Christ was God, and miracles are not to be ruled out, while visible possession is no longer common. mid_basin is false. Mary Douglas was added. She would not plot: in 1987 she says God looks after himself, and she does not say whether events have exceptions. Al-Tabari was added. He would not plot: the History preface confesses one God, creator, with no partner, and it does not say whether events have exceptions. Albert Hofmann was added. He would plot faded: being one with God as the comprehensive reality is A 2, because the promise he adopts still names a Father, and B is 3 at 0.5 from the chemistry. Hurston's 1942 religion chapter was checked in a transcription and the scores stayed. Salam's 1989 page 251 is still unread. The score charts were regenerated again on 2026-12-12 after these people were added. They show 124 plotted (63 dark, 61 faded) and 158 not scorable. The face strip and the brain-mountain image were left as they were. "
    "On 2026-12-14 Robert Frost and E. E. Evans-Pritchard were added. Frost would plot dark and hollow: there is one God, still One, and the universe is rings that had a purpose from the first, so B is 2. mid_basin has no branch and was not decided. Evans-Pritchard would not plot: the 1973 essay says he is a Catholic, and divine support in his dangers is not an account of nature. The score charts were not regenerated. The person files would show 125 plotted (64 dark, 61 faded) and 159 not scorable. The face strip and the brain-mountain image were left as they were. "
    "On 2026-12-26, 166 core records were added. Five of the new records would plot faded: Badiou, Schawlow, Gell-Mann, Duhem, and Ptolemy. Ptolemy would plot faded: the Almagest preface says the first cause can be thought of as an invisible and motionless deity, and B is 3 at 0.5 from the astronomy. Tutu, hooks, Stein, and Whitman newly plot dark. Lincoln, Husserl, Huxley, Quine, and Sartre newly plot faded. Evans-Pritchard's Theories of Primitive Religion and al-Tabari's preface were re-read, and B stayed below the bar. Four core names still have no file: Epictetus, Bruno, Bourdieu, and Pareto. The score charts were regenerated on 2026-12-26. They show 139 plotted (68 dark, 71 faded) and 311 not scorable. The face strip and the brain-mountain image were left as they were. "
    "On 2026-12-31 the four remaining core records were added: Epictetus, Giordano Bruno, Pierre Bourdieu, and Vilfredo Pareto. Epictetus would plot faded: SEP reconstructs a God who inheres in the natural order, A 3 at 0.5, and an orderly nature, B 3 at 0.5. Bruno would plot faded: God is in things and the absolute light is not the world, A 2 at 0.5, and B is 3 at 0.5 from SEP's reconstruction of inviolable laws. Bourdieu and Pareto would not plot. Existing files that newly plot dark: Dante Alighieri, Charles Dickens, and Søren Kierkegaard, each with B 3 at 0.7. Newly plot faded: Terence Tao, Edward Jenner, Thomas More, Michael Polanyi, and Jami. Near-miss files were re-read, and most stayed off the chart. The score charts were regenerated on 2026-12-31. They show 149 plotted (71 dark, 78 faded) and 305 not scorable. Core coded 441 / 441. Person files 454. The face strip and the brain-mountain image were left as they were. "
    "Augustine mid_basin under P4 remains open. Frost's mid_basin was not decided. Revised rubric has not started. "
    "Details: [docs/OPEN_DECISIONS.md](docs/OPEN_DECISIONS.md), [CHANGELOG.md](CHANGELOG.md)."
)



def latest_tag():
    try:
        out = subprocess.run(["git", "-C", REPO, "tag", "--sort=-creatordate"], capture_output=True, text=True, check=True)
        tags = [t for t in out.stdout.split() if t]
        return f"`{tags[0]}`" if tags else "none"
    except (OSError, subprocess.CalledProcessError):
        return "none"


def decisions():
    rows = re.findall(r"^\| ([RPS]\d+) \|.*\|\s*([^|]*?)\s*\|\s*$",
                      open(os.path.join(REPO, "docs", "OPEN_DECISIONS.md"), encoding="utf-8").read(), re.M)
    ids = {}
    for i, status in rows:
        ids.setdefault(i, status)
    settled = sum(1 for s in ids.values() if s.lower().startswith("decided"))
    return settled, len(ids)


def table():
    roster = read_csv(os.path.join(REPO, "data", "roster", "roster.csv"))
    st = collections.Counter(r["status"] for r in roster)
    core_names = {r["canonical_name"] for r in roster if r["status"] == "core"}
    coded = 0
    for f in person_files():
        d, _ = read_record(f)
        if d["identity"]["roster"]["canonical_name"] in core_names:
            coded += 1
    systems = [read_record(f)[0] for f in system_files()]
    past_stub = [d for d in systems if d["record"]["review_status"] != "stub"]
    # P46(a): sourced only with at least one value or BELOW_THRESHOLD; all-UNKNOWN = "sourced, unscored"
    unscored = sum(1 for d in past_stub if all((n or {}).get("value") == "UNKNOWN" for n in d["lio_axes"].values()))
    sourced = len(past_stub) - unscored
    stubs = len(systems) - len(past_stub)
    settled, n_dec = decisions()
    tag = latest_tag()
    other = len(roster) - st["core"] - st["provisional"] - st["review"]
    rows = [
        ("Roster people", f"{len(roster):,}: {st['core']} core, {st['provisional']} provisional, {st['review']} review"
                          + (f", {other} new names still need a status" if other else "")),
        ("People coded (of core)", f"{coded} / {st['core']} (draft, unreviewed)"),
        ("Belief systems sourced", f"{sourced} / {len(systems)} (P46; plus {unscored} sourced, unscored; {stubs} stubs)"),
        ("Decisions settled", f"{settled} / {n_dec}"),
        ("Audits", AUDITS),
        ("Latest tag", tag + (" (prerelease)" if re.search(r"alpha|beta|rc", tag) else "")),
        ("Next steps", NEXT_STEPS),
    ]
    out = [BEGIN,
           "<!-- Generated by scripts/progress_status.py; the Audits and Next steps rows are manual constants in that script. -->",
           "", "| Item | Status |", "|---|---|"]
    out += [f"| {k} | {v} |" for k, v in rows]
    out += ["", END]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stdout", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    new = table()
    if a.stdout:
        print(new)
        return
    text = open(README, encoding="utf-8").read()
    if BEGIN not in text or END not in text:
        sys.exit(f"README.md has no {BEGIN} ... {END} block")
    i, j = text.index(BEGIN), text.index(END) + len(END)
    updated = text[:i] + new + text[j:]
    if CAP_BEGIN not in updated or CAP_END not in updated:
        sys.exit(f"README.md has no {CAP_BEGIN} ... {CAP_END} block")
    i, j = updated.index(CAP_BEGIN), updated.index(CAP_END) + len(CAP_END)
    updated = updated[:i] + CAP_BEGIN + "\n" + people_chart_caption() + "\n" + CAP_END + updated[j:]
    if NS_BEGIN not in updated or NS_END not in updated:
        sys.exit(f"README.md has no {NS_BEGIN} ... {NS_END} block")
    i, j = updated.index(NS_BEGIN), updated.index(NS_END) + len(NS_END)
    updated = updated[:i] + NS_BEGIN + "\n" + not_scorable_readme_list() + "\n" + NS_END + updated[j:]
    if a.check:
        if updated != text:
            print("README.md progress table, person-chart caption, or not-scorable list is out of date; run scripts/progress_status.py")
            sys.exit(1)
        print("README.md progress table up to date")
        return
    if updated != text:
        open(README, "w", encoding="utf-8").write(updated)
        print("updated README.md progress table")
    else:
        print("README.md progress table already up to date")


if __name__ == "__main__":
    main()
