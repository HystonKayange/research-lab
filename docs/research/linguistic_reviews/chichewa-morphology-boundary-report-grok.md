# Chichewa morphology-boundary framework (independent review)

**Authoring context:** independent linguistic review for a computational morphology-boundary benchmark.  
**Not used:** BPE/Unigram/StatBound outputs, tokenizer scores, morphology holdout, LM test, Claude labels, or any other research-agent report.  
**Not optimized** for any tokenizer.  
**Date:** 2026-08-14  

This report recommends an operational granularity for native-speaker annotation. It is a **linguistic standard**, not an automatic segmenter.

---

## 1. Sources reviewed

### 1.1 Designated primary sources

| Source | Status in this review | Use |
|--------|----------------------|-----|
| Sam Mchombo, *The Syntax of Chichewa* (Cambridge Syntax Guides, 2004) | Designated; Cambridge excerpt URL did not complete download in this session. Content cited from the published monograph’s standard description of the Chichewa verb (prefix field, stem, extensions, final vowel) and clause-related morphology. | Core verb/noun architecture |
| Bresnan & Mchombo (1995), “The Lexical Integrity Principle: Evidence from Bantu” (*NLLT* 13: 181–254) | **Retrieved and read** (Stanford PDF, 4.55 MB). Verified claims below are from that file. | Integrity; class prefixes; OM |
| Msaka & Biberauer (2017), “Some aspects of the grammar of deverbal nominalisation in Chichewa” (SAMWOP-6). Related: Msaka (2019) Stellenbosch dissertation *Nominal Classification in Bantu Revisited*; Msaka work on *ka-*/*na-* prefixes and deverbal nouns. Designated URL `mmll.cam.ac.uk/files/v16_msaka_biberauer.pdf` returned **404** in this session. | Designated; **PDF not retrieved**. Cited from publication records and related published arguments: class prefixes are not automatically nominalizers; *ka-*/*na-* need careful analysis. | Nominal caution |

Where a designated PDF could not be fully retrieved, that is marked. Major claims below are those that are **standard in the cited published literature**, not new empirical fieldwork.

### 1.2 Additional scholarly sources used

| Source | Relevance |
|--------|-----------|
| Bresnan & Mchombo (1987), “Topic, pronoun, and agreement in Chicheŵa.” *Language* 63. | SM vs OM; agreement vs incorporated pronoun |
| Hyman (2003), “Suffix ordering in Bantu: a morphocentric approach.” *Yearbook of Morphology 2002*. Chichewa CARP template. | Extension order: CAUS–APPL–REC–PASS |
| Hyman & Mchombo (1992), morphotactic constraints in the Chichewa verb stem. | Stem-internal constraints |
| Alsina & Mchombo (1990/1993), Chichewa applicatives. | Productive *-ir-/-er-* |
| Dubinsky & Simango (1996), “Passive and Stative in Chichewa.” *Language*. | *-idw-* passive vs *-ik-* stative |
| Mtenje (1986 and later), Chichewa phonology / vowel harmony. | Alternations (*-ir-/-er-*, *-idw-/-edw-*) |
| Watkins (1937), *A Grammar of Chichewa*. | Classical descriptive baseline (used cautiously) |
| Standard Bantu noun-class descriptions as applied to Chewa/Nyanja (classes 1/2, 3/4, 5/6, 7/8, 9/10, 12/13, 14, 15, 16–18 locatives) | Nominal prefixes |

### 1.3 Sources **not** used as authorities

Language-learning blogs, tourist phrasebooks, unsourced conjugation pages, machine-translation sites. Informal pedagogical summaries were **not** treated as evidence for boundaries.

---

## 2. Chichewa morphology overview

Chichewa (Chewa/Nyanja; Bantu N.31) is **agglutinative** and **head-marking**. Grammatical relations and TAM are largely encoded as **affixes on the verb**. Nouns belong to a **noun-class** system; class is typically marked by a **prefix** and controls agreement on verbs, adjectives, and associatives.

