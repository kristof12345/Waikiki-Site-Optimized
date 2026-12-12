# Ténybeli és Kronológiai Ellentmondások Elemzése

Ez a dokumentum a távoli hivatalos weboldal (https://waikikigovernment.github.io/Website/) és a lokális kódbázis összehasonlító vizsgálata, valamint a belső szövegkörnyezeti adatok és a valós történelmi tények elemzése során feltárt ténybeli ellentmondásokat, kronológiai anakronizmusokat és számszaki eltéréseket foglalja össze.

---

## 1. Valós Történelmi Tényekkel és Kronológiával Való Ellentmondások

### 1.1. I. Erzsébet királynő és a római consul legyőzése [ÉVSZÁM MEGOLDVA]
* **Távoli oldal (`history.html`):** 1558-ban I. Erzsébet angol királynő seregei „legyőzték az utolsó római konzult és elfoglalták Nova Aureliát”.
* **Lokális oldal (`hu/history.html` és `en/history.html`):** Korábban 1625-re volt datálva; **1598-ra javítva** (I. Erzsébet 1558–1603 közötti uralkodásán belülre).
* **Ténybeli ellentmondás és megjegyzés:**
  1. **Megoldva:** Az évszám mindenhol 1598-ra lett módosítva (`hu/history.html`, `en/history.html`, `content/Overview.md`), amely I. Erzsébet életidejébe esik.
  2. *Fiktív történelem megjegyzés:* A Nyugatrómai Birodalom Kr. u. 476-ban bukott el, a római consuli cím Kr. u. 541-ben megszűnt; a 16. századi római konzul a fiktív alternatív történelmi keret része.

### 1.2. Augustus császár és Vaikikia provincia alapítása [MEGOLDVA]
* **Távoli oldal (`history.html`):** Augustus császár Kr. e. 5-ben (i.e. 5) alapította meg Vaikikia provinciát.
* **Lokális oldal (`hu/history.html` és `en/history.html`):** Korábban i. sz. 24 volt megadva (Augustus Kr. u. 14-ben meghalt); **i. sz. 12-re javítva** (`hu/history.html`, `en/history.html`, `content/Overview.md`), amikor Augustus még élt és uralkodott.

### 1.3. Caesarion mint Augustus „elődje” [MEGOLDVA]
* **Korábbi állapot (`history.html`):** A szöveg szerint Augustus császár a megalapított fővárost, Caesariont *„elődje után”* nevezte el.
* **Feloldás:** Javítva a `hu/history.html` és `en/history.html` fájlokban: *„örökbefogadó apja, Julius Caesar tiszteletére Caesarionnak nevezte el”* / *„naming the capital Caesarion in honor of his adoptive father, Julius Caesar”*.

### 1.4. Stuart Mária uralkodása (1603-1647) [MEGOLDVA]
* **Korábbi állapot:** *„Stuart Mária uralkodása alatt (1603-1647)”* (Stuart Mária skót királynőt 1587-ben kivégezték).
* **Feloldás:** **II. (Stuart) Mária** angol királynő tényleges uralkodási idejére (**1689-1694**) javítva a `hu/history.html`, `en/history.html` és `content/Overview.md` fájlokban, ami kronológiailag illeszkedik az 1598 utáni angol gyarmati korszakhoz.

### 1.5. IV. Vilmos brit király uralkodási ideje (1830-1897) [MEGOLDVA]
* **Korábbi állapot:** IV. Vilmos uralkodása 1830 és 1897 közé volt téve.
* **Feloldás:** Javítva a tényleges **1830-1837** időszakra a `hu/history.html`, `en/history.html` és `content/Overview.md` fájlokban.

### 1.6. I. Károly palotája 1734-ben, mint „középkori műemlék”
* **Távoli oldal (`history.html`):** Károly kormányzó 1734-ben fejezte be a palota építését, amely ma *„Waikiki leglátogatottabb középkori műemléke”*.
* **Ténybeli ellentmondás és hiba:**
  * 1734 a 18. század (újkor, barokk és felvilágosodás kora), semmiképpen sem a középkor (amely a történészek szerint 1492-ben ért véget). Emellett I. Károly angol királyt 1649-ben lefejezték.

---

## 2. A Távoli (Remote) és a Helyi (Lokális) Kódbázis Közötti Eltérések

### 2.1. Teljes népességszám és tartományi bontás
* **Távoli oldal (`index.html`, `state.html`):**
  * Össznépesség: **210 000 000 fő**
  * Waikiki tartomány: 13 000 000 fő
  * Amazónia tartomány: 92 000 000 fő
  * Brazília tartomány: 105 000 000 fő
* **Lokális oldal (`hu/society.html`, `en/society.html`, `index.html`):**
  * Össznépesség: **212 000 000 fő**
  * Waikiki tartomány: 13 500 000 fő
  * Amazónia tartomány: 92 300 000 fő
  * Brazília tartomány: 106 200 000 fő
* **Eltérés:** 2 millió fős különbség a teljes lakosságszámban és eltérő tartományi statisztikák.

### 2.2. Tartományok területi rangsora (Amazónia vs. Brazília)
* **Távoli oldal (`state.html`):**
  * Brazília tartomány: *„több mint 4,3 millió km²”*
  * Amazónia tartomány: *„közel 4,3 millió km²”*
  * Itt Brazília tartomány szerepel a legnagyobbként.
* **Lokális oldal (`society.html`):**
  * Amazónia tartomány: **4 305 000 km²** (a legnagyobb területű)
  * Brazília tartomány: **4 242 000 km²**
* **Eltérés:** A tartományok nagyságrendi sorrendje felcserélődött a két forrás között.

### 2.3. A 2025-ös kormány hadügyminiszterének személye
* **Távoli oldal (`ministers.html`):**
  * A 2025-ös kabinet tagjaként: **Morgan Clark** szerepel hadügyminiszterként.
* **Lokális oldal (`hu/government.html`, `en/government.html`):**
  * A 2025-ös kabinet tagjaként: **Mark Milley** tábornok szerepel hadügyminiszterként.

### 2.4. A legmagasabb felhőkarcoló neve és jellemzői
* **Távoli oldal (`sights.html`):**
  * Név: **Central Tower** (220 emelet, 65 felvonó).
* **Lokális oldal (`hu/sights.html`, `en/sights.html`):**
  * Név: **Sky City** (956 méter magas, 220 emelet, 6600 fúvókás zenélő szökőkút).

### 2.5. Megújuló energia aránya az energiamixben
* **Távoli oldal (`economy.html`):** Az energiaszükséglet **50%-át** biztosítják megújuló források, a maradék több mint 80%-át atomenergia adja.
* **Lokális oldal (`society.html`, `economy.html`):** Az energiamix **több mint 90%-át** megújuló (nap, szél) és fúziós reaktorok fedezik.

---

## 3. Belső Önellentmondások a Távoli Weboldalon (Remote Lore)

### 3.1. Chease Young és Jessica Walker esküvőjének dátuma és helyszíne
* **`senate.html`:** *„1993. június 5-én feleségül vette feleségét, Jessica Walkert Mavericksben.”*
* **`chease-and-jessica.html` és `royal-family.html`:** Az esküvőt **1993. június 21-én** tartották egy csendes-óceáni magánbirtokon.
* **Ellentmondás:** Eltérő dátum (június 5. vs. június 21.) és eltérő helyszín.

### 3.2. Kuba átvétele és Waikiki állam megalapítása
* **`senate.html`:** *„1999-ben, amikor Kuba csődbe ment, Chease megvásárolta a szigetet.”* (Kereskedelmi adásvétel csődhelyzetben).
* **`chease-and-jessica.html` és `history.html`:** Fidel Castro kubai elnök politikai tárgyalások és NATO-beavatkozási fenyegetés hatására 1999. március 10-én békésen lemondott és átadta a hatalmat Chease Youngnak.

### 3.3. Raimondo herceg személyes ENSZ BT vétójoga
* **`senate.html`:** *„Raimondo 2015 óta vétójoggal rendelkezik az ENSZ Biztonsági Tanácsában.”*
* **Valóság és lokális diplomáciai szövegek:** Az ENSZ Alapokmánya szerint vétójoggal kizárólag szuverén államok állandó ENSZ-képviselői bírnak (az öt állandó tagállam), nem pedig 19 éves magánszemélyek saját személyükben.

---

## 4. Belső Önellentmondások a Helyi (Lokális) Kódbázisban

### 4.1. Egy főre jutó GDP számítási ellentmondás (`society.html`) [MEGOLDVA]
* **`hu/society.html` 206. sor (Stat box):** Egy főre jutó GDP: **$196 415 USD** (2025-ös hivatalos kanonikus adat).
* **`hu/society.html` és `en/society.html` (Tartományi összehasonlító táblázat és panelek):**
  * Eredetileg a tartományi táblázatban a súlyozott átlag $187 821 USD volt (Waikiki: $219 489 | Amazónia: $193 722 | Brazília: $178 667).
  * **Feloldás:** A tartományi táblázat és a tartományi panelek adatai egységesítésre kerültek a hivatalos 2025-ös $196 415 USD országos értékhez (+4,57%-os arányos skálázással: Waikiki: **$229 532**, Amazónia: **$202 586**, Brazília: **$186 842**, Összesen: **$196 415**).

### 4.2. A Szuverén Vagyonalap méretének leírása [MEGOLDVA]
* **Hivatalos kanonikus adat (2025):**
  * Nemzeti valutában: **11,12 billió WUD**
  * Amerikai dollárban: **25,58 billió USD** (kerekítve: **$25,6 billió USD**)
  * GDP-arány: **61%** (a 41,8 billió USD / 18,19 billió WUD teljes GDP-hez viszonyítva; 1 WUD = 2,30 USD).
* **Lokális állapot:** A jelenlegi kódbázisban már teljes az összhang:
  * `hu/wealth-fund.html` és `en/wealth-fund.html`: **₩ 11,12T WUD** és **61% GDP-arány**.
  * `hu/economy.html` és `en/economy.html`: **25,58 billió dollár** és **61% GDP**.
  * `hu/society.html` és `en/society.html`: **$25,6 billió** / **$25.6 Trillion** (A legnagyobb szuverén vagyonalap).
  * `content/Economy.md` és `content/Overview.md`: **11,12 billió WUD (25,58 billió USD)**.
* **A korábbi eltérés forrása:** A korábbi feljegyzésben említett 2,1 / 2,4 / 2,8 billió értékek korábbi évekből (2007: 2,07T USD állami tartalék, 2009: 2,72T WUD tartalék, 2011: 2,42T USD királyi magánvagyon), illetve korai vázlatokból maradtak fenn; a jelenlegi kódbázisban már sehol sem szerepelnek.

---

## 5. Összegzés és Ajánlások

| Terület | Érintett oldalak | Megoldási javaslat |
| :--- | :--- | :--- |
| **I. Erzsébet római győzelme** | `history.html` | **Évszám megoldva**: 1625 helyett **1598** szerepel mindenhol (I. Erzsébet uralkodásán belül). |
| **Augustus császár Kr. u. 24** | `history.html` | **Megoldva**: i. sz. 24 helyett **i. sz. 12** szerepel mindenhol (Augustus életidejében). |
| **Caesarion „elődje”** | `history.html` | **Megoldva**: „örökbefogadó apja, Julius Caesar tiszteletére” megfogalmazásra javítva. |
| **Stuart Mária uralkodása** | `history.html` | **Megoldva**: **II. (Stuart) Mária (1689-1694)** szerepel 1603-1647 helyett. |
| **IV. Vilmos 1897-ig** | `history.html` | **Megoldva**: **1830-1837** időszakra javítva. |
| **GDP / fő eltérés** | `society.html` | **Megoldva**: A tartományi tábla és a panelek értékei egységesítve a 2025-ös $196 415 USD országos adathoz ($229 532 / $202 586 / $186 842). |
| **Szuverén Vagyonalap mérete** | `wealth-fund.html` / `economy.html` / `society.html` | **Megoldva**: A hivatalos adat 11,12 billió WUD (25,58 billió USD, ~25,6 billió USD), a GDP 61%-a. A régebbi vázlatokban szereplő 2,1 / 2,4 / 2,8 billió már nincs a kódbázisban. |
| **Chease és Jessica esküvője** | `senate.html` / `chease-and-jessica.html` | Az 1993. június 21-i dátum egységesítése minden lapon. |
