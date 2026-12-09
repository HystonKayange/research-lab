
# Chichewa morphology-boundary benchmark: linguistic research report

## Executive result

The most defensible default for a human-annotated benchmark is a **conservative medium granularity**. It should mark:

1. independently productive grammatical prefixes or pre-stem elements (negation, subject agreement, tense/aspect/mood, object agreement, and clearly established modal or directional material);
2. noun-class prefixes when they are synchronically identifiable, with locatives treated separately because their morphological status is disputed;
3. clearly productive verbal extensions when their form, meaning, and argument-structure effect are supported in the particular word or paradigm; and
4. a final vowel only when it is demonstrably the verbal final-vowel slot in context, especially the ordinary 'a' versus subjunctive/negative 'e' contrast.

The lexical remainder should be annotated as a root or, where a root boundary is not securely recoverable, as the **safest synchronic stem**. A historically plausible internal split is not enough. Lexicalized nouns and verbs should not be decomposed merely because a sequence resembles a familiar extension. A benchmark record should be able to say WHOLE, UNCERTAIN, or EXCLUDED; forcing every orthographic token into a fine analysis would make the gold standard less reproducible.

This recommendation is not a claim that one theoretical category is settled. Chichewa descriptions differ over whether some pre-stem elements are prefixes, proclitics, or clitics, and over the status of noun-class material in nominalization. The benchmark can remain theory-neutral by recording a boundary plus a category label and an evidence/confidence label. The linguistic category should be preserved in the annotation metadata.

Notation used below:

- '|' is a proposed benchmark boundary; it is not a claim about ordinary Chichewa spelling.
- '-' in a cited interlinear example follows the source's analysis.
- WHOLE means that no internal boundary is licensed at the selected granularity.
- UNCERTAIN means that one or more analyses are plausible but the evidence is insufficient for a reproducible gold boundary.

## 1. Sources reviewed

The report gives priority to Chichewa-specific grammatical and phonological research. Page references refer to the cited editions or PDF pagination where available.