A surface **word** is a syntactic atom (Bresnan & Mchombo’s **Lexical Integrity**): syntax does not insert material inside the word. That does **not** mean every phoneme string inside the word is a morpheme. Integrity tells us *words are opaque to syntax*; it does **not** license unlimited internal splitting for a tokenizer benchmark.

**Verified from Bresnan & Mchombo (1995):**

- Lexical integrity (p. 181): words are built from **stems and affixes** by different principles than phrases; “syntactic ordering principles do not apply to morphemic structures”; “the internal structure of words is opaque to certain syntactic processes” (p. 182).
- The Chichewa **object marker** is **morphologically a verb-stem prefix** but **syntactically an object pronoun**, not mere grammatical agreement (p. 182, citing Bresnan & Mchombo 1987). Example (p. 190): *zi-ná-wá-lum-a* ‘SB10-PAST-OB2-bite-IND’ = ‘They bit them.’
- **Noun class markers** simultaneously determine agreement (inflectional) and can change semantic class (derivational) (pp. 183–184). The Bantuist tradition treats them as **morphologically bound prefixes** (contra Myers 1987’s purely phonological-word analysis).
- Implication for this benchmark: SM/OM/class prefixes are **real morphological pieces**. That supports splitting them. It does **not** support splitting syllables inside the stem. Lexical integrity argues against treating the verb as a **syntactic** string of words; it does **not** require a **fine** root+FV analysis from native-speaker annotators.

Useful layers (descriptive, not a full theory):

| Layer | Example intuition |
|-------|-------------------|
| **Root** | Minimal lexical core (often CVC / -CV-), e.g. *-pang-* ‘make’, *-mw-* ‘drink’ |
| **(Derived) stem** | Root + (lexicalized or productive) extensions + often the final vowel, e.g. *pangira*, *lonjeza*, *vutika* |
| **Inflected word** | Prefix field + stem, e.g. *ndidzamupangira* |

A computational benchmark should usually target **boundaries that a literate native speaker can justify with a grammatical function**, not reconstructed Proto-Bantu roots.

---

## 3. Verbal morphology

### 3.1 Canonical template

Following Mchombo’s description of the Chichewa verb (and the broader Bantu verb), a useful working template is:

```text
(NEG) – SM – (TAM / directional) – (OM) – ROOT – (EXT)* – FV – (POST)
```

| Slot | Typical exponents (orthographic, simplified) | Function | Boundary strength |
|------|-----------------------------------------------|----------|-------------------|
| NEG | *si-*, *sa-* (and related negative TAM complexes) | Negation | **Strong** when clearly NEG |
| SM | *ndi-, u-, a-, ti-, mu-, a-*; also class SMs *chi-, zi-, i-, li-, …* | Subject agreement | **Strong** |
| TAM | *-na-/-da-* past; *-dza-* future; *-ku-* present/progressive; *-ma-* habitual; *-ta-* anterior/perfective-like; *-ka-* sequential/itive (context-dependent) | Tense/aspect/mood | **Strong** when a known TAM exponent |
| OM | *-ndi-, -ku-, -mu-/-m-, -ti-, -wa-, -chi-, -zi-, …* | Object marker (often pronominal; Bresnan & Mchombo) | **Strong** |
| ROOT | lexical | Predicate core | Do not split further without evidence |
| EXT | *-its-/-ets-* CAUS; *-ir-/-er-* APPL; *-an-* REC; *-ik-/-ek-* STAT; *-idw-/-edw-* PASS; also reversive/separative *-ul-/-uk-* etc. | Valence / aspectual derivation | **Medium–strong** only if **productive** in that item |
| FV | *-a* default/indicative; *-e* subjunctive/negative-dependent | Mood / finite ending | **Medium**: real morph, but often fused in native intuition with the stem |
| POST | *-ni* pl. addressee; *-nso* ‘also/again’; *-be* ‘still’; locative *-ko/-po/-mo* | Enclitic / post-final | **Strong** when clearly enclitic |

