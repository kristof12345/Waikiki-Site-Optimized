# Detail Pages Metrics Report

> **Sovereign Nation of Waikiki** · Rendered Layout, Typography and Image Density Audit  
> **Viewport**: `2560 × 1440` (Desktop Ultra-wide, web fonts and all images fully loaded over local HTTP)  
> **Typography Baseline**: `.narrative-text` width `1800px`, font `Manrope` `18.24px`, line-height `35.57px` (`1.95×`)  
> **Scope**: 8 `*-detailed.html` pages (**6 populated** narrative pages + **2 English `<!-- TODO -->` placeholders**)

---

## 1. Executive Summary (Cross-Page Aggregates)

### Across Populated Detail Pages (6 pages)

| Metric | Total | Min | Max | Average | Median |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Page Height (`2560px` wide)** | 599,886 px | 69,643 px | 150,228 px | 99,981 px | 94,986 px |
| **Narrative Paragraphs (`.narrative-text`)** | 758 | 105 | 171 | 126.33 | 121.0 |
| **Paragraph Length (Lines at `2560px`)** | 3,979 lines | 3 | 9 | 5.25 | 5.0 |
| **Paragraph Length (Words)** | 103,398 words | 53 | 291 | 136.4 | 134.0 |
| **Linked Images per Page (All `<main>` `images/*`)** | 1,586 | 132 | 390 | 264.33 | 270.0 |
| **Linked Images per Page (Narrative Galleries)** | 1,574 | 130 | 388 | 262.33 | 268.0 |
| **Linked Images per Non-Empty Gallery** | 1,574 (661 galleries) | 1 | 6 | 2.38 | 2.0 |
| **Linked Images per Narrative Section** | 1,574 (602 sections) | 0 | 6 | 2.61 | 2.0 |

> **Note on All 8 Detail Pages (including 2 EN `<!-- TODO -->` placeholders)**:  
> Including `en/chease-and-jessica-detailed.html` and `en/jennifer-and-tyler-detailed.html` (`3,354 px` height, `0` narrative paragraphs, `2` shell images each — hero + next-chapter card): Page Height Min = `3,354 px`, Max = `150,228 px`, Avg = `75,824 px`; Linked Images (`<main>`) Min = `2`, Max = `390`, Avg = `198.75` (Gallery Images Min = `0`, Max = `388`, Avg = `196.75`).

---

## 2. Per-Page Metrics Breakdown

| Page | Status | Page Height (`2560px`) | Sections | Paragraphs | Lines (Min / Max / Avg) | Avg Words / Para | Linked Images (`<main>` / Gallery) | Images / Gallery (Min / Max / Avg) | Images / Section (Min / Max / Avg) |
| :--- | :--- | ---: | ---: | ---: | :---: | ---: | :---: | :---: | :---: |
| [en/angelina-and-taylor-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/en/angelina-and-taylor-detailed.html) | Populated | 91,788 px | 88 | 116 | 3 / 8 / 5.73 | 168.7 | 251 / 249 | 1 / 5 / 2.44 | 1 / 6 / 2.83 |
| [hu/angelina-and-taylor-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/hu/angelina-and-taylor-detailed.html) | Populated | 98,255 px | 96 | 124 | 3 / 8 / 5.51 | 135.9 | 267 / 265 | 1 / 5 / 2.41 | 1 / 6 / 2.76 |
| [en/chease-and-jessica-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/en/chease-and-jessica-detailed.html) | `TODO` placeholder | 3,354 px | 0 | 0 | — | — | 2 / 0 | — | — |
| [hu/chease-and-jessica-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/hu/chease-and-jessica-detailed.html) | Populated | 150,228 px | 161 | 171 | 3 / 9 / 5.03 | 120.9 | 390 / 388 | 1 / 6 / 2.27 | 1 / 6 / 2.41 |
| [en/jennifer-and-tyler-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/en/jennifer-and-tyler-detailed.html) | `TODO` placeholder | 3,354 px | 0 | 0 | — | — | 2 / 0 | — | — |
| [hu/jennifer-and-tyler-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/hu/jennifer-and-tyler-detailed.html) | Populated | 69,643 px | 71 | 105 | 3 / 5 / 3.69 | 90.8 | 132 / 130 | 1 / 3 / 1.91 | 0 / 4 / 1.83 |
| [en/raimondo-and-selena-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/en/raimondo-and-selena-detailed.html) | Populated | 94,986 px | 93 | 121 | 3 / 9 / 5.72 | 165.0 | 273 / 271 | 2 / 6 / 2.58 | 2 / 6 / 2.91 |
| [hu/raimondo-and-selena-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/hu/raimondo-and-selena-detailed.html) | Populated | 94,986 px | 93 | 121 | 3 / 9 / 5.72 | 138.8 | 273 / 271 | 2 / 6 / 2.58 | 2 / 6 / 2.91 |

*`<main>` linked images include the 1 hero image + 1 next-chapter card image + all narrative gallery images. Every linked image on each detail page is unique within its page (0 duplicate gallery images).*

---

## 3. Linked Image Quality and Variant Breakdown (Narrative Galleries)