| Source | Main contribution used here |
|---|---|
| Sam A. Mchombo, *The Syntax of Chichewa* (2004), Cambridge Syntax Guides, especially chs. 2, 5–7 | Noun classes and agreement; the verbal macro-stem; pre-stem clitics; object marking; causative, applicative, passive, reciprocal, stative and reversive extensions; nominal derivation; reduplication; templatic/morphotactic issues. [Publisher record and contents](https://doi.org/10.1017/CBO9780511486302) and [official excerpt](https://assets.cambridge.org/052157/3785/excerpt/0521573785_excerpt.pdf). |
| Sam A. Mchombo, “Argument Structure and Morphology in Chichewa,” *Texas Linguistics Society 9* (2005/2007), pp. 204–221 | Root + extensions + final vowel as the verb-stem domain; subject/object markers; extension examples and argument-structure diagnostics; nominalization and reciprocalization. [Author's PDF](https://web.stanford.edu/group/cslipublications/cslipublicationsTLS/TLS9-2005/TLS9_Mchombo_Sam.pdf). |
| Sam A. Mchombo, “Chichewa (Bantu)” (2007), Blackwell reference chapter, pp. 500–520 | Compact descriptions of the subject/object markers, negative allomorphy, TAM/modal elements, and causative, applicative, passive, stative, reciprocal, and reversive extensions. [Chapter PDF](https://www.blackwellpublishing.com/content/BPL_Images/Content_store/WWW_Content/9780631226949/27Chap25.pdf). |
| Sam A. Mchombo, “Effects of Head-Marking on Constituent Order in Chichewa,” in *LFG 6* (2001), pp. 170–184 | Subject/object marking, constituent order, and the form SM-TAM-...-OM-verb stem. [Author's PDF](https://web.stanford.edu/group/cslipublications/cslipublications/LFG/6/pdfs/lfg01mchombo.pdf). |
| Joan Bresnan & Sam Mchombo, “Topic, Pronoun, and Agreement in Chicheŵa,” *Language* 63(4) (1987), pp. 741–782 | The syntactic and pronominal behavior of subject and object markers. [Author's PDF](https://web.stanford.edu/~bresnan/bresnan.mchombo.Lg.1987.pdf). |
| Joan Bresnan & Sam Mchombo, “The Lexical Integrity Principle: Evidence from Bantu,” *Natural Language & Linguistic Theory* 13 (1995), pp. 181–254 | Evidence for morphological non-locative noun-class prefixes and the special behavior of locatives; the dual inflectional/derivational uses of class material. [Author's PDF](https://web.stanford.edu/~bresnan/Bresnan-Mchombo1995_Article_TheLexicalIntegrityPrincipleEv.pdf). |
| Larry M. Hyman & Sam Mchombo, “Morphotactic Constraints in the Chichewa Verb Stem,” *BLS* 18 (1992), pp. 350–364 | Extension combinations and morphotactic constraints; a reason not to infer a universal fixed suffix order from one example. [BLS article/PDF](https://journals.linguisticsociety.org/proceedings/index.php/BLS/article/download/1579/1354/1549). |
| Greville G. Corbett & Al Mtenje, “Gender agreement in Chichewa,” *Studies in African Linguistics* 18(1) (1987), pp. 1–38 | The gender/class agreement system. [Repository record](https://scholarcommons.usf.edu/sal/vol18/iss1/1/). |
| Laura J. Downing & Al Mtenje, *The Phonology of Chichewa* (2017), Oxford University Press | Syllable structure, vowel hiatus/deletion, syllabic nasals, tone, and the phonological facts that can obscure a boundary. [OUP book record](https://global.oup.com/academic/product/the-phonology-of-chichewa-9780198724742). |
| A. Msaka & M. Biberauer, “Noun class prefixes aren’t nominalisers: Insights from deverbal nominalisation in Chichewa,” *Cambridge Occasional Papers in Linguistics* 16 (2024), pp. 229–262 | A recent Chichewa-specific reassessment of deverbal nominalization; argues that noun-class prefixes and final vowels are not generally required nominalizers and documents conversion and suffixation. [Open-access article](https://www.mmll.cam.ac.uk/files/v16_msaka_biberauer.pdf). |
| M. Simango, “Causative disguised as stative: the affix -ik/-ek in ciCewa,” *Southern African Linguistics and Applied Language Studies* 27(2) (2009), pp. 121–134 | A Chichewa-specific warning that -ik/-ek cannot be identified from shape alone as one simple productive category in every form. [Journal issue](https://www.tandfonline.com/toc/rall20/27/2). |
| S. Dubinsky & S. R. Simango, “Passive and Stative in Chichewa: Evidence for Modular Distinctions in Grammar,” *Language* 72(4) (1996), pp. 749–781 | Semantic/argument-structure diagnostics distinguishing passive and stative analyses. [DOI](https://doi.org/10.2307/416101). |
| Steven Paas, *Oxford Chichewa Dictionary*, 5th ed. (2016) | Lexical confirmation and variant forms, not a substitute for grammatical analysis. [OUP dictionary record](https://global.oup.com/academic/product/oxford-chichewa-dictionary-9780190416591). |
| Nathaniel Maxson, “A List of Some Common Chichewa Verbs with Their Common Variants” (compiled with dictionary sources) | A useful lexical-family index for examples such as lonjeza, maliza, nena, and panga; it is explicitly a word list and should be treated as secondary lexical evidence. [List](https://chichewa.wordpress.com/wp-content/uploads/2009/12/chichewa-verbs-and-common-variants.pdf). |

### What is source-grounded and what is an inference

The verbal template, the class/agreement system, the major extensions, and the phonological cautions are strongly supported by Chichewa-specific sources. The exact benchmark labels for particular tokens are an **annotation policy derived from those facts**, not a quotation from any one grammar. Lexical-family judgments below are often lower confidence because dictionaries list forms but do not always establish a productive synchronic morpheme boundary. Biblical or corpus occurrences are used to establish context and attestation, not as grammatical authorities.

There are genuine disagreements:

- Mchombo presents pre-stem material as clitic-like in the syntax of the verb, while the same elements are often described in morphological templates as prefixes or proclitics.
- Bresnan and Mchombo's lexical-integrity work supports a morphological analysis for non-locative noun-class markers but treats locatives as a special, less fully morphologized case.
- Traditional analyses often treat noun-class prefixes and final vowels as part of deverbal nominalization. Msaka and Biberauer (2024: 229–262) argue from Chichewa nominalization data that neither is generally essential.
- Extension order is constrained, but Hyman and Mchombo (1992) and later discussions do not support treating one simple order as exceptionless. Semantic and lexical factors matter.
- -ik/-ek has a productive stative/neutral use, but Chichewa-specific work warns that apparent -ik/-ek forms may be lexicalized or have causative-related histories.

## 2. Chichewa morphology overview

Chichewa is a Bantu language with a noun-class/gender system, extensive agreement, and a highly structured verb complex. Mchombo's overview describes a basic CV-oriented syllable system, five vowels, tone, noun-class agreement, and verbs consisting of a root plus extensions in a verb-stem domain (Mchombo 2004, excerpt pp. 1–2; Mchombo 2005/2007: 204–206). Downing and Mtenje (2017, ch. 5, pp. 90–108) show why the orthographic string is not a transparent morpheme sequence: Chichewa has vowel hiatus and deletion, syllabic nasals, consonant-sequence restrictions, and syllable-reduction processes.

For annotation, three distinctions are essential.

### 2.1 Morphological word versus syntactic word

The written verb may contain several grammatical elements before the lexical verb. Mchombo's syntactic analysis calls many of these **clitics/proclitics**, while the verb stem itself is a morphological constituent containing the root, extensions, and final vowel. Bresnan and Mchombo show that subject and object markers also have syntactic/pronominal functions. Thus “split” in the benchmark does not have to mean “all pieces are the same kind of affix.” It means that a reproducible boundary is present, with a category label such as SM, OM, TAM, NEG, EXT, or FV.

### 2.2 Root, stem, and lexical remainder

The **root/radical** is the lexical base to which verbal extensions can attach. The **derived stem** is the root plus one or more extensions, normally including the final vowel in the verb-stem domain. An **inflected surface form** adds pre-stem grammatical material and may add post-final clitic material. In actual Chichewa, a historical root boundary may be opaque, and a form can be synchronically lexicalized. The annotation rule is therefore:

> Make a root boundary only when the root recurs with the same meaning and the alleged extension recurs with a productive function. Otherwise retain the smallest well-supported lexical stem.

### 2.3 Written vowels and syllables are not morphemes

Every Chichewa verb normally has a final vowel, but not every vowel is a separate morpheme. A sequence such as ta-mba-su or ne-ne may have syllabic plausibility without any corresponding grammatical pieces. A boundary requires paradigmatic and grammatical evidence, not a consonant-vowel pattern. The apostrophe in forms such as m'nthawi is an orthographic indication of contraction or vowel loss; it is not itself a morpheme.

## 3. The Chichewa verbal complex

### 3.1 Best-supported template

A useful representation that combines Mchombo's syntactic and morphological descriptions is:

    [NEG] [SM] [TAM/ASPECT/MOOD] [MODAL/DIRECTIONAL/CONDITIONAL]
    [OM/REFLEXIVE] [VERB ROOT + EXTENSIONS + FV] [POST-FINAL CLITIC]

Mchombo's more explicit structural representation is approximately:

    NEG – SM – T/A – MOD – Macro-Stem
                             OM – Verb Stem
                                  Verb Root – Extension(s) – FV

See Mchombo 2004, ch. 5 §§5.2–5.6, pp. 63–75, and Mchombo 2005/2007: 208–210. The order is a strong default, not a promise that every pre-stem element occurs in every clause. Useful published examples include:

    zi-na-wa-thyol-ets-el-edw-a
    3PL.SM-PST-3PL.OM-hit-CAUS-APPL-PASS-FV

The closely related examples include u-na-thyól-ets-á ‘he/she caused to hit’, u-na-thyól-él-á ‘he/she hit for’, and zi-na-thyól-éts-él-édw-á with causative, applicative, and passive material (Mchombo 2005/2007: 204–208). Mchombo's LFG discussion also gives Mkángo u-da-ómb-án-íts-á, ‘the lion hit one another / caused ...’, with subject marker, past, root, reciprocal, causative, and final vowel (Mchombo 2001: 174–177).

### 3.2 Slot-by-slot annotation policy

| Slot | Typical material/function | Linguistic status | Default benchmark treatment |
|---|---|---|---|
| NEG | si-, sa-, and context-sensitive negative forms | Prefix-like or clitic-like pre-stem material; allomorphy and vowel deletion occur | Split when the negative construction is identifiable |
| SM | Class/person agreement marker | Agreement marker with syntactic/anaphoric properties; finite subject marking is normally obligatory | Split; label SM, not simply PREFIX |
| TAM/A/M | na-, ku-, ma-, dza-, ta-, ka-, sana-, etc. | Pre-stem clitic/proclitic or prefix-like grammatical material, depending analysis | Split when the value is established by clause context or paradigm |
| MOD/DIR/COND | ngo-, ka-, dza-, directional or conditional elements | Often a separate pre-stem clitic slot in Mchombo's account | Split if independently recognizable; otherwise do not guess from spelling |
| OM/REFL | class-sensitive object markers; invariant reflexive -dzi- | Object marker has pronominal and incorporated-object behavior; reflexive occupies the OM slot | Split when an object/reflexive reading is supported |
| Root | lexical base | Lexical morphology | Split only if a root is independently supported; otherwise use safest stem |
| Extensions | causative, applicative, passive, reciprocal, stative; restricted reversive and others | Suffixes in the verb-stem domain, with semantic and argument-structure effects | Split productive, compositional extensions; keep fossilized material in the lexical stem |
| FV | usually -a, contextually -e and other conditioned vowels | Final-vowel slot in the verb-stem template; not always an independent “tense” morpheme | Split when the verb-stem context licenses it; record its function as FV, SUBJ/NEG-FV, etc. |
| Post-final | -nso, -ni, and context-dependent clitic material | Clitic-like or suffix-like post-final material; -ni can mark second-person plural/formal object reference | Split only with context and a known function |

### 3.3 Pre-stem elements: affixes, clitics, or something else?

Mchombo (2004, ch. 5 §§5.3–5.4, pp. 64–70) explicitly discusses preverbal-stem morphemes as clitics. Subject and object markers nevertheless participate in agreement and pronominal syntax: an object marker can identify or incorporate an object and can permit the corresponding lexical NP to be omitted or reordered (Bresnan & Mchombo 1987: 741–782; Mchombo 2001: 174–179). Morphological descriptions often write the same pieces with hyphens as part of a verb template.

For a boundary benchmark, the safest solution is to separate **boundary annotation** from **theoretical category annotation**:

    boundary: ti|ku|ku|dalits|a|ni
    categories: SM|TAM|OM|STEM|FV|POSTFINAL
    status: clitic-like / agreement / verbal-stem material / post-final clitic

This avoids pretending that a syntactic clitic and a derivational suffix have identical grammatical status. It also avoids the opposite error of merging clearly productive pre-stem elements merely because one analysis calls them clitics.

### 3.4 Negation and allomorphy

Mchombo's examples distinguish a main negative si- from subordinate or dependent negative sa-, with vowel deletion in forms such as s-u-ku-wa-phwany-a; in a subordinate negative construction, u-sa-phwany-e has sa- and final -e (Mchombo 2007, pp. 501–504 in the chapter version; Mchombo 2004, ch. 5). The exact surface string therefore cannot be segmented by looking for a full si sequence. The benchmark should record an underlying/functional label where useful, e.g. s|a|na|wa|leng|e with s- marked as the reduced negative allomorph.

### 3.5 Object markers and reflexives

Object markers occupy a position between the outer pre-stem material and the verb stem. They are not ordinary syllable chunks. Their class-sensitive forms track the object, and the reflexive -dzi- is invariant (Mchombo 2005/2007: 208–210; Mchombo 2001: 174–179). The boundary is warranted when the marker has the expected object or reflexive function; a matching string inside a lexical root is not enough.

### 3.6 Post-final material

Some elements occur after the final vowel. Mchombo's index and discussion identify material such as second-person plural/formal -ni and the clitic -nso (‘also/again’ or related discourse meanings depending on context) as separate from the core verb stem (Mchombo 2004, ch. 5 and index entries for -ni and -nso). In forms such as Tikukudalitsani, -ni can be the post-final realization of plural/formal object reference, not merely an unclassified plural ending. These elements should not be treated as part of the root, but their segmentation requires sentence context. A word list alone may not distinguish a post-final clitic from a lexical ending.

## 4. Root, derived stem, and verbal extensions

### 4.1 Operational definitions

Use the following operational hierarchy.

1. **Root**: a recurring lexical base with a stable lexical contribution, independently attested in simple or related forms.
2. **Extension**: a recurring form with a productive grammatical/semantic function and, where relevant, a predictable effect on valency or argument structure.
3. **Derived stem**: root plus one or more accepted extensions, before or together with the final-vowel slot.
4. **Surface inflected form**: pre-stem agreement/TAM/negation material plus a derived stem, and possibly post-final material.
5. **Safest stem**: the lexical remainder used when a finer root/extension decomposition is not synchronically secure.

Do not infer the root by deleting a familiar-looking final sequence. Chichewa roots can be short, undergo phonological alternation, or occur only in lexicalized families. A candidate root must be tested against related forms, meaning, extension behavior, and native-speaker judgments.

### 4.2 Major extensions

| Extension | Common allomorphs/examples | Diagnostic | Benchmark rule |
|---|---|---|---|
| Causative | -its-/-ets-; thyol-ets-, phwany-its- | Adds a causer and generally increases valency; vowel harmony conditions the allomorph | Split when the causative meaning/valency is compositional; do not split a lexicalized ...its... by shape alone |
| Applicative | -ir-/-er-; phik-ir-a | Adds a beneficiary, instrument, locative, reason, or similar applied object | Split when the applied role is present or the family is otherwise clear |
| Passive | -idw-/-edw- | Promotes the underlying object and demotes/omits the agent; no ordinary OM in the passive analysis | Split when passive syntax/meaning is supported |
| Reciprocal | -an- | Group subject and mutual relation; changes argument structure | Split when reciprocal semantics are present; it can participate in further verbal and nominal morphology |
| Stative/neutral | -ik-/-ek- | Often suppresses an agent and presents a state or potential/inchoative result | Split only with a compositional stative reading or paradigm; lexicalized forms remain safer stems |
| Reversive | often -ul- in a restricted set | Reverses a lexical action, e.g. close/open, dress/undress | Usually keep inside a lexical stem unless a productive family is demonstrated |
| Positional/other restricted material | restricted or frozen forms | Meaning and productivity vary by lexeme | Do not make a boundary from orthographic resemblance alone |

Mchombo (2004, ch. 5 §§5.5–5.7, pp. 70–89; ch. 6, pp. 90–111) and Mchombo (2005/2007: 204–218) document these classes. The causative, applicative, passive, reciprocal, and stative examples are especially well supported. Mchombo's discussion of reversives (2004: ch. 6, around pp. 108–111) describes them as no longer fully productive; this is exactly the kind of form that should not automatically be fine-segmented.

### 4.3 Extension order is constrained but not a simple universal string rule

The literature discusses a preferred Causative–Applicative–Reciprocal–Passive ordering, often called CARP, and also the Mirror Principle. Hyman and Mchombo (1992: 350–364) show that Chichewa extension combinations have morphotactic constraints, but Mchombo (2004, ch. 7 §§7.5–7.7, pp. 118–130) and Mchombo (2005/2007: 205–208) emphasize that semantic and lexical factors complicate a simple one-order analysis. Therefore:

- use extension order as evidence after identifying the function;
- do not use an expected order to invent a boundary;
- do not assume that every sequence matching -ir-, -its-, -an-, or -dw- is an extension;
- record the order and the source analysis when a complex stem is accepted.

### 4.4 Reduplication

Mchombo (2004, ch. 7, pp. 112–118; Mchombo 2005/2007: 215–218) describes verbal reduplication as applying to the verb-stem domain, not to the outer subject/TAM/object material. Reduplication is therefore a morphological operation, not an invitation to split every repeated syllable. Annotators should mark a reduplicant only when the whole-word meaning and the language's reduplication pattern support it. Repeated CV strings inside a lexical root remain WHOLE within the lexical stem.

## 5. Nominal morphology

### 5.1 Noun-class prefixes and agreement

Chichewa nouns are commonly analyzed as a noun-class prefix plus a stem. Mchombo (2004, ch. 2, excerpt pp. 2–7) gives forms such as chi-soti/zi-soti and m-kondo/mi-kondo, and shows that modifiers agree with the noun class. The broad class inventory includes, among others:

| Class | Common prefix/form | Typical function or note |
|---|---|---|
| 1/2 | m(u)- / a- | human singular/plural; class 1 has some zero-prefix nouns |
| 3/4 | m(u)- / mi- | noun-class pair |
| 5/6 | li- / ma- | singular/plural pair; li- often has variable surface realization |
| 7/8 | chi- / zi- | noun-class pair; class 7 has productive derivational uses in some formations |
| 9/10 | nasal N- / N- | often no overt singular/plural contrast in the noun; agreement disambiguates |
| 12/13 | ka- / ti- | diminutive/related class functions |
| 14 | u- | abstract/deadjectival or other class functions, with derivational uses |
| 15 | ku- | infinitive/verb nominalization and class-15 agreement |
| 16–18 | pa-, ku-, mu-/m(u)- | locative classes; their morphologization is less uniform |

The inventory and agreement facts are documented in Mchombo (2004, ch. 2, pp. 14–31, especially the class table) and Corbett and Mtenje (1987: 1–38). Class labels are not simply singular/plural labels: class 9/10 nouns can show a nasal prefix without a visible number change, and class 15 ku- has infinitival behavior.

### 5.2 What should be split in nouns?

Default rules:

- split an identifiable non-locative noun-class prefix from its stem;
- split a productive diminutive/augmentative or other class-changing prefix when the base noun and agreement behavior are clear;
- do not split an initial nasal in a class-9/10 noun into N|stem solely because it is a nasal consonant; confirm the class pattern and lexical stem;
- do not split a locative pa-/ku-/mu- mechanically. Check whether it is a noun-class prefix, a preposition-like element, or a contracted locative phrase;
- record agreement on modifiers as evidence for class, but do not split an agreeing modifier into the noun's morphology;
- possessive/associative elements belong to the phrase-level construction. They are not automatically part of the noun's internal segmentation.

Bresnan and Mchombo (1995: 181–254) provide the strongest syntactic tests here. Non-locative class markers behave as morphological prefixes under lexical-integrity diagnostics, whereas locatives show exceptional syntactic independence. This is a real reason to use a LOCATIVE_STATUS flag rather than one universal noun-prefix rule.

### 5.3 Derived and deverbal nouns

Mchombo (2004, ch. 7, pp. 112–130; Mchombo 2005/2007: 214–216) documents agentive and non-agentive nominalization patterns such as:

    phunzits-a  -> m-phunzits-i       ‘teach’ -> ‘teacher’
    lemb-a      -> chi-lemb-o         ‘write’ -> ‘writing/script’
    kond-a      -> chi-kond-an-o      ‘like’ -> ‘relationship’
    kodz-a      -> chi-kodz-er-o      ‘urine’/related lexical noun

These examples support boundaries when the family and derivational meaning are clear. They do not establish that every final -o, every -i, or every noun-class prefix in every noun is productive. Msaka and Biberauer (2024: 229–262) provide a substantial Chichewa-specific challenge to the traditional generalization: their data include prefixless deverbal nouns and argue for at least four mechanisms—prefixation, prefix-plus-suffixation, suffixation without a class prefix, and conversion. Their conclusion means that a benchmark must not label all noun-initial class material as a nominalizer or all noun-final vowels as a nominal suffix.

### 5.4 Possessives and associative constructions

Noun-class agreement is visible in possessive/associative constructions, but the agreement element belongs to the construction rather than being a hidden segment inside the possessed noun. Annotate the noun's own class prefix and the separate possessive/associative word or clitic if the benchmark includes multiword morphology. Do not use agreement on a following word as evidence for a syllable boundary inside the noun.

## 6. Lexical-family evidence: lonjeza, lonjezo, lonjezedwa

The family is useful precisely because it illustrates the difference between a well-supported family relationship and a fully recoverable root segmentation.

### 6.1 Attested relationships

The lexical list based on Paas and related dictionaries records kulonjeza ‘to promise’, lonjezo/malonjezo ‘promise’, mutual forms such as lonjezano, and related nouns. The form wolonjezedwa occurs in the phrase ‘promised Messiah’ in Chichewa religious text. These attestations support the lexical base **lonjez-** (or a stem represented by lonjeza) and a passive-looking sequence -edw- in lonjezedwa.

The data do **not**, by themselves, establish that the correct synchronic root is lonj- plus a productive -ez-. The sequence -ez- may be part of the lexical verb stem or may reflect a derivational history that is no longer transparent to all speakers. The safest analysis is therefore:

| Form | Conservative analysis | What is secure | What remains open |
|---|---|---|---|
| lonjeza | lonjez-a | lexical verb stem and ordinary final vowel are plausible | whether lonjez- itself divides into root plus an extension |
| lonjezo | lonjez-o only if a non-agentive nominalizer is supported; otherwise lonjezo as lexical stem | lexical family relationship and a noun-forming alternation are plausible | whether -o is synchronically productive here; whether class material is absent by conversion |
| lonjezedwa | lonjez-edw-a | passive -edw-/-idw- is a productive Chichewa passive allomorph; final -a is verbal | whether the passive attaches to lonjez- as a synchronically compositional stem in this lexicalized expression |
| wo-lonjez-edw-a | class/agreement or relative/qualificative material + lonjez-edw-a | the -edw- passive analysis is much stronger than a split inside lonjez- | exact analysis of wo- depends on the clause and construction |

Mchombo's passive analysis (-idw-/-edw-, Mchombo 2004, ch. 6, pp. 90–95; Mchombo 2007, pp. 505–508) supports the passive boundary. Mchombo's nominalization examples support the possibility of a non-agentive -o, but Msaka and Biberauer (2024: 236–262) show why the class prefix/final-vowel analysis cannot be generalized without lexical and paradigm evidence.

### 6.2 Benchmark decision for this family

At the recommended medium level:

- annotate the lexical base conservatively as lonjez rather than forcing lonj|ez;
- split -edw- in a passive form when the passive meaning is present;
- split -o in lonjezo only if the annotation project has a dictionary/paradigm entry that treats it as a productive nominalizer; otherwise use lonjezo as the lexical stem;
- split a noun-class or relative/qualificative prefix only when its construction is identified;
- record lexicalized-or-opaque if the family relationship is clear but internal derivation is not.

This is more defensible than choosing the analysis that produces the most segments. Family evidence increases confidence in relatedness; it does not automatically license every possible historical boundary.

## 7. Segmentation granularity

### 7.1 Three candidate standards

| Level | Definition | Advantages | Disadvantages and risks |
|---|---|---|---|
| **A. Coarse** | Major grammatical prefix(es) + one lexical/derived stem, e.g. ndi\|dza\|mu\|pangirira | High inter-annotator reliability; low native-speaker burden; robust to root/extension disputes; useful for broad grammatical-boundary detection | Misses productive applicative/passive/reciprocal distinctions; conflates root and stem; weaker linguistic resolution; hides final-vowel alternations |
| **B. Medium** | Productive grammatical material + lexical root or safest derived stem + clearly supported extensions; FV split when its slot/function is licensed | Best balance of linguistic defensibility, reproducibility, and useful boundary information; allows productive valency morphology without forcing opaque lexical history | Requires context and trained judgments; some root versus stem decisions remain disputed; final-vowel and nominalizer policies need explicit exceptions |
| **C. Fine** | Root + every supported extension + final vowel and productive nominalizer, with additional internal derivation where claimed | Maximum morphological detail; useful for linguistic analysis and some paradigmatic studies; exposes allomorphy and extension ordering | High annotation burden; lower reliability; substantial risk of treating lexicalized sequences, syllables, or orthographic contractions as morphemes; disagreements over root and nominalization become gold-label noise |

### 7.2 Recommendation: Level B with explicit conservative escape hatches

Choose **B, medium**, with the following policy:

1. Split productive pre-stem grammatical elements (NEG, SM, TAM, MOD/DIR, OM/REFL) when context or paradigm identifies them.
2. Split non-locative noun-class prefixes when class/agreement evidence is available.
3. Split causative, applicative, passive, reciprocal, and stative extensions when their meaning, valency, or lexical family supports them.
4. Treat restricted reversive and lexicalized -ik/-ek, -its/-ets, -ir/-er, or similar sequences as part of the safest stem unless productivity is demonstrated.
5. Split the verbal final vowel only when the word is demonstrably in the verbal-stem template. Label -a as FV and -e with its constructional function, rather than pretending that the final vowel always carries the same grammatical meaning.
6. Treat noun-final -o/-i/-e as a derivational or lexical boundary only when the nominal paradigm supports it. Do not apply a universal “noun final vowel” rule.
7. Split post-final -nso, -ni, and similar material only with sentence context and a documented function.
8. When the lexical remainder is secure but the internal root is not, use one STEM segment and attach OPAQUE or LEXICALIZED metadata.

Level B is not chosen because it is expected to yield better scores for a particular system. It is chosen because it aligns the benchmark with the strongest stable generalizations while keeping disputes visible rather than encoding them as arbitrary gold boundaries.

### 7.3 Required annotation fields

Each token should have at least:

    surface_form
    normalized_form
    language/variety_status
    context_or_sentence_id
    segmentation
    segment_categories
    whole-word_gloss
    analysis_status: ANALYZABLE | WHOLE | UNCERTAIN | EXCLUDED
    confidence: HIGH | MEDIUM | LOW
    lexicalized: yes/no/uncertain
    locative_status: no/yes/uncertain/not-applicable
    alternative_analysis
    evidence_source
    annotator_note

This makes it possible to evaluate boundary decisions without pretending that all disagreements have the same cause.
## 8. Operational annotation decision tree

The following procedure is intended for a native Chichewa annotator working with the word in its sentence context.

### Step 1: Is the token actually Chichewa in the target variety?

- Check spelling variants, capitalization, apostrophes, and the project's Chichewa/Chinyanja variety policy.
- Check whether the token is a proper name, a loan, a code-switch, a Bible/register-specific spelling, or an orthographic error.
- If it is not securely in scope, label EXCLUDED and record the reason. Do not repair it into a presumed Chichewa form.

### Step 2: Is enough context available?

- A finite verb cannot always be analyzed from the word alone: tense, negation, subject/object agreement, final-vowel choice, and post-final clitics can depend on the clause.
- If context is absent and more than one analysis remains plausible, use UNCERTAIN rather than infer a full template.
- A dictionary headword may support a lexical stem, but it does not by itself establish the syntactic function of a pre-stem or post-final element.

### Step 3: Identify independently grammatical pre-stem material

Ask, in order:

1. Is there a negative marker or its reduced allomorph?
2. Is there a subject/agreement marker licensed by the clause?
3. Is there a tense, aspect, mood, conditional, modal, or directional element?
4. Is there an object marker or reflexive in the expected slot?

Split each element that has a grammatical function in the sentence. Label the function, even if the theoretical analysis calls it a clitic rather than an affix.

### Step 4: Find the lexical core

- Consult a Chichewa dictionary and related forms.
- Test whether the candidate root recurs with a stable meaning.
- If the root boundary is unclear, retain the shortest well-supported lexical or derived stem.
- Do not delete a sequence merely because it resembles an extension or because the remainder happens to be a possible syllable.

### Step 5: Test each alleged extension

For every proposed causative, applicative, passive, reciprocal, stative, or reversive boundary, require at least two of the following:

- recurring form in other Chichewa words with the same function;
- corresponding semantic effect;
- argument-structure or agreement change;
- a related base verb or noun;
- support from a grammar or dictionary paradigm;
- native-speaker confirmation in a minimal contrast.

One source of evidence can be enough for a well-established passive or class prefix in context, but a suspicious internal sequence should not be accepted on spelling alone.

### Step 6: Decide whether the final vowel is a verbal final vowel

- If the form is a finite, subjunctive, negative-subordinate, imperative, or other verbal construction with a recognized final-vowel slot, split the vowel and label its function.
- If the form is a lexical noun or adjective, do not split its final vowel automatically.
- If the form is a deverbal noun, consult the nominalization paradigm; traditional analyses and recent Chichewa-specific research do not support one universal noun-final rule.

### Step 7: Check for morphophonology

Before rejecting a boundary, check:

- vowel deletion or hiatus resolution;
- vowel harmony in causative/applicative allomorphs;
- nasal assimilation and syllabic nasals;
- consonant or glide alternations;
- a reduced negative form;
- a surface vowel that is not the underlying form expected from the paradigm;
- orthographic apostrophe or contraction.

The boundary may be real even when the underlying morpheme is not copied literally on the surface. Record the allomorph rather than splitting a different surface substring.

### Step 8: Check for post-final material

Look for a documented post-final clitic such as -nso or -ni. Require context. A final sequence that happens to match a clitic is not enough.

### Step 9: Choose the coarsest analysis that preserves the supported facts

If the pre-stem grammar is clear but root/extension structure is disputed, use grammatical segments plus one STEM segment. If the noun-class prefix is clear but the derivation is not, use class prefix plus lexical stem. This is the recommended Level B escape hatch.

### Step 10: Assign status and confidence

- ANALYZABLE/HIGH: every proposed boundary has strong grammatical or lexical evidence.
- ANALYZABLE/MEDIUM: the major boundaries are supported but an internal root, final vowel, or constructional category remains somewhat uncertain.
- UNCERTAIN/LOW: more than one analysis remains plausible and would change the boundary labels.
- WHOLE: the token is in scope but no internal boundary is securely established at Level B.
- EXCLUDED: not a valid target-language token or not in the benchmark's language/variety scope.

## 9. Anti-oversegmentation rules

### 9.1 Evidence required for a boundary

A candidate boundary such as vu|ti|ka, ta|mba|su, pa|ngi|ra, le|nge, or ne|ne should be called morphological only when the candidate pieces are independently evidenced. At minimum, the project should be able to answer:

1. Does the alleged piece recur across unrelated lexical bases?
2. Does it contribute a stable grammatical or derivational meaning?
3. Does it affect valency, agreement, noun class, tense/aspect/mood, polarity, or discourse function?
4. Does the same function occur with allomorphs or phonologically different forms?
5. Is the proposed base attested as a word or in a productive paradigm?
6. Do native speakers accept a contrast between the base and the derived form?
7. Is there a Chichewa-specific grammatical or dictionary source supporting the analysis?

A sequence fails this test if its only evidence is that each chunk is a possible CV syllable, that the chunks resemble syllables in another language, that deleting the chunks leaves a pronounceable string, or that a translation can be guessed after the split.

### 9.2 Required treatment of the supplied anti-oversegmentation examples

#### movutika

The word can occur as an adverbial or stative-looking form meaning roughly ‘with difficulty’ in context. The spelling supports a possible locative/adverbial element mo- plus a lexical remainder, but the internal sequence vutik is also compatible with a lexicalized stative-related stem. A form of the general stative extension -ik/-ek is documented, but Simango's Chichewa-specific work warns that the form is not automatically productive in every lexical item.

- Do not annotate vu|ti|ka.
- Provisional Level-B treatment: mo|vutika if the sentence establishes mo- as a locative/adverbial element; otherwise WHOLE/UNCERTAIN.
- A finer mo|vut|ik|a analysis requires a related base and a compositional stative reading.
- Evidence: Mchombo 2004, ch. 6, pp. 90–111; Simango 2009; Downing and Mtenje 2017, ch. 5 for the phonological warning.

#### chitambasulire

The initial chi- can be a class-7 or related grammatical/derivational element, but the construction and part of speech must be checked. The remainder tambasulire is not safely decomposed from the word alone. A possible analysis with a lexical base tambasul- and an applicative-looking -ir- plus final -e is only a hypothesis until a paradigm shows that the same -ir- has its ordinary applied function.

- Do not annotate ta|mba|su or any syllable-by-syllable equivalent.
- Provisional Level-B treatment: chi|tambasulire when chi- is confirmed as the class/agreement element; otherwise WHOLE/UNCERTAIN.
- Possible fine alternative: chi|tambasul|ir|e, LOW confidence, only after native and lexical confirmation.
- Evidence: Mchombo 2004, ch. 2 for chi- and ch. 5 for applicative -ir/-er; Downing and Mtenje 2017, ch. 5 for the non-morphemic status of syllable structure.

#### Ndidzamupangira

This is the strongest of the five examples for an internal extension. The lexical family includes kupanga ‘make/do’ and applied forms meaning ‘make for’ or ‘advise’, and -ir-/-er- is the productive applicative family.

- Do not annotate pa|ngi|ra.
- Provisional Level-B treatment: ndi|dza|mu|pang|ir|a.
- The segmentation is supported by the 1SG subject marker, future/remote-future dza-, class-1 object marker mu-, root pang-, applicative -ir-, and verbal final vowel -a.
- Evidence: Mchombo 2004, ch. 5 §§5.5–5.7, pp. 70–89; Mchombo 2005/2007: 204–216; the lexical family in Maxson's list.

#### sanawalenge

In a negative past construction meaning ‘did not create them’, the surface initial s- is a reduced negative allomorph before the subject marker a-. The rest is subject a-, past na-, class-2 object wa-, lexical base leng-, and final -e associated with the negative/dependent construction.

- Do not annotate le|nge.
- Provisional Level-B treatment: s|a|na|wa|leng|e.
- The initial s- is not a syllable to be merged with the following a-; it is the surface form of the negative construction.
- Evidence: Mchombo 2004, ch. 5; Mchombo 2007, pp. 501–504, for negative allomorphy and final -e; Bresnan and Mchombo for agreement/object-marker behavior.

#### ndisananene

In the context ‘before I say’, sana- is best treated as one temporal pre-stem element ‘before/not yet’, not as a syllabic sa|na split. The lexical root is nen- and final -e is licensed by the dependent/subjunctive construction.

- Do not annotate ne|ne.
- Provisional Level-B treatment: ndi|sana|nen|e.
- Alternative in a different negative-past context: ndi|sa|na|nen|e could be possible, but the ‘before I say’ context selects the temporal sana- analysis.
- Evidence: Mchombo 2007, pp. 501–504, for sana- and final -e; Maxson's lexical evidence for nena ‘say’; Downing and Mtenje for the non-transparent phonology of the final vowel.

### 9.3 General anti-oversegmentation rules

1. One syllable is not one morpheme.
2. A possible root is not established by the fact that the remainder is pronounceable.
3. A string matching an extension is not an extension without meaning or paradigm evidence.
4. A final vowel is a boundary only in a licensed verbal or nominalizing construction.
5. A class prefix is a boundary only when class/agreement or lexical evidence supports it; initial nasals and locative material require special care.
6. Orthographic apostrophes, vowel deletion, and consonant alternation are not extra morphemes.
7. A lexical family establishes relatedness before it establishes a particular root boundary.
8. When two fine analyses remain possible, choose the safest stem and record the alternative rather than averaging the analyses into a false split.
## 10. Difficult-example analyses

The following judgments assume the words are in the contexts indicated by their ordinary uses. Where context could alter the analysis, that is stated explicitly.

### 10.1 Summary table

| Form | Recommended Level-B segmentation | Functions of proposed segments | Confidence | Alternative or caveat |
|---|---|---|---|---|
| Tikukudalitsani | ti\|ku\|ku\|dalits\|a\|ni | ti- 1PL SM; first ku- present/progressive TAM; second ku- object marker, likely 2SG; dalits is safest lexical/derived stem; -a verbal FV; -ni plural/formal post-final marker | HIGH for ti/ku/ku/a/ni; MEDIUM-LOW for dalits internal structure | A finer dal\|its\|a may be possible if a productive causative/lexical paradigm for dalitsa is established; do not force it from shape |
| matsiriziro | ma\|tsiriziro | ma- class-6 plural; tsiriziro safest lexical noun stem | HIGH for ma-; LOW-MEDIUM for internal noun structure | ma\|tsirizir\|o or ma\|tsiriz\|ir\|o may be proposed from a nominalizing/applied family, but current evidence does not make either reproducible |
| ndidzamwenso | ndi\|dza\|mwe\|nso, marked UNCERTAIN | ndi- 1SG SM; dza- future/remote-future or related dza- TAM; mwe is surface lexical-stem remainder of drink; -nso post-final ‘again/also’ | HIGH for ndi/dza and the post-final function; LOW-MEDIUM for mwe and its vowel | A dialectal or orthographic variant may reflect ndi\|dza\|mwa\|nso; do not treat e as a new root or extension without phonological evidence |
| chitambasulire | chi\|tambasulire, UNCERTAIN | chi- possible class-7/derivational or agreement material; tambasulire safest lexical remainder | MEDIUM for chi- if context confirms its class function; LOW internally | chi\|tambasul\|ir\|e is possible only with a native-confirmed applicative/final-vowel analysis |
| Analigawa | a\|na\|li\|gaw\|a | a- 3SG SM; na- past; li- class-5 object marker; gaw- lexical root ‘divide’; -a FV | HIGH | If the project does not require root/FV distinction, a\|na\|li\|gawa is the safe coarser form |
| sanawalenge | s\|a\|na\|wa\|leng\|e | s- reduced negative; a- 3SG SM; na- past; wa- class-2 OM; leng- lexical root ‘create’; -e negative/dependent FV | HIGH for grammatical sequence; MEDIUM for exact final-vowel label | A surface-oriented annotation may call the first unit sa- rather than s- plus a-, but the boundary after the negative marker must remain explicit |
| wolonjezedwa | wo\|lonjez\|edw\|a | wo- relative/qualificative agreement material, construction-dependent; lonjez- safest lexical stem; -edw- passive; -a FV | HIGH for passive/FV; MEDIUM for wo- category; MEDIUM for root opacity | Do not force lonj\|ez; wo- may be analyzed as a fused relative/qualificative prefix rather than a simple noun-class prefix |
| itamaliza | i\|ta\|maliz\|a | i- class-9 or other subject agreement; ta- temporal/conditional/dependent pre-stem element; maliz- lexical stem ‘finish’; -a FV | MEDIUM-HIGH | If ta- is not licensed by the sentence, use i\|tamaliza or UNCERTAIN; do not split ta into syllables |
| movutika | mo\|vutika, UNCERTAIN | mo- possible locative/adverbial element; vutika safest stative/lexical stem | MEDIUM-LOW | mo\|vut\|ik\|a only if the stative analysis is compositional; WHOLE if mo- is lexicalized |
| Ndidzamupangira | ndi\|dza\|mu\|pang\|ir\|a | ndi- 1SG SM; dza- future/remote-future; mu- class-1 OM; pang- root ‘make/do’; -ir- applicative; -a FV | HIGH | In a different lexical sense, pangir- may be stored as a lexicalized applied stem, but the applied boundary is strongly supported here |
| ndisananene | ndi\|sana\|nen\|e | ndi- 1SG SM; sana- ‘before/not yet’ pre-stem marker; nen- root ‘say’; -e dependent/subjunctive FV | HIGH in the ‘before I say’ context | ndi\|sa\|na\|nen\|e is an alternative only in a different negative-past construction |
| M’nthaŵi | UNCERTAIN; provisional display m'\|nthawi only if locative context is confirmed | m' is contracted mu-/m(u)- locative material; nthawi is the lexical noun, plausibly class 9/10; apostrophe marks contraction, not a segment | HIGH that the apostrophe is orthographic; MEDIUM-LOW for a morpheme boundary | WHOLE is preferable when the token is a fixed contracted phrase or when locative morphologization is not established; do not split N\|thawi from spelling alone |

### 10.2 Individual analyses and source basis

#### Tikukudalitsani

The most defensible word-level structure is:

    ti|ku|ku|dalits|a|ni
    1PL.SM|TAM|OM|safest lexical stem|FV|post-final plural/formal

The outer sequence is structurally well supported by the Chichewa template: subject marker, tense/aspect, object marker, verb stem, final vowel, and post-final material. Mchombo's discussion of -ni identifies plural/formal post-final behavior, and the lexical family for dalitsa should be checked in the project's dictionary. The string dalits may be a lexicalized causative-related stem, but the data supplied here do not establish a productive dal|its split. The recommended Level-B analysis therefore keeps dalits together. Confidence is HIGH for the grammatical material and MEDIUM-LOW for the internal lexical analysis.

#### Matsiriziro

The form is attested with the meaning ‘end(s)’ and is related to the lexical family of maliza/tsiriza, but dictionary and concordance evidence do not by themselves settle whether the ending is a productive -ir-o sequence, a lexicalized noun stem, or a variant involving the verb extension. The class-6 plural prefix ma- is the robust boundary. The recommended label is:

    ma|tsiriziro
    class 6 plural|safest lexical noun stem

A project that has native-confirmed paradigms for tsiriza/tsirizira may record a secondary analysis ma|tsiriz|ir|o, with -ir- as an applicative/nominalizing-related element and -o as a non-agentive nominal ending. That is not the default gold analysis because Msaka and Biberauer (2024) show that noun-final vowels and class prefixes are not uniformly nominalizing in Chichewa. Evidence: Mchombo 2004, ch. 7; Mchombo 2005/2007: 214–216; Msaka and Biberauer 2024: 229–262; dictionary-family evidence from Paas/Maxson.

#### Ndidzamwenso

The sentence-attested form means ‘I will drink again’. The future/remote-future dza- and the post-final clitic -nso are independently supported. The remaining surface mwe is problematic: the basic verb is mwa ‘drink’ with a short root and final vowel, while the attested spelling has e before nso. The conservative annotation is therefore:

    ndi|dza|mwe|nso
    1SG.SM|future/remote future|surface stem remainder|post-final ‘again/also’

The boundary before nso is much stronger than a claim that e is a productive final-vowel morpheme. Treat mwe as an allomorphic/orthographic remainder and mark the token UNCERTAIN until the target variety's phonology and orthographic convention are checked. A form ndi|dza|mwa|nso is a genuine alternative. The attestation of the word in a Chichewa Bible translation establishes the intended ‘again’ context, while Mchombo's discussion of -nso and Downing and Mtenje's phonology support the need to distinguish the clitic boundary from the surface vowel.

#### Chitambasulire

The context in which the form is ordinarily encountered describes an arm or hand as extended. The initial chi- can have class-7 or related derivational/agreement behavior, but the word's exact part of speech and construction need to be checked. The safe Level-B analysis is:

    chi|tambasulire
    possible class/agreement material|safest lexical remainder

It is not defensible to split ta|mba|su or to assert tambasul|ir|e from the string alone. If a native speaker supplies a paradigm in which tambasula is a base and -ir- has an applied function with the expected argument, then chi|tambasul|ir|e becomes possible. Until then the internal analysis is LOW confidence. Mchombo supports the grammatical status of chi- and the form/function of applicative -ir/-er, but neither source alone establishes this particular lexical item.

#### Analigawa

In the ordinary finite reading ‘he/she divided it’, the analysis is:

    a|na|li|gaw|a
    3SG.SM|past|class-5 OM|root ‘divide’|FV

The subject marker and past marker fit the finite template; li- is the object marker for a class-5 object; and gaw- is a well-supported lexical root. Confidence is HIGH. If the project has not independently verified the root/FV distinction for gawa, a|na|li|gawa is an acceptable coarser annotation, but the recommended medium analysis is the six-part form.

#### Sanawalenge

In the ordinary negative-past reading ‘did not create them’, the sequence is:

    s|a|na|wa|leng|e
    reduced NEG|3SG.SM|past|class-2 OM|root ‘create’|negative/dependent FV

The initial negative is reduced before the vowel-initial subject marker. This is precisely the kind of allomorphy that makes literal string matching unsafe. The final -e is not a syllable remainder; it belongs to the negative/dependent verbal construction. Confidence is HIGH for the main sequence, with MEDIUM confidence only about how the project wants to name the final-vowel function. A surface-oriented policy may label the first two letters as one allomorphic sa- unit, but it must document that this is a representational choice and must preserve the grammatical negative boundary.

#### Wolonjezedwa

The safest analysis is:

    wo|lonjez|edw|a
    relative/qualificative agreement|lexical stem ‘promise’|PASS|FV

The form means ‘promised’ in the relevant adjectival/relative use. The passive allomorph -edw- is strongly supported by Chichewa grammars and the promoted-object/passive diagnostics. The lexical family lonjeza/lonjezo supports lonjez- as the safest lexical stem, but it does not license lonj|ez. The wo- segment should be labeled REL/QUAL or agreement material unless the full noun phrase shows that the project is using a noun-class analysis. Confidence is HIGH for passive and final vowel, MEDIUM for the outer construction and the root boundary.

#### Itamaliza

The likely temporal/dependent reading is ‘when/after it finishes’, with:

    i|ta|maliz|a
    subject agreement|temporal/dependent pre-stem element|lexical stem ‘finish’|FV

The verb family maliza is well attested. The ta- element is a documented Chichewa pre-stem tense/aspect/dependent element, but its exact value depends on the clause. If the sentence does not license that construction, the token should be UNCERTAIN rather than split mechanically. Confidence is MEDIUM-HIGH in the stated temporal context and lower without context.

#### Movutika

The word is commonly used in an adverbial/stative environment meaning ‘with difficulty’. A possible representation is:

    mo|vutika
    possible locative/adverbial material|safest lexical/stative stem

The major uncertainty is whether mo- is an independently functioning locative element in this occurrence or part of a lexicalized adverb, and whether -ik- has the productive stative function. The benchmark should not use vu|ti|ka, and it should not call -ik- a stative extension without a base and semantic contrast. Confidence is LOW-MEDIUM. A native speaker or lexicographer should decide between mo|vutika, vutika as a whole lexical stem, and a fully compositional stative analysis.

#### Ndidzamupangira

The analysis is:

    ndi|dza|mu|pang|ir|a
    1SG.SM|future/remote future|class-1 OM|root ‘make/do’|APPL|FV

The lexical family includes panga ‘make/do’ and applied forms meaning ‘make for’ or ‘advise’. The applicative adds a beneficiary or related applied participant. This is a high-confidence example of a productive extension and should be split at -ir-. Evidence: Mchombo 2004, ch. 5 §§5.5–5.7, pp. 70–89; Mchombo 2005/2007: 204–216; lexical evidence from Paas/Maxson.

#### Ndisananene

In the context ‘before I say’, the analysis is:

    ndi|sana|nen|e
    1SG.SM|before/not-yet pre-stem marker|root ‘say’|dependent/subjunctive FV

The one-piece sana- analysis is crucial. It prevents a syllabic sa|na split and is supported by Chichewa descriptions of the ‘before/not yet’ marker and its relation to final -e. The alternative ndi|sa|na|nen|e belongs to a different negative-past analysis and should not be selected when the sentence meaning is ‘before I say’. Confidence is HIGH in that context.

#### M'nthawi

The apostrophe is an orthographic contraction. Mchombo's noun-class discussion identifies locative mu-/m(u)- material, while Bresnan and Mchombo (1995: 239–254) show that locative elements are less uniformly morphological than non-locative noun-class prefixes. Nthawi is a lexical class-9/10 noun meaning ‘time’; its initial nasal should not be separated from the stem without independent class/lexical evidence.

The recommended record is:

    status: UNCERTAIN
    provisional display: m'|nthawi
    category: contracted LOCATIVE + lexical noun
    confidence: LOW-MEDIUM for the locative boundary; HIGH that apostrophe is not a morpheme

If the sentence uses the form as a fixed contracted preposition-plus-noun phrase, WHOLE may be preferable for a word-internal benchmark. If the annotation project explicitly includes contracted locative clitics, m'|nthawi can be retained with LOCATIVE_STATUS=UNCERTAIN. Never annotate the apostrophe as an independent segment and never infer N|thawi just from the initial nasal.

## 11. Unresolved linguistic questions

1. **Clitic versus affix status.** The benchmark can label boundaries while retaining both analyses, but a final theory-oriented corpus may need a separate morphosyntactic tier.
2. **Root versus fossilized extension.** Forms containing -ik/-ek, -its/-ets, -ir/-er, or -ez- can be historically related to productive morphology without having a productive boundary for every speaker or lexeme.
3. **Extension ordering.** CARP and Mirror-Principle generalizations are useful diagnostics but not a complete exceptionless grammar.
4. **Final vowels.** Verbal -a/-e is a robust stem-slot generalization; noun-final vowels and deverbal nominalization are more controversial. Msaka and Biberauer's analysis should be represented as a live alternative to traditional descriptions.
5. **Locative morphology.** pa-, ku-, and mu-/m(u)- can be prefix-like, clitic-like, or phrase-level elements depending on construction and variety.
6. **Class-9 nasals.** The initial nasal may be class morphology, part of a lexical stem, or phonologically conditioned; the lexical and agreement paradigm must decide.
7. **Variety and orthography.** Chichewa, Chinyanja/Cinyanja, Malawian and Zambian varieties, older orthographies, and Bible translations may differ in vowel deletion, tone marking, apostrophe use, and lexical choice.
8. **Post-final clitics.** -nso, -be, -di, -tu, and related forms can attach to more than one host and have prosodic behavior that is not equivalent to a derivational suffix. Context is essential.
9. **Lexicalized nominalization.** A noun can preserve a family relationship even when speakers no longer compute it as root plus productive suffix. Such nouns should be tagged lexicalized rather than used as evidence for a universal rule.
10. **Annotation of non-finite and relative forms.** Final-vowel and relative/qualificative elements can be construction-sensitive; examples like wolonjezedwa require sentence-level annotation.

## 12. Confidence and limitations

### High-confidence generalizations

- Chichewa has a structured finite verb complex with subject agreement, tense/aspect/mood and polarity material before a verb-stem domain.
- Object markers occupy a recognizable pre-stem slot and have pronominal/agreement functions.
- The verb-stem domain contains a lexical root or stem, productive extensions, and a final vowel.
- Causative, applicative, passive, reciprocal, and many stative patterns are real Chichewa morphology, with documented semantic and argument-structure effects.
- Non-locative noun-class prefixes and agreement are central to nominal morphology.
- Syllabification and orthography cannot be used as a substitute for morphology.

### Medium-confidence policy choices

- Treating every clearly grammatical pre-stem unit as a benchmark boundary while recording clitic/affix status separately.
- Splitting final -a/-e in a licensed verbal construction.
- Treating a lexicalized remainder as one STEM segment rather than forcing a historical root analysis.
- Using class prefix plus safest noun stem as the default for uncertain derived nouns.

### Low-confidence or token-specific judgments

- The internal structure of dalits in Tikukudalitsani.
- The internal noun structure of matsiriziro.
- The surface vowel and segmentation of ndidzamwenso.
- The status of chi- and the alleged applicative in chitambasulire.
- The locative status of mo- in movutika.
- The exact constructional category of wo- in wolonjezedwa without its noun phrase.
- The analysis of contracted m'nthawi without sentence context and variety information.

### What should be validated before gold release

A trained team should prepare a small elicitation set for every disputed extension and construction:

- simple base verb;
- candidate causative/applicative/passive/reciprocal/stative;
- a sentence testing the new argument or semantic role;
- a negative or dependent clause testing the final vowel;
- noun-class and agreement contexts;
- a phrase testing locative or relative/qualificative status;
- a lexicalized control with the same orthographic substring.

At least one native Chichewa annotator and one trained Bantu linguist should independently annotate the pilot. Disagreements should be resolved by documenting the evidence and, when necessary, assigning UNCERTAIN rather than by majority vote over unsupported fine splits.

## Final handoff

### Recommended annotation granularity

**Level B: conservative medium granularity**, with productive grammatical prefixes/clitics and well-supported verbal extensions split, the lexical remainder kept as the safest root/stem, and the verbal final vowel split only when its constructional slot is clear.

### Strongest scholarly justification

The strongest basis is the convergence of Mchombo's Chichewa-specific verb-stem and argument-structure analyses (2004, chs. 5–7; 2005/2007: 204–221), Bresnan and Mchombo's agreement/object and lexical-integrity work (1987; 1995), and Msaka and Biberauer's recent Chichewa-specific evidence that nominalization cannot be reduced to one universal noun-class-plus-final-vowel rule (2024: 229–262).

### Rules that change a naive or overly fine annotation approach

- Do not equate syllables with morphemes.
- Do not split every sequence resembling -ir-, -its-, -an-, -ik-, -ez-, or -dw-.
- Do not treat every noun-final vowel as a nominal suffix.
- Do not treat every noun-initial nasal or locative syllable as a noun-class prefix.
- Do not force a root boundary when the synchronic lexical stem is opaque.
- Do not ignore negative allomorphy, vowel deletion, vowel harmony, or contraction.
- Do not analyze post-final clitics without context.
- Do not resolve theoretical disagreement by silently selecting the analysis with more boundaries.

### Areas requiring native-speaker judgment

Lexicalization, dialect-specific vowel alternations, the exact meaning of -ik/-ek, the internal structure of dalitsa, matsiriziro, chitambasulire, movutika, and the surface alternation in ndidzamwenso require native-speaker judgments in sentences, not isolated spelling inspection.

### Areas where a trained linguist is preferable

A Bantu-trained linguist should adjudicate root versus extension, extension ordering, locative morphologization, deverbal nominalization, relative/qualificative constructions, and whether a form is synchronically productive or lexicalized. A native speaker is indispensable for acceptability and meaning; a linguist is preferable for making the comparison explicit and consistent across paradigms.

### Overall confidence

**High for the broad template and anti-oversegmentation principles; medium for the recommended benchmark policy; medium-to-low for several isolated difficult tokens.** The guideline is defensible as a human annotation standard precisely because it preserves those uncertainty distinctions instead of presenting every fine-grained analysis as equally established.