Ordering of the main extensions in Chichewa defaults to **CARP** (Hyman 2003, instantiated on Chichewa):

```text
Root – CAUS (-its-) – APPL (-il-/-ir-) – REC (-an-) – PASS (-idw-)
```

Scope (Mirror Principle) can compete with this template; **double exponents** occur. For a native-speaker benchmark, **do not require annotators to linearize CARP**. If the whole derived stem is recognized, keep it.

### 3.2 Where boundaries are strong

- SM vs the rest of the verb.  
- NEG vs SM/TAM when *si-/sa-* is the negative.  
- Clearly segmentable TAM (*-dza-, -na-, -ku-, -ma-, -ta-*) vs OM/stem.  
- Clearly segmentable OM vs stem.  
- Productive post-finals (*-nso, -ni, -ko/po/mo*) vs stem.

These are **recurrent, class-sized, paradigmatic** pieces. Native speakers can usually replace them (*ndi-/ti-/a-*; *-na-/-dza-*).

### 3.3 Where analysis becomes uncertain

- Whether a medial *ku* is TAM, OM (2sg *ku*), infinitive residue, or locative class 17.  
- Complex TAM (*-nali-, -kana-, -kada-*) — treat as **one TAM chunk** unless the annotator can name each piece.  
- Whether *-ik-* is a living stative (Dubinsky & Simango: more lexical than passive) or frozen in the lexeme (*vutika*).  
- Final vowel vs stem: *nena* vs *nene* (subjunctive) — the FV is morphological, but forcing *nen+e* is often **too fine** for non-specialists.  
- Causative *-its-* vs lexical *…itsa* that is no longer compositional.

### 3.4 Passive vs stative (relevant to over-splitting)

Dubinsky & Simango (1996): **passive *-idw-*** and **stative *-ik-*** are not the same.

- Passive: agent can be expressed; more syntactic.  
- Stative: middle/potential-like; more lexical.

For the benchmark: split **passives** that the annotator can paraphrase (“is X-ed”) if the residue is a known verb. **Do not** strip *-ika/-eka* off every adjective-like verb.

---

## 4. Nominal morphology

### 4.1 Noun-class prefixes

Typical Chewa pairings (descriptive; allomorphy omitted):

| Class | Prefix (approx.) | Notes |
|------:|------------------|-------|
| 1 / 2 | *m(u)- / a-* | persons |
| 3 / 4 | *m(u)- / mi-* | trees, some inanimates |
| 5 / 6 | *(li-)/∅ / ma-* | many loans in 5; *ma-* also masses |
| 7 / 8 | *chi- / zi-* | things, languages, manners |
| 9 / 10 | *N- / N-* | often nasal; animals, abstracts |
| 12 / 13 | *ka- / ti-* | diminutives (but see Msaka on *ka-*) |
| 14 | *u-* | abstracts |
| 15 | *ku-* | infinitives / verbal nouns |
| 16–18 | *pa-, ku-, mu-/m’-* | locatives |

**Rule:** split a noun-class prefix only if (i) it is a **known class exponent**, and (ii) the residue is a **plausible stem** (attested or clearly related). Do **not** split every initial *chi-, ma-, ka-, u-* automatically (*chi* can be SM7 on a verb; *ka-* can be sequential TAM).

Msaka’s line of work (2017/2019/later): **class prefixes are not always nominalizers**; *ka-* and *na-* in some derived nouns are not “just class 12.” Operational consequence: if *ka-/na-* does not behave like a regular class prefix in agreement, **do not force a class-prefix split**.

### 4.2 Derived and deverbal nouns

Common patterns:

