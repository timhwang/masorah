# masorah: index

9 entries, 9 theorems. Every theorem listed here was proved by the kernel of remez (kernel 3, remez 0.6.4). This page is written by the library's automated check; [MANIFEST.json](MANIFEST.json) holds the same in full and is what the signature covers.

## 0001. Israel rearranged

*Genesis 32:23-33*

- `israel_rearranged_a_head_to_me_and_song_of_god`: `permutation(ישראל, "לי ראש") and permutation(ישראל, "שיר אל")`

[theorem file](theorems/0001-israel-rearranged.kab), [exegesis](theorems/0001-israel-rearranged.md). To cite it: `import "masorah/0001-israel-rearranged"`

## 0002. Whole and dead share their letters

*Genesis 17:1-8*

- `whole_and_dead_share_their_letters`: `permutation(תמים, מתים) and occurs(מתים, torah("Exodus 12:33"))`

[theorem file](theorems/0002-whole-and-dead-share-their-letters.kab), [exegesis](theorems/0002-whole-and-dead-share-their-letters.md). To cite it: `import "masorah/0002-whole-and-dead-share-their-letters"`

## 0003. 'You have striven' and the wine of the stolen blessing

*Genesis 32:29*

- `you_have_striven_and_the_wine_of_the_stolen_blessing`: `permutation(word(torah("Genesis 32:29"), 11), תירש) and occurs(ותירש, torah("Genesis 27:28"))`

[theorem file](theorems/0003-you-have-striven-and-the-wine-of-the-stolen-blessing.kab), [exegesis](theorems/0003-you-have-striven-and-the-wine-of-the-stolen-blessing.md). To cite it: `import "masorah/0003-you-have-striven-and-the-wine-of-the-stolen-blessing"`

## 0004. The old name stands at the exact center of the speech

*Genesis 17:1-8*

- `the_old_name_stands_at_the_exact_center_of_the_speech`: `word_count(torah("Genesis 17:1-8")) = 99 and word(torah("Genesis 17:1-8"), 50) = אברם and word(torah("Genesis 17:1-8"), 53) = אברהם and word(torah("Genesis 17:5"), 6) = אברם`

[theorem file](theorems/0004-the-old-name-stands-at-the-exact-center-of-the-speech.kab), [exegesis](theorems/0004-the-old-name-stands-at-the-exact-center-of-the-speech.md). To cite it: `import "masorah/0004-the-old-name-stands-at-the-exact-center-of-the-speech"`

## 0005. God's name across the seam of the Sabbath

*Genesis*

- `god_s_name_across_the_seam_of_the_sabbath`: `initials("יום הששי ויכלו השמים") = יהוה`

[theorem file](theorems/0005-god-s-name-across-the-seam-of-the-sabbath.kab), [exegesis](theorems/0005-god-s-name-across-the-seam-of-the-sabbath.md). To cite it: `import "masorah/0005-god-s-name-across-the-seam-of-the-sabbath"`

## 0006. Shechem spells 'your name'

*Genesis*

- `shechem_spells_your_name`: `permutation(שכם, שמך) and occurs(שמך, torah("Genesis 32:28"))`

[theorem file](theorems/0006-shechem-spells-your-name.kab), [exegesis](theorems/0006-shechem-spells-your-name.md). To cite it: `import "masorah/0006-shechem-spells-your-name"`

## 0007. 'He will see': the letter count of the 72 names

*Genesis*

- `he_will_see_the_letter_count_of_the_72_names`: `hechrachi(יראה) = 3 * 72 and length(shem_72(torah("Exodus 14:19-21"))) = 216 and word(shem_72(torah("Exodus 14:19-21")), 69) = ראה and occurs(יראה, torah("Genesis 22:8")) and occurs(יראה, torah("Genesis 22:14")) and (forall w in words(torah("Genesis 22:1-19")), hechrachi(w) != 216 or w = יראה)`

[theorem file](theorems/0007-he-will-see-the-letter-count-of-the-72-names.kab), [exegesis](theorems/0007-he-will-see-the-letter-count-of-the-72-names.md). To cite it: `import "masorah/0007-he-will-see-the-letter-count-of-the-72-names"`

## 0008. 'Your name' three times on each side, with Shechem between

*Genesis*

- `your_name_three_times_on_each_side_with_shechem_between`: `permutation(שכם, שמך) and occurs(שמך, torah("Genesis 32:28")) and occurs(שמך, torah("Genesis 32:29")) and occurs(שמך, torah("Genesis 32:30")) and word(torah("Genesis 35:10"), 4) = שמך and word(torah("Genesis 35:10"), 8) = שמך and word(torah("Genesis 35:10"), 15) = שמך and (forall w in words(torah("Genesis 32:31-35:9")), w != שמך) and (forall w in words(torah("Genesis 32:23-33:17")), w != שכם) and (forall w in words(torah("Genesis 35:5-35:15")), w != שכם) and word(torah("Genesis 33:18"), 5) = שכם and word(torah("Genesis 35:4"), 21) = שכם`

[theorem file](theorems/0008-your-name-three-times-on-each-side-with-shechem-between.kab), [exegesis](theorems/0008-your-name-three-times-on-each-side-with-shechem-between.md). To cite it: `import "masorah/0008-your-name-three-times-on-each-side-with-shechem-between"`

## 0009. The 72-72 pair happens only at the sea

*the whole Torah*

- `the_72_72_pair_happens_only_at_the_sea`: `(forall v in verses(torah("Exodus 14:19-21")), length(v) = 72) and (forall i in 1..5852, length(verse(torah("Torah"), i)) != 72 or length(verse(torah("Torah"), i + 1)) != 72 or verse(torah("Torah"), i) = torah("Exodus 14:19") or verse(torah("Torah"), i) = torah("Exodus 14:20"))`

[theorem file](theorems/0009-the-72-72-pair-happens-only-at-the-sea.kab), [exegesis](theorems/0009-the-72-72-pair-happens-only-at-the-sea.md). To cite it: `import "masorah/0009-the-72-72-pair-happens-only-at-the-sea"`
