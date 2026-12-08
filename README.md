# Dag 12 – Försäljningsdashboard med BigQuery, Python och Streamlit

I dag börjar vi med en introduktion till Google BigQuery och fortsätter med en **helt guidad programmeringslabb**. Du ska bygga en dashboard som visar hur en webbshop kan analysera sin försäljningshistorik.

**Följ stegen i ordning.** All kod du behöver skriva visas i instruktionerna, och vi förklarar vad den gör och varför den behövs. Du ska alltså inte behöva lista ut ny pandas- eller Streamlit-syntax själv.

## Vad ska du förstå efter lektionen?

- **BigQuery och MySQL:** Vad BigQuery används till och varför analys av historiska data skiljer sig från att registrera beställningar i en operativ databas.
- **SQL och sammanställning:** Hur `COUNT`, `SUM` och `GROUP BY` kan omvandla många transaktioner till ett mindre antal resultatrader.
- **Dataflödet:** Hur Python läser data, pandas ordnar och bearbetar dem, och Streamlit visar resultatet i webbläsaren.
- **Helheten:** Hur samma dashboard kan använda redan sammanställd lokal data eller hämta motsvarande resultat från en molntjänst.

> **Det du inte behöver memorera**
>
> Du behöver inte lära dig pandas-, Streamlit- eller Google Cloud-klientens syntax utantill. De används som verktyg för att förstå flödet från datakälla till visualisering. Du ska däremot kunna förklara vad delarna gör och varför vi använder dem.

**Steg 0–5 är grundlabben** och genomförs med lokal JSON, utan Google-konto. **Steg 6 är helt frivilligt** och kräver behörighet till lärarens BigQuery-dataset. I steg 7 repeterar du vad du lärt dig och fortsätter sedan med ditt individuella projekt. Labben har ingen separat inlämning. Projektuppgiftens eget dokument styr rapportkraven.

| Steg | Vad du gör | Fil |
| --- | --- | --- |
| 0 | Skapa en egen kopia, installera paket och starta appen | `README.md`, [app.py](app.py) |
| 1 | Förstå vad försäljningsdatan innehåller | [sales_summary.json](data/sales_summary.json), [sales_summary.sql](sales_summary.sql) |
| 2 | Läs JSON och skapa en pandas-DataFrame | [data_source.py](data_source.py) |
| 3 | Beräkna transaktioner, enheter och omsättning | [analytics.py](analytics.py) |
| 4 | Bygg nyckeltal, diagram och tabell | [app.py](app.py) |
| 5 | Kontrollera den färdiga dashboarden | [app.py](app.py) |
| 6, frivilligt | Hämta samma analysresultat från BigQuery | [data_source.py](data_source.py), `.env` |
| 7 | Repetera och fortsätt med projektet | Inga nya filer |

---

## 0. Kom igång

### Vad ska vi göra och varför?

Du ska skapa ett eget repository från lärarens GitHub-template, installera de Pythonpaket labben behöver och öppna Streamlit-appen i webbläsaren.

En **virtuell miljö** (`.venv`) håller labbens paket separerade från dina andra Pythonprojekt. En lokal **`.env`-fil** innehåller inställningar, till exempel vilken datakälla appen ska använda. Git ignorerar din `.env`-fil; den ska inte publiceras.

### 0A. Skapa och öppna ditt repository

1. Öppna länken till GitHub-mallen i Omniway.
2. Klicka på **Use this template → Create a new repository**. Skapa ett eget repository, gärna privat.
3. Öppna ditt nya repository, klicka på **Code** och kopiera klonlänken.
4. Öppna din terminal. Kör `git clone` följt av **din egen** klonlänk (inte lärarens mallänk).
5. Öppna den klonade mappen i VS Code och öppna en terminal **i mappen där `requirements.txt` ligger**.

Exempel på hur kloningen ser ut (ersätt adressen med din riktiga klonlänk):

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

Använd Python **3.11 eller senare**.

### 0B. Skapa miljön och installera paketen

Välj **det alternativ som motsvarar din dator och terminal**. Kör kommandona uppifrån och ned och låt varje kommando bli färdigt innan du går vidare.

**Windows – Git Bash**