- Infinitive *ku-* + verb stem (class 15).  
- Instrument/result nominals in *-iro/-ero/-o* (e.g. related to *tsiriza* → *tsiriziro*).  
- Agentives / relatives with *wo-/o-*, *wa-*, *cho-*, etc. (*wolonjezedwa* ‘the promised one / who was promised’).

**Lexicalized nouns:** if speakers do not recover a living verb, keep **class + whole stem** or **WHOLE**.

### 4.3 Agreement

Adjectives and associatives take class agreement. Those prefixes are morphological. They are **out of scope** unless the token itself is the agreeing form.

---

## 5. Root vs stem vs inflected word

| Term | Operational test for annotators |
|------|----------------------------------|
| **Root** | Smallest recurring lexical core across a family (*-pang-*, *-mw-*, *-nen-*). Often needs a linguist. |
| **Derived stem** | What remains after peeling **only** clear inflectional prefixes (and optionally a clear enclitic). Should be pronouncible as a citation-like unit (*pangira*, *lonjeza*, *vutika*, *maliza*). |
| **Inflected word** | Full surface token. |

**Benchmark default:** preserve the **derived stem**.  
Force a **root** only when:

1. the extension is independently identifiable (*-its-, -ir-, -idw-, -an-*), **and**  
2. the residue is a known verb without that extension, **and**  
3. a native speaker can give a pair (e.g. *panga* / *pangira*).

If (1)–(3) fail, **stop at the stem**. Opaque *…itsa / …ula / …ika* stays inside the stem.

This follows lexical integrity *in spirit*: the stem is the domain of derivational morphology (Mchombo; Hyman’s verb stem); inflectional prefixes attach outside it.

---

## 6. Morphophonology (only what annotators must notice)

- **Vowel harmony:** applicative *-ir-/-er-*; passive *-idw-/-edw-* (and similar). Same morpheme, two spellings.  
- **Nasal + consonant:** class 9/10, OM *m(u)-*, locative *m’-* before some stems (*M’nthaŵi* < *mu- + nthaŵi*).  
- **FV overlay:** subjunctive/negative often *-e* instead of *-a* (*nene*, *lenge*, *yike*). Do **not** treat that *-e* as a random syllable.  
- **Glide/vowel:** *mw-a* ‘drink’ may surface as *mwe* before some suffixes.  
- **ŵ / w:** orthographic variation; **do not invent a morpheme boundary** at *ŵ*.

Annotators reconstruct **the written surface**, not an underlying morphophonemic string.

---

## 7. Comparison of Levels A / B / C

| Criterion | **A Coarse** (prefixes vs intact stem) | **B Medium** (inflection + *supported* derivation) | **C Fine** (root, each extension, FV, …) |
|-----------|----------------------------------------|-----------------------------------------------------|------------------------------------------|
| Linguistic defensibility | High for prefixes; **under**-describes OM/TAM/enclitics and living extensions | **Highest overall**: matches Mchombo’s prefix field + stem, plus only motivated EXT/POST | High *in theory*; many C-splits are **not** recoverable without training |
| Annotator reproducibility | High | **Good** if “supported” is operational | **Low** (self-review already showed 0.52 exact agreement under mixed granularity) |
| Over-segmentation risk | Low | Controlled | **High** (syllable = fake morpheme) |
| Native-speaker burden | Low | Moderate | High; needs a Bantu morphologist |
| Tokenizer evaluation | Weak: misses OM/TAM, which tokenizers often fracture | **Best**: tests whether tokenizers respect **functional** pieces | Noisy: rewards character-like tokenizers for the wrong reason |
| Morphophonology | Avoids most issues | Handle harmony as one exponent | Temptation to split *ir/er* as different morphs |
| Lexicalized forms | Safe | Safe if stem is kept | Unsafe (false etymology) |

---

## 8. Independent recommendation: **Level B (Medium)**

**Recommend Level B.**

**Justification (scholarly, not computational):**

