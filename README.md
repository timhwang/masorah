# Masorah

A shared library of proved theorems about the letters of the Torah, each with
an exegesis if its author wrote one. Its collaborators can add to it. Nothing
gets in unless the proof kernel of [remez](https://github.com/timhwang/remez)
proves it, and everything that is in is listed in a manifest that the library
signs.

*Masorah* (מסורה, "what is handed on") is the tradition of the Masoretes, the
scholars of Tiberias who fixed the text of the Torah and guarded every copy by
counting its letters and words. The text remez works on is theirs. This library
keeps to the same idea: results are handed on only with the count checked.

## How the three projects fit together

| | What it does | Its part here |
|---|---|---|
| **[remez](https://github.com/timhwang/remez)** | The tools, the claim language, the kernel that checks proofs | Decides what is proved. Syncs this library and submits to it |
| **[drash](https://github.com/timhwang/drash)** | Proposes theorems with an AI model and writes an exegesis of what is proved | Produces entries worth submitting |
| **masorah** | Keeps what has been proved, numbered, signed and citable | The common shelf |

Remez and drash are both on PyPI: `pip install remez` and `pip install drash`.

## Use it

You need remez (`pip install remez`). Anyone can read the library and cite it.
Adding to it is for collaborators only: see [Contribute](#contribute).

```bash
remez library sync                      # download the signed library and verify it
remez library list                      # what is in it
remez library list --search ישראל       # entries that mention a word, in Hebrew or English
```

`sync` downloads the signed copy, checks the signature on its manifest, and
checks every file against the manifest. Run it again whenever you want the
latest. The copy is kept in `~/.remez/libraries/masorah`.

After that, your own theorem files can build on any entry:

```
import "masorah/0001-israel-rearranged" as israel

theorem israel_holds_a_song : permutation(ישראל, "שיר אל")
by part(israel.israel_rearranged_a_head_to_me_and_song_of_god, 2)
```

An entry is cited by the name you give it after `as`. Without `as`, it is cited
by its label with underscores: `israel_rearranged.theorem_name`. When you
check your file, the kernel proves the imported entry again on your machine. The
signature tells you the copy is the library's; the kernel tells you it is true.

## Contribute

**Only collaborators can contribute.** The repository is public to read, but
pull requests can be opened only by people who have been added to it as
collaborators. To become one, send a direct message to
[@timhwang](https://x.com/timhwang) on Twitter.

```bash
remez submit my-theorems.kab --title "What it shows" --passage "Genesis 32:23-33"
remez submit runs/…/theorem.kab --exegesis runs/…/report.md      # a result from drash
drash submit                                                     # the same, for the run drash just made
```

`remez submit` does the following, and you can watch each step:

1. Checks your file on your machine. If any theorem is not proved, it stops.
2. Gives the file the next number in the library and a label, and writes the
   title and passage as its first lines.
3. Opens a pull request that adds it. Add `--dry-run` to see the result
   without sending anything, or `--wait` to stay until the outcome is known.
4. The library's check runs. If it is clean, the pull request merges by
   itself. Nobody has to approve it.
5. A minute or two later the signed copy is updated, and `remez library sync`
   brings your entry to everyone.

If the check finds a problem, it writes what it found on the pull request and
nothing is merged.

### What the check requires

- **One entry per submission.** One `.kab` file, and optionally one `.md` file
  of exegesis with the same name. A `.kab` file can hold as many theorems as
  you like.
- **Every theorem proved.** The kernel must prove each theorem in the file.
- **Nothing else touched.** A submission cannot change or remove an existing
  entry, or change anything outside `theorems/`.
- **Nothing the library already holds.** A theorem is refused if every part
  of it (the parts are what `and` joins) is already proved in entries here,
  whatever its name, title or proof. One that adds a new part is welcome. One
  that restates an entry, or only gathers what several entries prove, is not:
  cite those entries instead. The check compares statements as written, so the
  same idea put another way is not caught.
- **Imports stay inside the library.** An entry may cite other entries, and
  only those.

### How entries are numbered and labelled

```
theorems/0007-israel-rearranged.kab     the theorems
theorems/0007-israel-rearranged.md      the exegesis, if there is one
```

- **The number is the next one in the library:** one more than the highest
  number already there. Entries run 0001, 0002, 0003 in the order they were
  accepted, and none is skipped. Once an entry is in, its number never changes.
- **Two submissions at once.** If someone else's entry is accepted while yours
  is waiting, yours has lost its number. Its pull request will not merge, and
  the check says why. Close it and run `remez submit` again: it takes the next
  number.
- **The label is the title**, in lower-case words joined by hyphens.
- **The file opens with its title**, and its passage if it has one:

```
-- Title: Israel rearranged
-- Passage: Genesis 32:23-33
```

`remez submit` does all of this for you. The check enforces it, so the folder
stays in one shape however entries arrive.

**Entries are permanent.** Others cite them by name, so an entry is not edited
or removed once merged. To improve on one, submit a new entry that cites it. If
something has to be corrected, ask the owner.

## What the signature covers

After every merge the library proves every theorem again, from scratch, and
writes `MANIFEST.json`: for each entry, its file's checksum, its title and
passage, and for each theorem its statement, its proof, what it rests on, and
what it cites. The manifest also records the version of the kernel that did the
checking and the checksums of the Torah text it checked against. The manifest
is then signed with the library's key.

| The signature tells you | It does not tell you |
|---|---|
| These are the files the library published, unaltered | That a theorem is *significant*. Proved is not the same as important |
| The library's check proved every theorem listed, with that kernel and that text | Anything about an exegesis. The `.md` files are covered so they cannot be altered, and are marked `"checked": false`: they are prose, and nothing verifies prose |

You never have to take the signature's word for a theorem. `remez check` on any
entry proves it again with your own kernel.

The signed copy lives on the branch **`signed`**: everything on `main`, plus
`MANIFEST.json`, `MANIFEST.json.sig`, and `INDEX.md`, a readable list of every
entry. Submissions go to `main`; readers take `signed`. `remez` handles both.

To verify a copy by hand, with nothing but `ssh-keygen`:

```bash
ssh-keygen -Y verify -f SIGNERS -I masorah -n remez-library -s MANIFEST.json.sig < MANIFEST.json
```

The library's key is in [SIGNERS](SIGNERS) and is also built into remez, which
is the copy `remez library sync` trusts. Its fingerprint is
`SHA256:MY9FfVnIZWd9k4kaheTukPaSr3U/W3N9UMRrEW1tM3Y`.

## The website

The library can be read at **<https://masorah.dev>**: an index
of every entry, and one page per entry laid out like a paper, with the exegesis
as its body.

- **The index** lists each entry with its number, title, passage, plain
  statement and formal statement, the operations it uses, what it rests on,
  whether it is a known teaching or new (when its exegesis says), and when it
  was added. It opens newest first, and can be filtered by any word and ordered
  by number or by passage.
- **An entry's page** takes its title, opening and numbered sections from the
  entry's `.md` file. An entry with no exegesis gets a page made from its
  `.kab` file. Every page ends with a short section the library writes itself:
  the theorem's formal name, the check it passed, the line that cites the
  entry, and links to its files.
- **Attribution.** Each page names whoever submitted the entry, by their
  GitHub name, in the exegesis's Record (or in the library's section if there
  is no Record). The site finds the commit in which the entry first appeared
  and asks GitHub who opened the pull request it came from. The name and email
  in the git history are not used.

The site is built by [site/build.py](site/build.py) from the branch `signed`,
after the signature on the manifest has been checked. The builder publishes
only what the manifest lists, and stops if a file differs from it. An exegesis
is treated as untrusted text: it is escaped, and only plain Markdown (headings,
paragraphs, lists, tables, quotations, code, bold, italic, links) is given any
meaning.

The site's icon is the star at the centre of the Leningrad Codex's carpet page,
cut from the same picture as the card. A link to any page previews with the
library's card,
[site/social-card.png](site/social-card.png). The card's address is taken from
the address given to the builder with `--address`, which the `site` workflow
sets to `https://masorah.dev`.

To build it on your own machine, from a copy of the signed branch:

```bash
git fetch origin signed && git worktree add ../masorah-signed origin/signed
python site/build.py ../masorah-signed --out _site      # then open _site/index.html
python -m unittest discover -s site                     # the builder's own checks
```

## For the owner

**What merges without you, and what does not.** A pull request that only adds
an entry merges by itself when the check is clean. Anything else (the
workflows, the pinned checker, the key file, this page) needs your review, by
the rule in [.github/CODEOWNERS](.github/CODEOWNERS), and the check refuses it
as a submission besides. You make such changes yourself, directly on `main`.

**Adding a contributor.** Add them as a collaborator with write access
(Settings, Collaborators). They also need remez (`pip install remez`), to check
and submit.

**Upgrading the checker.** The check installs the copy of remez in
[tools/](tools/), so every entry is judged by one known version. To upgrade,
build a new wheel in the remez repository and replace the file:

```bash
pip wheel . --no-deps -w ../masorah/tools      # run in remez; then remove the old wheel and push
```

The next signing proves the whole library again with the new version. If an
entry no longer holds, nothing is signed until that is resolved.

**The signing key.** The private key exists only as the secret `SIGNING_KEY`
of the `signing` environment, which only runs started from `main` can read. To
replace it: make a new key (`ssh-keygen -t ed25519`), store the private half as
that secret, put the public half in `SIGNERS` and in
`src/remez/data/libraries.json` in remez, and run the `sign` workflow.

**The website.** The `site` workflow runs after every successful signing and
publishes with GitHub Pages, which is set to take its pages from GitHub Actions
(Settings, Pages). If the site fails to build, signing is not affected, and the
last published site stays up.

**The domain.** `masorah.dev` is registered and its DNS is kept at Vercel: four
`A` records for the bare name pointing at GitHub Pages (185.199.108.153 to
185.199.111.153), and a `CNAME` for `www` pointing at `timhwang.github.io`. The
domain is set as the custom domain under Settings, Pages. Nothing is hosted at
Vercel. If the domain changes, change it in three places: the DNS, the Pages
setting, and `--address` in [.github/workflows/site.yml](.github/workflows/site.yml).

**Why a pull request must be up to date.** The branch rule for `main` requires
a pull request's branch to be up to date before it merges. That is what keeps
the numbering sound: when two submissions wait at once, both claim the next
number, and the second is checked again against the library as it stands after
the first, where the check refuses it. Do not turn that rule off.

**The numbers before 0005.** The first entries were numbered by pull request,
and two test pull requests used up 3 and 4. On 11 December 2026 the entries
then numbered 0005 and 0006 were renumbered 0003 and 0004, and the rule was
changed to the present one. Nothing cited them yet.

**Who can open a pull request.** Only collaborators: the repository's setting
for creating pull requests is "collaborators only" (Settings, General, Pull
Requests). Anyone else can read, fork and cite, and cannot propose a change
here. A collaborator is someone you have added under Settings, Collaborators.

**The check and GitHub's policy on it.** The `verify` workflow runs on
`pull_request_target`, so that the steps that judge a submission always come
from `main` and never from the submission. GitHub blocks that event on public
repositories unless a policy allows it. This repository has one (Settings,
Actions, Policies): "Allow the submission check to run on pull requests", which
permits that event for `verify.yml` alone. If the check ever fails to start,
look there first.

**What a contributor could still do.** Someone with write access who set out
to cause trouble could get an unproved file onto `main` by forging the check's
result. They could not get it signed: signing proves everything again and stops
if anything fails, and they cannot reach the key. You would see the `sign`
workflow fail, and readers would keep the last good signed copy.
