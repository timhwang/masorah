# Masorah

A shared library of proved theorems about the letters of the Torah, each with
an exegesis if its author wrote one. Anyone with access can add to it. Nothing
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

## Use it

You need remez installed, and access to this repository.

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
import "masorah/0001-israel-rearranged-a-head-to-me-and-song-of-god"

theorem israel_holds_a_song :
    permutation(ישראל, "שיר אל")
by part(israel_rearranged_a_head_to_me_and_song_of_god.israel_rearranged_a_head_to_me_and_song_of_god, 2)
```

An entry is cited by its label with underscores, or by a shorter name you give
it: `import "masorah/0001-…" as israel`, then `israel.theorem_name`. When you
check your file, the kernel proves the imported entry again on your machine. The
signature tells you the copy is the library's; the kernel tells you it is true.

## Contribute

```bash
remez submit my-theorems.kab --title "What it shows" --passage "Genesis 32:23-33"
remez submit runs/…/theorem.kab --exegesis runs/…/report.md      # a result from drash
```

`remez submit` does the following, and you can watch each step:

1. Checks your file on your machine. If any theorem is not proved, it stops.
2. Gives the file a number and a label, and writes the title and passage as
   its first lines.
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
- **Imports stay inside the library.** An entry may cite other entries, and
  only those.

### How entries are numbered and labelled

```
theorems/0007-israel-rearranged.kab     the theorems
theorems/0007-israel-rearranged.md      the exegesis, if there is one
```

- **The number is the pull request's number.** It is unique, it never
  changes, and pull request #7 is where entry 0007 came from. Numbers can skip,
  since a pull request that is not merged still uses its number up.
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

## For the owner

**What merges without you, and what does not.** A pull request that only adds
an entry merges by itself when the check is clean. Anything else (the
workflows, the pinned checker, the key file, this page) needs your review, by
the rule in [.github/CODEOWNERS](.github/CODEOWNERS), and the check refuses it
as a submission besides. You make such changes yourself, directly on `main`.

**Adding a contributor.** Give them write access to this repository. They also
need remez, to check and submit.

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

**What a contributor could still do.** Someone with write access who set out
to cause trouble could get an unproved file onto `main` by forging the check's
result. They could not get it signed: signing proves everything again and stops
if anything fails, and they cannot reach the key. You would see the `sign`
workflow fail, and readers would keep the last good signed copy.