1. Mchombo’s verb is a **prefix field + stem**, not a string of syllables.  
2. Bresnan & Mchombo: SM/OM are **morphological** (agreement / incorporated pronouns)—those boundaries are real and should be in a boundary benchmark.  
3. Extensions are **stem-internal** and only some are productive (Hyman CARP; Dubinsky & Simango on stative vs passive). A benchmark that always peels every *-ik-/-ul-/-its-* overclaims.  
4. A native speaker who is not a morphologist can apply: *“Can I replace this piece in a paradigm? Can I name its job?”*  
5. Level C systematically confuses **syllables** with **morphemes**. Level A throws away object markers and enclitics that are among the most regular morphemes in the language.

**Not chosen because it is coarser or finer than a tokenizer.** Chosen because it is the coarsest level that still encodes **all high-confidence grammatical morphology**, and the finest level that **non-specialists can reproduce**.

---

## 9. Anti-oversegmentation rules

A substring is **not** a morpheme because it is:

- a CV syllable (*vu, ti, ka, pa, ngi, le, nge, ne*);  
- pronounceable in isolation;  
- a possible Bantu-looking shape.

**Required evidence for an internal boundary**

| Evidence | Example of use |
|----------|----------------|
| Paradigmatic substitution | *ndi-/ti-/a-* in the same slot |
| Recurrent function | *-dza-* always future-like |
| Lexical pair | *panga* vs *pangira* (applicative) |
| Productive class | *chi-/zi-* on nouns of class 7/8 |
| Enclitic mobility | *-nso* ‘also’ after many hosts |

### Why these C-analyses fail (or need more evidence)

**`mo+vu+ti+ka`**  
*mo-* can be class-18 manner/locative (*mo-*). *vutika* is a known stem ‘be in difficulty’ (related to *vuta*; stative *-ik-* is likely **lexicalized**). *vu / ti / ka* have **no** independent grammatical status here.  
**Need for *vu|ti|ka*:** a paradigm where those pieces substitute. None is available to a non-specialist.  
**Level B:** `mo+vutika`.

**`chi+ta+mba+su+lire`**  
*chi-* may be class 7 or SM7. *tambasula* ‘stretch out’ is a lexical verb; *-ire* may be APPL+SBJV. *ta / mba / su / lire* are **syllables**.  
**Need:** pair *tambasula* / applicative, not syllable cuts.  
**Level B:** `chi+tambasulire` (or `chi+tambasulir+e` only if FV is being marked consistently **and** the annotator is trained—default is **not** to split FV).

**`Ndi+dza+mu+pa+ngi+ra`**  
`Ndi+dza+mu+` is excellent (SM+FUT+OM). `pa+ngi+ra` destroys *panga* + applicative *-ir-a*.  
**Need for *pa|ngi|ra*:** none.  
**Level B:** `Ndi+dza+mu+pangira`.

**`sa+na+wa+le+nge`**  
`sa+na+wa+` is excellent (NEG+PST+OM). *lenga* ‘count’ + FV *-e* → *lenge*. *le+nge* is syllabic.  
**Level B:** `sa+na+wa+lenge`.

**`ndi+sa+na+ne+ne`**  
`ndi+sa+na+` is excellent. *nena* ‘say’ + SBJV *-e* → *nene*. Splitting *ne+ne* is reduplication-looking but **not** justified as two morphemes here.  
**Level B:** `ndi+sa+na+nene`.

---

## 10. Annotation decision tree (operational)

Use in order. Stop at the first decisive leaf.

1. **Is the token Chichewa?**  
   - No / name / code / English → **WHOLE** or **EXCLUDE** (non-Chichewa).  
2. **Can you interpret any morphology with reasonable confidence?**  
   - No → **WHOLE** or **UNCERTAIN**.  
3. **List only productive grammatical prefixes you can name** (SM, NEG, TAM, OM, class, locative).  
   - Split those. If two functions are possible (*ku* TAM vs OM vs infinitive), pick one or mark **UNCERTAIN**.  