```bash
python --version
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

**Windows – PowerShell**

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Om PowerShell blockerar aktivering kan du fortsätta utan att aktivera miljön. Använd `.\.venv\Scripts\python.exe` i stället för `python` i alla följande Pythonkommandon. Installera då till exempel med:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS – Terminal (zsh/bash)**

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

**Vad betyder kommandona?**

| Kommando | Varför kör vi det? |
| --- | --- |
| `python --version` / `python3 --version` | Kontrollerar att Python är installerat. |
| `python -m venv .venv` | Skapar en isolerad miljö för labbens paket. |
| `source .../activate` / `Activate.ps1` | Aktiverar miljön i terminalen. |
| `python -m pip install -r requirements.txt` | Installerar pandas, Streamlit, BigQuery-klienten, pytest med mera från projektets beroendefil. |
| `cp ...` / `Copy-Item ...` | Skapar din privata `.env` från exempelfilen. |

I VS Code kan du vid behov välja rätt miljö via **Python: Select Interpreter** och peka på `.venv`.

Öppna `.env` och kontrollera att följande står där:

```dotenv
DATA_SOURCE=local
```

Det betyder att vi börjar med data från en lokal fil. **Du behöver inte konfigurera Google Cloud nu.**

### 0C. Starta appen

Kör i samma terminal (med miljön aktiverad):

```bash
python -m streamlit run app.py
```

Öppna [http://localhost:8501](http://localhost:8501) om webbläsaren inte startas automatiskt.

Du ska se **Försäljningsdashboard**, **Datakälla: Lokal JSON** och ett meddelande om att steg 2 ännu inte är färdigt. **Detta är förväntat.** Startkoden innehåller avsiktligt platshållare som du kommer att ersätta.

Kommandot betyder: `python` startar Python, `-m streamlit` kör paketet Streamlit som en Pythonmodul och `run app.py` anger vilken fil som innehåller webbappen. Streamlit startar då en lokal webbserver som du öppnar i webbläsaren.

Starta en **andra terminal** i samma projektmapp och aktivera samma `.venv` om du vill köra tester medan appen är igång. Du kan också stoppa servern med **Ctrl+C** och använda samma terminal.

```bash
python -m pytest
```

Förväntat resultat från start:

```text
3 passed, 3 skipped
```

`passed` betyder att testet lyckades. `skipped` betyder att ett test väntar på att du ska implementera ett kommande steg. Vi använder testerna som kontrollpunkter, inte som en extra koduppgift.

**Koppling till helheten:** Appen är startad. I nästa steg undersöker vi datan innan vi låter Python läsa in den.

---

## 1. Förstå datakällan – inga kodändringar

### Vad ska vi göra och varför?

Vi vill förstå **vilken data** som ligger bakom den färdiga dashboarden.

Föreställ dig en webshop: **MySQL** kan registrera nya beställningar och uppdatera deras status (operativt arbete). **BigQuery** kan analysera en kopia av försäljningshistoriken för att hitta trender och ge beslutsunderlag.

I vårt undervisningsexempel finns **480 syntetiska försäljningstransaktioner från 2025**. En SQL-fråga har redan grupperat dem efter **månad och produktkategori**. Resultatet är **36 rader**: 12 månader × 3 kategorier. Den lokala JSON-filen är en sparad kopia av samma sammanställda resultat.

### Undersök vilka fält som finns

Öppna [data/sales_summary.json](data/sales_summary.json) i VS Code. Det är en JSON-lista. Varje objekt har följande fält:

| Field | Betydelse |
| --- | --- |
| `month` | Månad, till exempel `2025-01` |
| `category` | Produktkategori |
| `sale_count` | Antal transaktioner i den gruppen |
| `units_sold` | Totalt antal sålda enheter i gruppen |
| `revenue` | Gruppens totala omsättning i SEK |

I BigQuery kommer grupperingen från en större källtabell, `sales`, med ett `row` per transaktion. Där finns bland annat `sale_id`, `sale_date`, `category`, `product_name`, `quantity`, `unit_price` och `total_sales`.

SQL-frågan i [sales_summary.sql](sales_summary.sql) använder:

- `GROUP BY month, category` för att skapa en grupp per månad och kategori.
- `COUNT(*)` för att räkna transaktionerna inom varje grupp.
- `SUM(quantity)` för att summera antal sålda enheter.
- `SUM(total_sales)` för att summera omsättningen.

**Du behöver inte skriva BigQuery-frågan.** Du ska förstå vad den gör och känna igen de grundläggande SQL-begreppen.

### Kontrollera resultatet

Leta upp objektet för `2025-01` och `Accessories`. Det ska visa:

- **20** transaktioner (`sale_count`).
- **48** sålda enheter (`units_sold`).
- **26 852 SEK** i omsättning (`revenue`).

Januari har totalt **tre** kategorirader och **87 800 SEK** i omsättning. Det innebär att en diagramstapel för januari måste summera tre JSON-rader.

### Så hänger datakällorna ihop

```text
Grundlabben:   Lokal JSON (36 grupprader) ──→ Python ──→ pandas ──→ Streamlit ──→ Webbläsare

