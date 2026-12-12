# The theorem: The 72-72 pair happens only at the sea

Exodus 14:19, 14:20 and 14:21, the verses about the splitting of the Red Sea, each have exactly 72 letters. In all 5,853 verses of the Torah, no other two neighbouring verses both have 72 letters, so a run of three cannot occur anywhere else.

*Why it was proposed.* This answers the reader's question directly. Jewish mystical tradition reads seventy-two three-letter names of God out of these three verses. The medieval Spanish commentator [Ibn Ezra](https://www.sefaria.org/Ibn_Ezra_on_Exodus_14.19.1) noticed that the three verses are joined together and that each has 72 letters. He made no claim about the rest of the Torah. Whether the pattern occurs anywhere else is the study's own question. If not even a pair of 72-letter verses stands together elsewhere, then this shape is not a common accident of verse length. It belongs to one moment only: when the sea opens.

*Known or new.* A known teaching, confirmed in [Ibn Ezra on Exodus 14:19:1](https://www.sefaria.org/Ibn_Ezra_on_Exodus_14.19.1), which has the words: “הג' פסוקים דבוקים זה עם זה וכל אחד יש בו ע"ב אותיות”

## Formal statement and proof

```
theorem : (forall v in verses(torah("Exodus 14:19-21")), length(v) = 72) and (forall i in 1..5852, length(verse(torah("Torah"), i)) != 72 or length(verse(torah("Torah"), i + 1)) != 72 or verse(torah("Torah"), i) = torah("Exodus 14:19") or verse(torah("Torah"), i) = torah("Exodus 14:20"))
by decide
```

Checked by the proof kernel of remez (kernel 3).

## The proof in plain words

```
PROVED

This claim has 2 parts, and all of them must hold.

Part 1. The claim is that for every “v” among the verses of Exodus 14:19-21, the number of letters in “v” equals 72.
  This is a claim about all 3 of the verses of Exodus 14:19-21. No single example can show it, so the checker went through every one of them, and it holds each time.

Part 2. The claim is that for every “i” among the numbers from 1 to 5852, either the number of letters in verse “i” of the whole Torah does not equal 72; or the number of letters in the result of the operation verse on the whole Torah does not equal 72; or verse “i” of the whole Torah equals Exodus 14:19; or verse “i” of the whole Torah equals Exodus 14:20.
  This is a claim about all 5,852 of the numbers from 1 to 5852. No single example can show it, so the checker went through every one of them, and it holds each time.

This result depends on:
  - the text of the Torah as it stands in this edition (UXLC 2.6, build 27.7)
```

## Exegesis

Israel stands trapped between Pharaoh's army and the sea. In three verses, Exodus 14:19-21, God's angel and the pillar of cloud move behind the people. The cloud gives darkness to one camp and light to the other. Then Moses stretches out his hand and a strong wind splits the waters. [Ibn Ezra](https://www.sefaria.org/Ibn_Ezra_on_Exodus_14.19.1), a medieval Spanish commentator, noted that these three verses are joined together and that each holds 72 letters. He also reported that books marked them as a sign of the secret of God's explicit Name. From them the Kabbalah reads seventy-two names of God, each three letters long.

The letters now add something more. In the whole Torah, no other two neighboring verses both hold 72 letters. This shape stands nowhere but at the sea. The Name is not scattered through the text. It gathers at one place: where Israel had no way forward and a way opened. A [midrash](https://www.sefaria.org/Bamidbar_Rabbah_13.7) says that Nachshon, a prince of Judah, was named for walking first into the waves. The names are woven into the moment that such trust answered. To pray with them is to stand again at that shore, where God's Name became a path through deep water.

**What was proved:** Exodus 14:19, 14:20 and 14:21 each have exactly 72 letters, and nowhere else in the Torah do two adjacent verses both have 72 letters, so the three-verse pattern occurs only at the splitting of the sea.

## Sources

- **[Ibn Ezra on Exodus 14:19:1](https://www.sefaria.org/Ibn_Ezra_on_Exodus_14.19.1).** Ibn Ezra says that these three verses are joined to one another and that each one has 72 letters. “הג' פסוקים דבוקים זה עם זה וכל אחד יש בו ע"ב אותיות”
- **[Ibn Ezra on Exodus 14:19:1](https://www.sefaria.org/Ibn_Ezra_on_Exodus_14.19.1).** Ibn Ezra reports that books marked these verses as a sign of the secret of God's explicit Name. “סימן סוד השם המפורש”
- **[Bamidbar Rabbah 13:7](https://www.sefaria.org/Bamidbar_Rabbah_13.7).** The midrash says Nachshon was named for being the first to go down into the waves of the sea. “עַל שֵׁם שֶׁיָּרַד תְּחִלָּה לַנַּחְשׁוֹל שֶׁבַּיָּם”

## Record

- Passage: the whole Torah
- Question: The 72 Names of God are discovered by finding three consecutive 72 letter passages - Exodus 14:19, 14:20, and 14:21. Are there any other instances of the 72-72-72 pattern in the Torah?
- Run: 2026-12-12T09:47:05-05:00
- Models: claude-opus-5-5 (proposing, refining, exegesis), claude-opus-5-5 (judging), effort high
- Style: default, no particular emphasis
- Text: Torah, Unicode/XML Leningrad Codex, UXLC 2.6, build 27.7
- Exploration: 12 tool calls before proposing
- Library: [masorah](https://masorah.dev)
- Resources: [The seventy-two names](https://github.com/timhwang/drash/blob/main/src/drash/resources/seventy-two-names.md)
- Tokens: 51,838 in (404,220 more read from cache), 33,989 out, over 16 calls