4. **What is the safest lexical stem?**  
   - The residue after step 3, if it is a recognizable word/stem. **Do not** carve the residue into syllables.  
5. **Are extensions independently supported?** (pair test: verb without the extension exists and meaning composition is clear)  
   - Yes → optional extra split (still Level B).  
   - No / frozen → **keep inside the stem**.  
6. **Is a candidate cut only a syllable / CV chunk?**  
   - Yes → **do not split**.  
7. **Could morphophonology hide a boundary?** (harmony, *m’*, FV *-e*)  
   - Adjust spelling of the **same** morpheme; do not add extra morphs.  
8. **If two analyses are both grammatical and one is finer without extra evidence**  
   - **Prefer the coarser one.**  
9. **WHOLE** when: unanalyzable lexeme, name, numeral, frozen form, or only syllabic cuts remain.  
10. **UNCERTAIN** when: you see a likely prefix but cannot name it, or two prefix parses remain.  
11. **EXCLUDE** when: not language data (OCR garbage, foreign dump, unusable mix) — not merely “hard morphology.”

**Granularity slogan for annotators:**  
*Split what you can conjugate or pluralize; do not split what you can only clap as syllables.*

---

## 11. Analysis of 13 difficult examples

All recommendations are **Level B**. Segmentations reconstruct the given surface (case as written). Functions are abbreviated.

### 11.1 Tikukudalitsani

**Recommended:** `Ti+ku+ku+dalitsa+ni`  
**Functions:** SM.1pl `Ti-` | TAM present/prog `ku-` | OM.2 `ku-` | stem *dalitsa* ‘bless’ | postfinal pl. addressee `-ni`.  
**Confidence:** HIGH on `Ti+ku+ku+…+ni`; MEDIUM on not splitting *dalits-* further (*dala* exists but *dalitsa* is the living verb).  
**Source/rule:** Mchombo verb template; OM *ku*; postfinal *-ni*.  
**Alternative:** `Ti+ku+ku+dalitsani` if `-ni` is treated as part of a plural-imperative stem (coarser).  
**Disagreement type:** granularity (whether `-ni` and the FV stay on the stem).  
**Note:** two *ku* in a row is **not** reduplication; they are different slots (TAM vs OM).

### 11.2 matsiriziro

**Recommended:** `ma+tsiriziro`  
**Functions:** class 6 `ma-` | deverbal noun stem *tsiriziro* (related to *tsiriza* ‘finish/complete’; *-iro* nominalizer likely **lexicalized**).  
**Confidence:** HIGH for `ma-`; MEDIUM for not peeling *-iro*.  
**Source/rule:** noun class 6; deverbal *-iro/-ero* (keep if not independently obvious).  
**Alternative:** `ma+tsiriz+iro` only with a clear pair *tsiriza* / *tsiriziro* **and** annotator training. Default: do not.  
**Disagreement type:** granularity (nominalizer vs frozen stem).

### 11.3 ndidzamwenso

**Recommended:** `ndi+dza+mwe+nso`  
**Functions:** SM.1sg | FUT `-dza-` | stem+FV of *mwa* ‘drink’ (surface *mwe*) | enclitic `-nso` ‘again/also’.  
**Confidence:** HIGH for `ndi+dza+` and `-nso`; MEDIUM for *mwe* vs *mwa* (morphophonology).  
**Source/rule:** Mchombo TAM *-dza-*; postfinal *-nso*.  
**Alternative:** `ndi+dza+mwenso` if the enclitic is not separated (coarser).  
**Disagreement type:** granularity (enclitic vs fused).

### 11.4 chitambasulire

**Recommended:** `chi+tambasulire`  
**Functions:** SM/class 7 `chi-` | stem *tambasulire* (from *tambasula* ‘stretch out’ + likely APPL/SBJV *-ire*).  
**Confidence:** MEDIUM (`chi-` function depends on clause; stem-internal *-ul-/-ire* not required).  
**Source/rule:** class/SM 7; keep derived verb stem.  
**Alternative:** `chi+tambasulir+e` (FV) — only in a linguist protocol.  
**Reject:** `chi+ta+mba+su+lire`.  
**Disagreement type:** oversegmentation / syllables vs morphology.