Molnvarianten: BigQuery (SQL ger 36 rader) ──→ Python ──→ pandas ──→ Streamlit ──→ Webbläsare
```

<details>
<summary>Fördjupning: Varför summerar både SQL och pandas?</summary>

BigQuery använder SQL för att sammanfatta 480 transaktioner till 36 rader (per månad **och** kategori). Dashboardens månadsdiagram behöver sedan **en stapel per månad**, alltså tolv värden. pandas lägger därför ihop de tre kategoriraderna för varje månad. Kategoridiagrammet summerar i stället över månaderna för varje kategori. Streamlit visar resultatet.

</details>

**Koppling till helheten:** Vi har nu förstått vad som ska läsas in. Nästa steg gör JSON-objekten till en `DataFrame` som Python kan bearbeta.

---

## 2. Läs JSON-data och skapa en DataFrame

### Vad ska vi göra?

Läsa de **36 JSON-raderna** och omvandla dem till en tabell i pandas, en så kallad `DataFrame`.

### Varför gör vi detta?

JSON är ett textformat för att lagra och överföra data. Den färdiga funktionen `read_local_records(path)` läser JSON-filen och ger oss en Pythonlista med `dictionaries`. Varje `dictionary` representerar en rad med namngivna värden, exempelvis `month` och `revenue`.

En `DataFrame` är pandas tabellstruktur: den har `rows` och `columns`, ungefär som ett SQL-resultat. Den gör det lätt att kontrollera, gruppera och summera datan. I filen finns pandas redan importerat som `pd`.

Vi ska implementera **två funktioner** i [data_source.py](data_source.py):

1. `to_sales_frame(records)` – kontrollerar raderna och bygger tabellen.
2. `load_local(path)` – läser JSON-filen och skickar vidare innehållet till den första funktionen.

### 2A. Implementera `to_sales_frame(records)`

**Öppna rätt plats:** Öppna `data_source.py` och sök efter `def to_sales_frame(`. Ersätt **hela den funktionen**, inklusive `raise LabStep(...)`, med följande kod. Låt övriga funktioner och importer vara kvar.

```python
def to_sales_frame(records: list[dict]) -> pd.DataFrame:
    validate_sales_rows(records)

    frame = pd.DataFrame.from_records(
        records,
        columns=COLUMNS,
    )

    return normalize_sales_types(frame)
```

**Förstå koden:**

| Kod | Vad händer och varför? |
| --- | --- |
| `records` | Är listan med dictionaries som funktionen får från datakällan. |
| `validate_sales_rows(records)` | Kontrollerar att listan inte är tom och att varje rad har alla förväntade fält. Ett saknat fält ger ett begripligt fel med radnummer. |
| `pd.DataFrame.from_records(...)` | Skapar en tabell där varje dictionary blir en rad. |
| `columns=COLUMNS` | Väljer kolumnerna i rätt ordning. `COLUMNS` finns redan i filen och innehåller `month`, `category`, `sale_count`, `units_sold` och `revenue`. |
| `normalize_sales_types(frame)` | Kontrollerar månad, kategori och numeriska värden samt gör sifferkolumnerna användbara för beräkningar. |
| `return ...` | Skickar tillbaka den kontrollerade DataFrame-tabellen till den kod som anropade funktionen. |

**Varför validerar vi först?** Om något JSON-objekt saknar ett förväntat fält vill vi få ett tydligt fel direkt, i stället för att bära med oss ofullständiga rader till diagrammen.

### 2B. Implementera `load_local(path)`

**Öppna rätt plats:** I samma fil, hitta `def load_local(` och ersätt **hela den funktionen**, inklusive dess `raise LabStep(...)`, med:

```python
def load_local(path: Path = LOCAL_DATA) -> pd.DataFrame:
    records = read_local_records(path)
    return to_sales_frame(records)
```

**Förstå koden:**

- `path` är sökvägen till datafilen. Standardvärdet `LOCAL_DATA` pekar redan på `data/sales_summary.json`.
- `read_local_records(path)` läser filen och gör om JSON-innehållet till en lista med dictionaries.
- `records = ...` sparar listan i variabeln `records`.
- `to_sales_frame(records)` anropar funktionen du just skrev och gör listan till en kontrollerad DataFrame.
- `return` lämnar den färdiga tabellen vidare till applikationen.

**Funktionerna samarbetar:** `load_local()` sköter filinläsningen medan `to_sales_frame()` ansvarar för att datan får rätt form.

### Kontrollera resultatet

Spara `data_source.py`. Kör sedan:

```bash
python -m pytest
```

Förväntat resultat:

```text
5 passed, 1 skipped
```

De nya testerna kontrollerar bland annat att JSON-raderna valideras och att funktionen returnerar rätt kolumner. Det sista testet hoppas över eftersom vi inte har implementerat nyckeltalen ännu.

Vill du **se tabellen** i terminalen, kör:

```bash
python -c "from data_source import load_local; print(load_local().head().to_string(index=False))"
```

Nu visas de fem första raderna med kolumnerna `month`, `category`, `sale_count`, `units_sold` och `revenue`. Första raden ska visa januari, `Accessories`, 20 transaktioner, 48 enheter och 26 852 SEK.

Om något inte fungerar: kontrollera att du ersatte **båda** funktionerna, att deras namn är oförändrade och att `return` har fyra mellanslags indrag inne i respektive funktion.

**Koppling till helheten:** **JSON → Pythonlista → pandas-DataFrame.** Vi har data i tabellform. Nu ska vi använda den för att beräkna tre nyckeltal.

---

## 3. Beräkna nyckeltalen

### Vad ska vi göra och varför?

Vi ska räkna fram de tre totalsummor som ska visas högst upp i dashboarden:

- Antal transaktioner.
- Antal sålda enheter.
- Total omsättning.

**Viktigt:** DataFrame-tabellen har **36 rader**, men varje rad representerar redan en grupp av transaktioner. Därför skulle `len(frame)` ge **36**, inte **480**. Vi måste summera kolumnen `sale_count` för att få det totala antalet transaktioner.

### Öppna rätt fil och funktion

Öppna [analytics.py](analytics.py). Sök efter `def sales_metrics(`. Ersätt **hela funktionen**, inklusive dess `raise LabStep(...)`, med:

```python
def sales_metrics(frame: pd.DataFrame) -> dict[str, int | float]:
    return {
        "sale_count": int(frame["sale_count"].sum()),
        "units_sold": int(frame["units_sold"].sum()),
        "revenue": float(frame["revenue"].sum()),
    }
```

Låt filens importer vara kvar.

### Förstå koden

| Kod | Förklaring |
| --- | --- |
| `frame["sale_count"]` | Väljer kolumnen med antal transaktioner per grupp. |
| `.sum()` | Summerar samtliga värden i den valda kolumnen. |
| `int(...)` | Omvandlar antalet transaktioner respektive enheter till heltal. |
| `frame["units_sold"].sum()` | Lägger ihop antalet sålda enheter över alla grupper. |
| `frame["revenue"].sum()` | Lägger ihop omsättningen från alla grupper. |
| `float(...)` | Gör totalsumman till ett numeriskt värde som kan innehålla decimaler. |
| `return { ... }` | Returnerar en dictionary med tre namngivna värden som dashboarden kan läsa. |

Nycklarna `sale_count`, `units_sold` och `revenue` måste stavas exakt så här eftersom `app.py` läser dessa namn.

### Kontrollera resultatet

Spara filen och kör:

```bash
python -m pytest
```

Förväntat resultat:

```text
6 passed
```

Testerna förväntar sig **480 transaktioner**, **1 200 sålda enheter** och **1 048 800 SEK**. Nu är datainläsning och beräkningar klara. Appen kommer fortfarande att visa ett informationsmeddelande tills vi bygger visualiseringarna i steg 4.

**Koppling till helheten:** pandas har läst datan och räknat fram totalsummorna. Nu ska Streamlit visa dessa värden i webbläsaren.

---

## 4. Bygg dashboarden i Streamlit

### Vad ska vi göra och varför?

Vi ska bygga **tre nyckeltal, två diagram och en tabell**. Streamlit skapar webbkomponenter från Pythonkod. Det betyder att vi kan visa datan i webbläsaren utan att först bygga ett eget gränssnitt med HTML, CSS och JavaScript.

pandas gör beräkningarna; Streamlit visar dem.

### Öppna rätt fil

Öppna [app.py](app.py). Här finns två viktiga funktioner:

- `main()` är redan färdig och sköter inställningar, datainläsning och anropen till de andra funktionerna.
- `show_dashboard(frame, totals)` är den funktion **du ska bygga**. Den får `frame` (tabellen från steg 2) och `totals` (dictionaryn från steg 3) från `main()`.

I `show_dashboard()` finns TODO-kommentarer och ett tillfälligt `st.info(...)`. **Ersätt bara `st.info(...)` när du börjar steg 4B.** Behåll funktionsrubriken och gärna TODO-kommentarerna.

**Viktigt om indrag:** Kodblocken i 4B–4E visas med fyra mellanslag i början eftersom de ska ligga **inne i** `show_dashboard()`. Raderna inne i ett `with`-block har ytterligare fyra mellanslag. Kopiera inte in samma kod flera gånger; varje del fortsätter där den föregående slutade.

### 4A. Läs den befintliga rubriken i `main()`

Hitta de här raderna i `main()` – de finns redan och ska **inte** skrivas om:

```python
st.title("Försäljningsdashboard")
st.caption("Webbshoppens försäljning per månad och produktkategori.")
```

**Förstå koden:** `st.title()` visar sidans rubrik. `st.caption()` visar en kort beskrivning under rubriken. Längre ned i `main()` visas också datakällan som **Datakälla: Lokal JSON**. Dessa texter visas redan innan vi har byggt resten av dashboarden.

### 4B. Visa de tre nyckeltalen

**Vad ska vi göra?** Placera totalsummorna bredvid varandra överst på sidan.

**Var ska koden ligga?** I `show_dashboard(frame, totals)`: ersätt raden med `st.info(...)` med **hela** blocket nedan. Lämna kvar den befintliga funktionsrubriken.

```python
    transactions, units, revenue = st.columns(3)
    transactions.metric("Transaktioner", whole_number(totals["sale_count"]))
    units.metric("Sålda enheter", whole_number(totals["units_sold"]))
    revenue.metric("Omsättning", sek(totals["revenue"]))
```

**Förstå koden:**

- `st.columns(3)` skapar tre kolumner och returnerar dem till variablerna `transactions`, `units` och `revenue`.
- `.metric("Rubrik", värde)` visar ett nyckeltal med en rubrik och ett värde i rätt kolumn.
- `totals["sale_count"]`, `totals["units_sold"]` och `totals["revenue"]` hämtar de värden du beräknade i steg 3.
- `whole_number(...)` gör stora heltal lättlästa med mellanrum. `sek(...)` formaterar pengar och lägger till SEK. Båda hjälpfunktionerna finns redan i `app.py`.

**Kontrollera:** Spara filen. Streamlit kan uppdatera sidan automatiskt; annars välj **Rerun**. Nu ska du se **480**, **1 200** och **1 048 800 SEK**. Appen saknar ännu diagrammen – det är förväntat.

### 4C. Rita ett månadsdiagram

**Vad ska vi göra?** Visa en stapel för varje månad och räkna ihop omsättningen från månadens tre kategorirader.

**Var ska koden ligga?** Fortfarande i `show_dashboard()`, **direkt efter de tre nyckeltalen**. Lägg till:

```python
    by_month = frame.groupby("month", as_index=False)["revenue"].sum()
    monthly, categories = st.columns(2)

    with monthly:
        st.subheader("Omsättning per månad")
        st.bar_chart(by_month, x="month", y="revenue", x_label="Månad", y_label="SEK")
```

**Förstå koden:**

- `frame.groupby("month")` grupperar ihop rader med samma månad.
- `["revenue"].sum()` summerar omsättningen inom varje månad. **36 månad-kategorirader blir 12 månadsrader.**
- `as_index=False` gör att `month` fortsätter vara en vanlig kolumn som diagrammet kan läsa.
- `st.columns(2)` skapar en vänster- och en högerkolumn för diagrammen. Vi använder högerkolumnen (`categories`) i nästa steg.
- `with monthly:` betyder att de indragna Streamlit-komponenterna placeras i vänsterkolumnen. Det är därför indraget är viktigt.
- `st.subheader(...)` visar en underrubrik och `st.bar_chart(...)` skapar diagrammet.
- `x="month"` bestämmer vad varje stapel heter, medan `y="revenue"` anger stapelns höjd. `x_label` och `y_label` sätter axelrubrikerna.

**Kontrollera:** Spara och uppdatera appen. Du ska se **12 månader**. Januari ska visa **87 800 SEK**. Om du får ett indenteringsfel, jämför särskilt raderna under `with monthly:`.

### 4D. Rita ett kategoridiagram

**Vad ska vi göra?** Jämföra den totala omsättningen per produktkategori över hela året.

**Var ska koden ligga?** Lägg följande **efter månadsdiagrammets `with monthly:`-block**, fortfarande inne i `show_dashboard()`. Det ska inte ligga *inuti* `with monthly:`.

```python
    by_category = frame.groupby("category", as_index=False)["revenue"].sum()

    with categories:
        st.subheader("Omsättning per produktkategori")
        st.bar_chart(
            by_category,
            x="category",
            y="revenue",
            x_label="Produktkategori",
            y_label="SEK",
            sort="-revenue",
        )
```

**Förstå koden:** Här fungerar `groupby()` som tidigare, men nu grupperar vi på `category` i stället för `month`. Vi får **tre kategorier** i stället för tolv månader. `with categories:` placerar diagrammet i högerkolumnen. `sort="-revenue"` sorterar staplarna med störst omsättning först.

**Kontrollera:** Nu ska det finnas två diagram bredvid varandra. Kategorin **Electronics** ska vara störst med **569 700 SEK**. Om diagrammet visar månader i stället, kontrollera att du använder `by_category` och `x="category"`.

### 4E. Visa tabellen under diagrammen

**Vad ska vi göra?** Visa de 36 ursprungliga sammanställda raderna som diagrammen bygger på.

**Var ska koden ligga?** Lägg följande sist i `show_dashboard()`, **efter** `with categories:`. Raderna ska ha fyra mellanslags indrag, alltså inte ligga inuti något `with`-block.

```python
    st.subheader("Månad och kategori")
    st.dataframe(frame.sort_values(["month", "category"]), hide_index=True)
```

**Förstå koden:**

- `st.dataframe(...)` visar en interaktiv tabell i webbläsaren.
- `sort_values(["month", "category"])` sorterar raderna först efter månad och sedan efter kategori.
- `hide_index=True` döljer pandas egna radnummer i tabellen.
- Vi visar `frame`, som fortfarande har **36 rader**. `by_month` och `by_category` är redan vidare sammanställningar för de två diagrammen.

**Kontrollera:** Tabellen ska ligga under diagrammen och börja med januari. Om den visas bredvid ett diagram har raderna sannolikt hamnat inne i ett `with`-block.

### 4F. Jämför hela `show_dashboard()`

När du har gjort 4B–4E kan du jämföra din funktion med hela den färdiga versionen nedan. Det är **samma kod samlad på ett ställe**, inte ytterligare kod som du ska lägga till en gång till.

```python
def show_dashboard(frame: pd.DataFrame, totals: dict[str, int | float]) -> None:
    transactions, units, revenue = st.columns(3)
    transactions.metric("Transaktioner", whole_number(totals["sale_count"]))
    units.metric("Sålda enheter", whole_number(totals["units_sold"]))
    revenue.metric("Omsättning", sek(totals["revenue"]))

    by_month = frame.groupby("month", as_index=False)["revenue"].sum()
    monthly, categories = st.columns(2)

    with monthly:
        st.subheader("Omsättning per månad")
        st.bar_chart(by_month, x="month", y="revenue", x_label="Månad", y_label="SEK")

    by_category = frame.groupby("category", as_index=False)["revenue"].sum()
    with categories:
        st.subheader("Omsättning per produktkategori")
        st.bar_chart(
            by_category,
            x="category",
            y="revenue",
            x_label="Produktkategori",
            y_label="SEK",
            sort="-revenue",
        )

    st.subheader("Månad och kategori")
    st.dataframe(frame.sort_values(["month", "category"]), hide_index=True)
```

**Koppling till helheten:** JSON-filen läses av Python, pandas beräknar tabeller och totalsummor, och Streamlit presenterar allt i webbläsaren. Du har nu byggt den visuella delen av dashboarden.

---

## 5. Starta och kontrollera den färdiga dashboarden

### Vad ska vi göra och varför?

Testa **både** att den underliggande koden fungerar och att dashboarden faktiskt ser rätt ut. Automatiska tester verifierar inläsningen och totalsummorna, men inte att diagrammen visas på rätt plats.

### Kör appen

Spara ändringarna i `data_source.py`, `analytics.py` och `app.py`. Om appen redan körs väljer du **Rerun** i webbläsaren. Annars kör du i projektmappen:

```bash
python -m streamlit run app.py
```

Öppna [http://localhost:8501](http://localhost:8501).

**Kontrollera allt detta:**

- Datakällan anges som **Lokal JSON**.
- Tre nyckeltal visas: **480**, **1 200** och **1 048 800 SEK**.
- Månadsdiagrammet innehåller **12 månader**.
- Kategoridiagrammet visar **tre kategorier**.
- Tabellen under diagrammen innehåller **36 rader**.

Kör därefter testerna i en andra terminal med samma aktiverade Pythonmiljö, eller stoppa Streamlit med **Ctrl+C** och använd samma terminal:

```bash
python -m pytest
```

Förväntat resultat:

```text
6 passed
```

Om appen fortfarande visar ett meddelande om saknade steg: kontrollera att du sparat båda funktionerna i steg 2, funktionen i steg 3 och `show_dashboard()` i steg 4. Säkerställ också att `.env` har `DATA_SOURCE=local` och att du kör rätt `app.py`.

**Grundlabben är färdig när både testerna och dashboarden stämmer.** Du kan gå direkt till steg 7 och sedan fortsätta med ditt individuella projekt. Steg 6 är ett frivilligt extramoment.

---

## 6. Frivilligt – hämta data direkt från BigQuery

**Detta steg är helt frivilligt.** Alla kan genomföra grundlabben med lokal JSON. Du behöver inte göra steg 6 för att kunna förklara dataflödet eller använda dashboarden.

### Vad ska vi göra och varför?

I det lokala läget läser Python ett redan färdigt analysresultat från JSON. I molnläget skickar Python i stället en SQL-fråga till BigQuery, väntar på resultatet och använder **samma DataFrame-konvertering och samma dashboard** som tidigare.

På så vis kan vi se hur en applikation kan hämta riktiga data från en molntjänst utan att bygga om sin presentation.

### 6A. Begär åtkomst

Skicka ett **privat meddelande på Omniway till läraren** med e-postadressen till det Google-konto du vill använda. Gör gärna detta i förväg: om du väntar till onsdagens lektion kanske läraren inte hinner ge dig åtkomst under lektionen. **Vänta på bekräftelse** innan du försöker ansluta.

Du behöver **inte skapa ett eget Google Cloud-projekt**. Kursen använder:

| Resurs | Värde |
| --- | --- |
| Project | `systementor-bigquery-lab` |
| Dataset | `course_analytics` |
| Table | `sales` |
| Location | `EU` |

För att köra frågan behöver ditt konto behörighet att läsa datasetet och starta BigQuery-frågejobb i kursprojektet. Läraren hanterar dessa rättigheter.

### 6B. Logga in lokalt

`gcloud` (Google Cloud CLI) är ett **kommandoradsverktyg** för Googles molntjänster. Det är skilt från Pythonbiblioteket `google-cloud-bigquery`, som redan ingår i `requirements.txt`.

Kör:

```bash
gcloud --version
gcloud auth application-default login
```

Om `gcloud` saknas, följ installationsguiden för Google Cloud CLI från den tidigare kursinformationen. När inloggningen öppnas i webbläsaren väljer du **samma Google-konto som läraren gett åtkomst**.

Kommandot skapar **Application Default Credentials (ADC)**: lokala inloggningsuppgifter som Googles Pythonbibliotek kan använda. Du behöver inte förstå detaljerna eller köra `gcloud init`. Den lokala ADC-filen hör hemma i Googles konfigurationsmapp, **inte** i ditt repository.

**Säkerhet:** Publicera aldrig `.env` med hemligheter, tokens, service account-nycklar eller filer med credentials på GitHub. Dela inte sådana filer med läraren heller. Ett projekt-ID i `.env` är däremot inte ett lösenord.

[Läs mer i Googles guide till lokal ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment).

### 6C. Implementera frågan i Python

Öppna [data_source.py](data_source.py) och hitta `def load_bigquery(settings:`. Det finns ett `try`-block med `raise LabStep(...)` under kommentarerna för TODO 6.

**Ersätt endast raden `raise LabStep(...)` med följande kod.** Behåll `try`, befintliga `except`-block och all kod ovanför. Raderna i kodblocket visas med indrag som passar **inuti `try`-blocket**.

```python
        with bigquery.Client(project=settings.project, location=LOCATION) as client:
            job = client.query(sql, location=LOCATION, job_config=job_config, timeout=30)
            records = [dict(row.items()) for row in job.result(timeout=60)]
        return to_sales_frame(records)
```

**Förstå koden:**

| Kod | Varför behövs den? |
| --- | --- |
| `bigquery.Client(...)` | Skapar en klient som kommunicerar med BigQuery via Googles Pythonbibliotek. |
| `project=settings.project` | Väljer kursens Google Cloud-projekt. |
| `location=LOCATION` | Använder platsen `EU`, där kursens data finns. |
| `with ... as client:` | Ser till att klientens resurser stängs när blocket är klart. |
| `client.query(sql, ...)` | Skickar SQL-frågan till BigQuery och skapar ett query job. |
| `job_config=job_config` | Använder den redan förberedda konfigurationen, inklusive en gräns på 100 MiB debiterbar datamängd för frågan. |
| `job.result(timeout=60)` | Väntar på att BigQuery ska ge tillbaka resultatraderna. |
| `dict(row.items())` | Gör om en resultatrad till en Python-dictionary. |
| `[... for row in ...]` | Bygger en lista av dictionaries, samma slags struktur som vid lokal JSON-inläsning. |
| `return to_sales_frame(records)` | Återanvänder funktionen från steg 2 för att kontrollera datan och skapa en DataFrame. |

`records` skapas **inne i `with`-blocket**. `return` ligger **efter `with` men fortfarande inne i `try`**. På så sätt använder vi även den befintliga felhanteringen i `except`-blocken.

SQL-frågan finns redan i [sales_summary.sql](sales_summary.sql). Python läser och förbereder den med kursens tabellnamn. Du behöver inte skriva SQL-frågan själv.

### 6D. Välj molnläge och kontrollera resultatet

Öppna `.env` och ändra raden till:

```dotenv
DATA_SOURCE=bigquery
```

Kontrollera att värdena för `BQ_PROJECT_ID`, `BQ_DATASET` och `BQ_TABLE` motsvarar kursens resurser i tabellen ovan. Spara och starta om Streamlit:

```bash
python -m streamlit run app.py
```

Nu ska det stå **Datakälla: Google BigQuery (EU)**. Jämför nyckeltalen, diagrammen och tabellen med det lokala läget. Resultaten ska vara desamma eftersom båda datakällorna använder samma analysunderlag. Streamlit kan återanvända ett BigQuery-resultat i upp till fem minuter för samma konfiguration.

**Vill du återgå till grundlabben?** Ändra `.env` tillbaka till:

```dotenv
DATA_SOURCE=local
```

Spara och starta om Streamlit. En redan definierad terminalvariabel `DATA_SOURCE` kan ha företräde framför värdet i `.env`.

**Koppling till helheten:** **BigQuery → SQL-resultat → Python → pandas → Streamlit → webbläsare.** Endast hämtningen ändras; dashboarden återanvänds.

---

## 7. Kontrollera förståelsen och fortsätt med projektet

Du behöver inte skriva in svar någonstans. Stanna upp och försök besvara följande frågor med egna ord:

1. Vad gör BigQuery med försäljningstransaktionerna, och varför är det ett analysbehov snarare än en vanlig orderregistrering?
2. Varför kan MySQL vara lämpligt för att registrera och uppdatera en beställning, medan BigQuery passar för omfattande analys av historiska beställningar?
3. Vad gör `COUNT`, `SUM` och `GROUP BY` i det här exemplet?
4. Varför innehåller JSON-filen **36 rader** trots att den representerar **480 transaktioner**?
5. Vad ansvarar Python för? Vad gör pandas respektive Streamlit?
6. Hur skulle ett liknande analysbehov kunna se ut i ett system inom din egen domän?

**Ett exempel på ett resonemang:** MySQL kan lagra en bokning och uppdatera dess status. Ett företag skulle kunna använda BigQuery för att analysera flera års bokningar och se vilka rumstyper som ger högst omsättning per månad. Python kan hämta ett sammanställt resultat och Streamlit visa det i en dashboard. Det betyder inte att alla bokningssystem behöver BigQuery; valet beror på datamängd och analysbehov.

**Fortsätt sedan med ditt individuella projekt.** En reflektion om BigQuery ingår i den obligatoriska PDF-projektrapporten, men **den fastställda projektuppgiftens dokument styr exakt vad du ska skriva och hur det bedöms**. Den här laborationen skapar inga nya rapportkrav.

<details>
<summary>Frivillig fördjupning: Hur skulle du förändra en visualisering?</summary>

Om din dashboard fungerar kan du fundera på hur ett filter för en viss produktkategori skulle påverka månadsdiagrammet. Vilka rader skulle ingå i sammanställningen? Du behöver inte implementera ett filter för att vara färdig med grundlabben.

</details>

---

## Om något inte fungerar

Börja med att läsa felmeddelandet. Det brukar ange om felet gäller miljön, en saknad funktion, ett indrag eller åtkomsten till datakällan.

| Symtom | Vad kan du kontrollera? |
| --- | --- |
| `ModuleNotFoundError` eller ett paket saknas | Kontrollera att `.venv` är aktiv och kör `python -m pip install -r requirements.txt`. Använd samma Python-tolk som i VS Code. |
| Appen säger att steg 2 återstår | Kontrollera att både `to_sales_frame()` och `load_local()` är färdiga, och att filen är sparad. |
| Appen säger att steg 3 återstår | Kontrollera `sales_metrics()` och att du använder rätt kolumnnamn och `.sum()`. |
| Appen visar bara text, inte diagram | Kontrollera `show_dashboard()` i `app.py` och att det tillfälliga `st.info(...)` är ersatt. |
| `IndentationError` | Jämför indragen: fyra mellanslag inne i en funktion och åtta inne i ett `with`-block i `show_dashboard()`. |
| Streamlit visar fel datakälla | Kontrollera `DATA_SOURCE=local` eller `DATA_SOURCE=bigquery` i `.env`. Starta om appen. Terminalvariabler kan ha företräde. |
| `gcloud: command not found` | Öppna en ny terminal. Om kommandot fortfarande saknas, följ installationsguiden för Google Cloud CLI. Detta behövs bara för frivilligt steg 6. |
| ADC saknas eller fel konto används | Kör `gcloud auth application-default login` med rätt konto. En satt `GOOGLE_APPLICATION_CREDENTIALS`-variabel kan välja en annan credentials-fil. Dela aldrig filen. |
| `bigquery.tables.getData` eller nekad läsåtkomst | Be läraren kontrollera att ditt Google-konto har läsåtkomst till `course_analytics`. |
| `bigquery.jobs.create` saknas | Be läraren kontrollera att du får starta query jobs i `systementor-bigquery-lab`. |
| Quota project eller `serviceusage.services.use` ger fel | Kontakta läraren med **felmeddelandets text**, inte med credentials. Ett tidigare kvotprojekt kan behöva ses över. |
| BigQuery hittar inte tabellen eller regionen är fel | Kontrollera projekt, dataset, tabellnamn och `EU` i konfigurationen. |
| En BigQuery-fråga misslyckas | Kontrollera konto och behörigheter, välj vid behov `DATA_SOURCE=local` och fortsätt med grundlabben. |

**Kom ihåg:** Det centrala är att förstå **var datan kommer ifrån, hur den sammanställs och hur vi kan presentera den**. Du behöver inte lära dig alla nya biblioteksanrop utantill.