| Page | Gallery Images | Galleries (Non-Empty / Empty) | `-U` (Pro Upscaled) | `-X` (Upscaled) | Plain (Base `.jpg`) | Images / Paragraph Avg |
| :--- | ---: | :---: | ---: | ---: | ---: | ---: |
| [en/angelina-and-taylor-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/en/angelina-and-taylor-detailed.html) | 249 | 102 / 0 | 49 | 30 | 170 | 2.15 |
| [hu/angelina-and-taylor-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/hu/angelina-and-taylor-detailed.html) | 265 | 110 / 0 | 50 | 40 | 175 | 2.14 |
| [hu/chease-and-jessica-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/hu/chease-and-jessica-detailed.html) | 388 | 171 / 0 | 3 | 267 | 118 | 2.27 |
| [hu/jennifer-and-tyler-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/hu/jennifer-and-tyler-detailed.html) | 130 | 68 / 3 | 0 | 68 | 62 | 1.24 |
| [en/raimondo-and-selena-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/en/raimondo-and-selena-detailed.html) | 271 | 105 / 0 | 198 | 49 | 24 | 2.24 |
| [hu/raimondo-and-selena-detailed.html](file:///Volumes/Samsung%20X5%20SSD/Projektek/Site/hu/raimondo-and-selena-detailed.html) | 271 | 105 / 0 | 198 | 49 | 24 | 2.24 |

---

## 4. Paragraph Line-Count Distribution (`2560px` Wide)

| Page | 3 lines | 4 lines | 5 lines | 6 lines | 7 lines | 8 lines | 9 lines | Total |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `en/angelina-and-taylor-detailed.html` | 7 | 18 | 22 | 31 | 28 | 10 | 0 | **116** |
| `hu/angelina-and-taylor-detailed.html` | 23 | 8 | 23 | 35 | 23 | 12 | 0 | **124** |
| `hu/chease-and-jessica-detailed.html` | 37 | 37 | 32 | 26 | 28 | 10 | 1 | **171** |
| `hu/jennifer-and-tyler-detailed.html` | 34 | 70 | 1 | 0 | 0 | 0 | 0 | **105** |
| `en/raimondo-and-selena-detailed.html` | 3 | 12 | 44 | 34 | 16 | 9 | 3 | **121** |
| `hu/raimondo-and-selena-detailed.html` | 3 | 11 | 47 | 32 | 16 | 8 | 4 | **121** |
| **All Populated Pages** | **107** | **156** | **169** | **158** | **111** | **49** | **8** | **758** |

---

## 5. Shortest and Longest Paragraphs per Page (`2560px` Wide)

| Page | Shortest Paragraph | Longest Paragraph |
| :--- | :--- | :--- |
| `en/angelina-and-taylor-detailed.html` | **3 lines** (86 words) — *Reviewing investments under the Green Bond Programme* | **8 lines** (264 words) — *Angelina and Taylor's Community and Cultural Programs* |
| `hu/angelina-and-taylor-detailed.html` | **3 lines** (56 words) — *Állami szakvizsga a napelemszerelő tanműhelyben* | **8 lines** (211 words) — *Angelina és Taylor közösségi és kulturális programjai* |
| `hu/chease-and-jessica-detailed.html` | **3 lines** (53 words) — *Két szigetország nagykövetének fogadása* | **9 lines** (225 words) — *Óceáni Partnerségi Charta* |
| `hu/jennifer-and-tyler-detailed.html` | **3 lines** (62 words) — *Mobil kormányablak indul a külső szigeteken* | **5 lines** (116 words) — *Ösztöndíj táncosoknak és fiatal alkotóknak* |
| `en/raimondo-and-selena-detailed.html` | **3 lines** (87 words) — *University studies* | **9 lines** (291 words) — *Raimondo and Bailey's life on the ocean liner* |
| `hu/raimondo-and-selena-detailed.html` | **3 lines** (75 words) — *Selena Gomez családja* | **9 lines** (238 words) — *Raimondo és Selena esküvője* |

---

## 6. Notable Parity and Structural Observations

1. **English `<!-- TODO -->` Placeholders**: `en/chease-and-jessica-detailed.html` and `en/jennifer-and-tyler-detailed.html` currently contain only `<!-- TODO -->` inside `.narrative-content`, while their Hungarian counterparts contain `171` paragraphs (`388` gallery images, `150,228 px`) and `105` paragraphs (`130` gallery images, `69,643 px`) respectively.
2. **Raimondo and Selena Exact Parity**: `en/raimondo-and-selena-detailed.html` and `hu/raimondo-and-selena-detailed.html` match across every structural dimension (`94,986 px` height, `93` sections, `121` paragraphs, `271` gallery images, `3–9` lines, `5.72` avg lines).
3. **Angelina and Taylor EN vs HU Delta**: `hu/angelina-and-taylor-detailed.html` currently has `8` more sections (`96` vs `88`), `8` more paragraphs (`124` vs `116`), and `16` more gallery images (`265` vs `249`, `+6,467 px` taller) than `en/angelina-and-taylor-detailed.html`.
4. **Jennifer and Tyler Compact Paragraph Style and Missing Galleries**: `hu/jennifer-and-tyler-detailed.html` has the most uniform and concise paragraphs (`3–5` lines, avg `3.69` lines, `90.8` words/para), but also has **3 empty `<div class="image-gallery"></div>` wrappers** (lines `409`, `502`, `517`) and **16 narrative sections with 0 images**.