### 11.5 Analigawa

**Recommended:** `A+na+li+gawa`  
**Functions:** SM.3pl/honorific `A-` | past `-na-` | `-li-` (‘be’ / progressive-persistive auxiliary, common in narrative) | *gawa* ‘divide’.  
**Confidence:** HIGH.  
**Source/rule:** SM + TAM + *li* + verb stem (Mchombo-style prefix field).  
**Alternative:** `Anali+gawa` treats *nali* as one TAM chunk (also acceptable Level B).  
**Disagreement type:** granularity of TAM complex.

### 11.6 sanawalenge

**Recommended:** `sa+na+wa+lenge`  
**Functions:** NEG `sa-` | PST `-na-` | OM class 2 `-wa-` | *lenga* ‘count’ + SBJV/dep. FV `-e`.  
**Confidence:** HIGH.  
**Reject:** `…+le+nge`.  
**Disagreement type:** syllabic split of the stem.

### 11.7 wolonjezedwa — lexical family

**Family (independent):**

| Form | Sketch |
|------|--------|
| *lonjeza* | verb ‘promise / announce a promise’ |
| *lonjezo* | noun ‘promise’ |
| *lonjezedwa* | passive ‘be promised’ |
| *wolonjezedwa* | *wo-* + passive stem ‘who was promised / the promised (one)’ |

**Shared lexical material:** *lonjez-* (the **z** belongs to this lexical stem, not to the passive).  
**Derivation:** *-edw-* PASS (harmony) + FV *-a*; *wo-* relative/associative (class 1).  
**Recommended:** `wo+lonjezedwa`  
**Alternative (still Level B):** `wo+lonjez+edwa` if passive is explicitly taught as a split.  
**Reject:** `wo+lo+nje+ze+dwa` (syllables; *ze* is not a morpheme).  
**Confidence:** HIGH for `wo+`; HIGH that *z* is not PASS; MEDIUM whether to split *-edwa*.  
**Disagreement type:** granularity of a derived stem.

### 11.8 itamaliza

**Recommended:** `i+ta+maliza`  
**Functions:** SM class 9 `i-` | anterior/perfect *-ta-* | *maliza* ‘finish’.  
**Confidence:** HIGH.  
**Reject:** `i+ta+ma+liza`.  
**Alternative:** `ita+maliza` (SM+TAM as one chunk).  
**Disagreement type:** syllabic split of *maliza* vs chunking of *ita*.

### 11.9 movutika

**Recommended:** `mo+vutika`  
**Functions:** manner/locative *mo-* (cl. 18) | *vutika* ‘suffer / be in difficulty’ (stative, likely lexicalized).  
**Confidence:** HIGH for not splitting *vutika*; MEDIUM that *mo-* is specifically cl. 18 (could be frozen adverbial).  
**Reject:** `mo+vu+ti+ka`.  
**Disagreement type:** syllables vs locative + stem.

### 11.10 amavulala

**Recommended:** `a+ma+vulala`  
**Functions:** SM.3pl `a-` | HAB `-ma-` | *vulala* ‘be injured / get hurt’.  
**Confidence:** HIGH for `a+ma+`; MEDIUM that *vulala* is not *vula+la* (no pair offered here).  
**Reject:** `a+ma+vu+la+la`.  
**Alternative:** `ama+vulala` if SM+HAB are chunked.  
**Disagreement type:** stem-internal guess vs inflection + lexeme.

### 11.11 Ndidzamupangira

**Recommended:** `Ndi+dza+mu+pangira`  
**Functions:** SM.1sg | FUT | OM.3sg | *pangira* ‘make/arrange for’ (applicative of *panga*).  
**Confidence:** HIGH.  
**Alternative:** `Ndi+dza+mu+pang+ira` if applicative is always split (linguist protocol).  
**Reject:** `…+pa+ngi+ra`.  
**Disagreement type:** syllables inside a derived stem.

### 11.12 ndisananene

**Recommended:** `ndi+sa+na+nene`  
**Functions:** SM.1sg | NEG | PST | *nena* ‘say’ + SBJV *-e*.  
**Confidence:** HIGH.  
**Reject:** `…+ne+ne`.  
**Disagreement type:** FV/syllable vs stem+mood.

### 11.13 M’nthaŵi

**Recommended:** `M’+nthaŵi`  
**Functions:** locative *mu-* → *M’* | *nthaŵi* ‘time’.  
**Confidence:** HIGH.  
**Keep ŵ** as written.  
**Alternative:** WHOLE if treated as a lexicalized temporal.  
**Tags (if used):** locative_like, apparent_prefix, stem.  
**Disagreement type:** tags only if segmentation already matches; otherwise locative vs WHOLE.

---

## 12. Unresolved questions

1. How consistently should **final vowels** be segmented in a native-speaker protocol? (This review: **default no**.)  
2. Treatment of **complex TAM** (*nali, kana, kada*) as one or two morphs.  
3. Productivity threshold for **stative *-ik-*** vs frozen adjectives.  
4. Status of **relative *wo-/cho-/o-***: prefix vs independent “linker.”  
5. Full retrieval of **Msaka & Biberauer (2017)** PDF (URL 404 here) for *ka-/na-* operational tests.  
6. Dialect/orthography (*ŵ* vs *w*; *da* vs *na* past).

---

## 13. Limitations and confidence

- Designated Mchombo excerpt and Msaka PDF were **not fully retrieved** in-session; the verb/noun architecture used is the **standard published** description associated with those works, not a page-by-page extract.  
- No new fieldwork.  
- Thirteen items were analyzed **out of the supplied local contexts only**.  
- This is **not** a complete grammar.  
- **Overall confidence in Level B as the benchmark policy:** HIGH.  
- **Overall confidence in every individual item parse:** mixed (see HIGH/MEDIUM above).  
- A **trained Chichewa/Bantu morphologist** is preferable for stem-internal extensions, CARP interactions, and *ka-/na-* nominals.  
- A **native speaker** is essential for: is this a living verb? is *-nso* felt as ‘also’? is *mo-* adverbial?

---

## Concise summary

| Item | Statement |
|------|-----------|
| **Recommended granularity** | **Level B (Medium)** |
| **Strongest scholarly justification** | Mchombo’s prefix-field + stem; Bresnan & Mchombo lexical integrity + SM/OM as morphology; Hyman CARP / Dubinsky–Simango: extensions are real but not all equally syntactic; therefore split **inflection and supported derivation**, not syllables or speculative roots |
| **Rules that would change prior annotation habits** | (i) forbid CV/syllable cuts; (ii) keep derived stems (*pangira, vutika, maliza, lonjezedwa*); (iii) split SM/NEG/TAM/OM/enclitics when namable; (iv) prefer coarser when two parses are both grammatical; (v) *z* in *lonjez-* is lexical, not passive |
| **LOW-confidence items** | None strictly LOW; **MEDIUM:** *chitambasulire* (role of *chi-* / *-ire*), *matsiriziro* (*-iro*), *ndidzamwenso* (*mwe*), whether to peel passive *-edwa* |
| **Needs native-speaker judgment** | Living vs frozen extensions; *mo-* manner; *nali* TAM; names vs nouns |
| **Needs a Bantu linguist** | CARP / double extensions; *ka-/na-* nominals (Msaka); stative vs passive diagnostics |
| **Overall confidence** | **HIGH** for the Level B policy; **MEDIUM–HIGH** for the 13 item recommendations |

**End of independent review.**
