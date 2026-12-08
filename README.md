# Dag 12 – Försäljningsdashboard med BigQuery, Python och Streamlit

I dag undersöker du hur en webbshop kan analysera sin försäljningshistorik. Läraren visar hur en riktig BigQuery-fråga körs, hur Python hämtar resultatet och hur det visas i webbläsaren.

Efter labben ska du kunna förklara vad BigQuery används till, hur analys av historik skiljer sig från det dagliga orderarbetet i MySQL och hur `COUNT`, `SUM` och `GROUP BY` bygger en sammanställning. Du ska också kunna följa datan från Python till en dashboard och ge ett exempel på ett analysbehov i ditt eget projekt.

> **Vad behöver jag kunna efter labben?**
>
> Du behöver inte lära dig pandas eller Streamlit utantill. Följ kodexemplen och använd hjälprutorna. Målet är att förstå hur Python kan hämta data från en datakälla, bearbeta resultaten och visa informationen i en webbläsare.
>
> Vi använder pandas och Streamlit för att göra detta möjligt utan att bygga ett eget webbgränssnitt från grunden. Det räcker att kunna förklara vad biblioteken gör i flödet. De ingår i labben som hjälpverktyg utan egna examinationsmoment.

Gör **steg 0–5** med lokal JSON. Det är den obligatoriska grundlabben, som du kan göra utan Google-konto. **Steg 6** är frivilligt och för dig som fått tillgång till lärarens BigQuery-dataset. Använd kontrollfrågorna i steg 7 och fortsätt sedan med ditt individuella projekt. Labben har ingen separat inlämning.

| Steg | Vad du gör | Fil |
| --- | --- | --- |
| 0 | Starta Streamlit och kör startkontrollen | [app.py](app.py) |
| 1 | Jämför transaktioner, grupprader och diagram | [sales_summary.json](data/sales_summary.json), [sales_summary.sql](sales_summary.sql) |
| 2 | Läs och validera JSON som DataFrame | [data_source.py](data_source.py) |
| 3 | Beräkna transaktioner, enheter och omsättning | [analytics.py](analytics.py) |
| 4–5 | Bygg och kontrollera dashboarden | [app.py](app.py) |
| 6 | Kör SQL mot BigQuery via Python | [data_source.py](data_source.py), [sales_summary.sql](sales_summary.sql), `.env` |
| 7 | Tolka ett mönster och koppla till projektet | Din projektrapport |

## 0. Kom igång

**Vad ska vi göra?** Skapa en egen arbetskopia av GitHub-mallen och öppna appens startsida. Den virtuella miljön håller labbens Pythonpaket samlade.

**Din uppgift.** Öppna GitHub-template-länken i Omniway. Välj **Use this template → Create a new repository** och skapa ett eget privat repo. Kopiera länken från **Code** i det nya repot. Skriv `git clone` följt av din klonlänk och öppna den klonade mappen i VS Code. Kör sedan kommandona för ditt skal från mappen där `requirements.txt` ligger. Använd Python 3.11 eller senare.

**Kodexempel · Windows med Git Bash**

```bash
python --version
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
cp .env.example .env
python -m streamlit run app.py
```

<details>
<summary>Behöver du hjälp? Kommandon för macOS och PowerShell</summary>

**macOS · Terminal**

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
python -m streamlit run app.py
```

**Windows · PowerShell**

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python -m streamlit run app.py
```

Om PowerShell blockerar aktiveringen använder du `.\.venv\Scripts\python.exe` istället för `python` i de efterföljande Pythonkommandona. Välj samma tolk under **Python: Select Interpreter** i VS Code.

</details>

**Kontrollera resultatet.** På [localhost:8501](http://localhost:8501) ser du rubriken **Försäljningsdashboard**, källan **Lokal JSON** och en uppmaning att fylla i steg 2. Avsluta servern med **Ctrl+C** eller använd en andra terminal med samma Pythonmiljö för kontrollkommandot.

```bash
python -m pytest
```

Från start ska du få **3 passed, 3 skipped**. Ett hoppat test väntar på att du ska fylla i ett steg. Testerna finns som kontroll av koden du bygger.

## 1. Förstå datakällan

**Vad ska vi göra?** Följ samma försäljning från enskilda transaktioner till dashboarden. MySQL i webbshoppen registrerar order och uppdaterar status. BigQuery kan analysera en kopia av försäljningshistoriken för exempelvis sortiments- och inköpsbeslut. Vi använder 480 syntetiska transaktioner från 2025 för att lätt kunna förstå och kontrollera flödet. BigQuery är byggt för betydligt större analysbehov.

| Fält i `sales` | Betydelse |
| --- | --- |
| `sale_id` | Försäljningens ID |
| `sale_date` | Försäljningsdatum |
| `category` | Produktkategori |
| `product_name` | Produktens namn |
| `quantity` | Antal sålda enheter i transaktionen |
| `unit_price` | Pris per enhet i SEK |
| `total_sales` | Transaktionens omsättning i SEK |

**Kodexempel.** BigQuery delar upp transaktionerna efter månad och kategori med `GROUP BY`. `COUNT(*)` räknar transaktioner. `SUM(quantity)` summerar enheter och `SUM(total_sales)` summerar omsättning. Titta på motsvarande rader i [SQL-frågan](sales_summary.sql#L4-L8).

| Nivå | Vad som finns där |
| --- | --- |
| Källtabellen | 480 transaktioner. En transaktion kan omfatta flera enheter. |
| SQL-resultatet och JSON-filen | 36 rader. Varje rad sammanfattar en månad och en kategori. |
| Dashboarden | Månadsdiagrammet sammanfattar kategorierna för varje månad. Kategoridiagrammet sammanfattar månaderna för varje kategori. Tabellen visar de 36 gruppraderna. |

**Din uppgift.** Öppna [sales_summary.json](data/sales_summary.json) och läs första objektet. Hitta de andra raderna med samma månad.

**Kontrollera resultatet.** `2025-01` och `Accessories` har **20 transaktioner**, **48 enheter** och **26 852 SEK**. Hela januari har tre kategorirader som tillsammans ger **87 800 SEK**.

**Lokalt** · Lokal JSON → Python → pandas → Streamlit → Webbläsare

**I molnet** · Google BigQuery → SQL-fråga → Pythons SDK → pandas → Streamlit → Webbläsare

<details>
<summary>Behöver du hjälp? Vad summerar SQL respektive pandas?</summary>

I molnläget kör BigQuery SQL och Python hämtar de 36 färdiga gruppraderna. Den lokala filen innehåller en export av samma resultat. pandas gör raderna till en tabell och summerar dem på andra nivåer när en vy behöver det. Månadsdiagrammet behöver exempelvis **en stapel per månad** och lägger därför ihop kategorierna. SQL-grupperingen per månad **och** kategori görs redan i BigQuery. Streamlit ritar diagrammen och visar tabellen.

</details>

## 2. Läs och strukturera data

**Vad ska vi göra?** Läsa JSON-raderna och ge appen en pandas-DataFrame. En DataFrame är en tabell i Python som appen sedan kan gruppera och summera.

**Kodexempel.** `pd.DataFrame.from_records(records, columns=COLUMNS)` bygger tabellen av en lista där varje dictionary blir en rad. `COLUMNS` håller samma kolumnnamn och ordning för båda datakällorna.

**Din uppgift.** Ersätt de två `raise LabStep(...)` för steg 2 i [data_source.py](data_source.py). Låt `load_local(path)` läsa raderna med `read_local_records(path)` och lämna dem till `to_sales_frame(records)`. I `to_sales_frame` kontrollerar du fält, bygger en DataFrame och returnerar den med normaliserade datatyper.

**Kontrollera resultatet.** `python -m pytest` ska visa **5 passed, 1 skipped**. Här kan du se de första raderna.

```bash
python -c "from data_source import load_local; print(load_local().head().to_string(index=False))"
```

Varje rad ska ha månad, kategori, transaktioner, enheter och omsättning.

<details>
<summary>Behöver du hjälp? Fyll i funktionerna i data_source.py</summary>

Bygg först om `to_sales_frame(records)`. Lägg följande tre rader i funktionen.

```python
validate_sales_rows(records)
frame = pd.DataFrame.from_records(records, columns=COLUMNS)
return normalize_sales_types(frame)
```

`validate_sales_rows` talar om på vilken rad ett fält saknas. `normalize_sales_types` kontrollerar månad, kategori och tal. I `load_local(path)` sparar du resultatet av `read_local_records(path)` i `records` och returnerar `to_sales_frame(records)`. Behåll funktionsrubrikerna och den färdiga hjälpkoden. Webbläsarens meddelande ska nu leda vidare till steg 3.

</details>

## 3. Beräkna nyckeltalen

**Vad ska vi göra?** Summera transaktioner, enheter och omsättning över samtliga grupper.

**Kodexempel.** `int(frame["sale_count"].sum())` summerar antalet transaktioner i alla grupper och ger ett heltal. `len(frame)` skulle räkna gruppraderna och ge 36.

**Din uppgift.** Öppna [analytics.py](analytics.py). Ersätt `raise LabStep(...)` i `sales_metrics(frame)`. Returnera en dictionary med `sale_count`, `units_sold` och `revenue`. Använd `int(...)` för de två antalen och `float(...)` för omsättningen.

**Kontrollera resultatet.** `python -m pytest` ska nu visa **6 passed**. Nyckeltalen är **480 transaktioner**, **1 200 enheter** och **1 048 800 SEK**.

<details>
<summary>Behöver du hjälp? Börja med det första nyckeltalet</summary>

Behåll rubriken `def sales_metrics(...)` och komplettera dess `return`. Byt ut `...` mot den summerade kolumnen för sålda enheter respektive omsättning innan du kör.

```python
return {
    "sale_count": int(frame["sale_count"].sum()),
    "units_sold": ...,
    "revenue": ...,
}
```

Om kontrollen ger fel värde, jämför ditt kolumnnamn med [JSON-filen](data/sales_summary.json). `units_sold` är antalet sålda enheter. `revenue` är summan i SEK.

</details>

## 4. Bygg visualiseringarna i Streamlit

SQL-frågan i BigQuery har redan sammanställt de 480 transaktionerna till 36 rader, en för varje kombination av månad och produktkategori. Den lokala JSON-filen innehåller samma resultat. Nu använder vi pandas för att ordna raderna och summera dem ytterligare för diagrammen. Streamlit visar sedan resultatet i webbläsaren.

Streamlit gör Pythonanrop till rubriker, nyckeltal, diagram och tabeller i en webbläsare. Öppna [app.py](app.py). I A tittar du på `main()`. I B–E fyller du i `show_dashboard(frame, totals)`. Ta bort funktionens tillfälliga `st.info(...)` när du börjar B. Spara och välj **Rerun** i webbläsaren för att se en ändring.

### A. Visa rubrik och beskrivning

**Vad ska vi göra?** Orientera den som öppnar dashboarden. Den här koden finns redan i `main()`.

```python
st.title("Försäljningsdashboard")
st.caption("Webbshoppens försäljning per månad och produktkategori.")
```

**Din uppgift och kontroll.** Hitta de två anropen och se hur de visas på startsidan. Kontrollera också raden där appen anger datakälla.

<details>
<summary>Behöver du hjälp? Var ligger rubriken?</summary>

`st.title` visar sidrubriken och `st.caption` ger en kort förklaring. De ligger ovanför datainläsningen i `main()`. Därför visas rubriken även när startkoden meddelar att ett labbsteg återstår.

</details>

### B. Visa det första nyckeltalet

**Vad ska vi göra?** Visa tre totalsummor bredvid varandra. `st.columns(3)` skapar tre kolumner. Följande kod visar det första nyckeltalet.

```python
transactions, units, revenue = st.columns(3)
transactions.metric("Transaktioner", whole_number(totals["sale_count"]))
```

**Din uppgift.** Lägg in koden i `show_dashboard`. Återanvänd samma mönster för **Sålda enheter** i `units` och **Omsättning** i `revenue`.

**Kontrollera resultatet.** Webbläsaren ska visa **480**, **1 200** och **1 048 800 SEK** under rätt rubriker.

<details>
<summary>Behöver du hjälp? Lägg till de andra två nyckeltalen</summary>

Lägg raderna efter `transactions.metric(...)`. Hjälpfunktionerna `whole_number` och `sek` finns redan i `app.py` och formaterar värden för visning.

```python
units.metric("Sålda enheter", whole_number(totals["units_sold"]))
revenue.metric("Omsättning", sek(totals["revenue"]))
```

</details>

### C. Visa månadsförsäljning

**Vad ska vi göra?** Rita en stapel för varje månad och summera omsättningen över kategorierna. `x` väljer kolumnen som namnger staplarna. `y` väljer talet som bestämmer stapelns höjd.

```python
by_month = frame.groupby("month", as_index=False)["revenue"].sum()
monthly, categories = st.columns(2)

with monthly:
    st.subheader("Omsättning per månad")
    st.bar_chart(by_month, x="month", y="revenue", x_label="Månad", y_label="SEK")
```

**Din uppgift.** Lägg koden efter nyckeltalen i `show_dashboard`. Lämna kolumnen `categories` för nästa steg.

**Kontrollera resultatet.** Diagrammet ska visa tolv månader i datumordning. Januari ska visa **87 800 SEK**.

<details>
<summary>Behöver du hjälp? Se vilken data som blir en stapel</summary>

`groupby("month")` samlar rader med samma månad. `["revenue"].sum()` lägger ihop kategoriernas omsättning inom månaden och `as_index=False` behåller `month` som en vanlig kolumn. Därför kan `st.bar_chart` använda `x="month"`. `with monthly:` placerar rubriken och diagrammet i vänster kolumn. Raderna i blocket behöver ett extra indrag.

</details>

### D. Skapa kategoridiagrammet

**Vad ska vi göra?** Visa en stapel per produktkategori, summerad över årets månader. `groupby("category")` samlar rader från samma kategori. `sum()` räknar ihop de radernas omsättning.

```python
by_category = frame.groupby("category", as_index=False)["revenue"].sum()
```

**Din uppgift.** Lägg till sammanställningen efter månadsdiagrammet. Använd samma `st.bar_chart`-mönster med `x="category"` och `y="revenue"`, den här gången i `with categories:`.

**Kontrollera resultatet.** Tre kategorier visas. **Electronics** har högst omsättning med **569 700 SEK**.

<details>
<summary>Behöver du hjälp? Komplett kod för kategoridiagrammet</summary>

Lägg följande i `show_dashboard` efter `with monthly:`-blocket. `sort="-revenue"` visar den största omsättningen först.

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

Om månader visas på x-axeln, kontrollera att du skickar `by_category` som första argument och skriver `x="category"`. De två `with`-blocken ska börja på samma indragsnivå.

</details>

### E. Visa resultattabellen

**Vad ska vi göra?** Under diagrammen visar vi de 36 grupprader som diagrammen bygger på.

```python
st.subheader("Månad och kategori")
st.dataframe(frame.sort_values(["month", "category"]), hide_index=True)
```

**Din uppgift.** Lägg koden sist i `show_dashboard` på samma indragsnivå som `with`-blocken. Du kan ge kolumnerna svenska rubriker med `.rename(columns={...})`.

**Kontrollera resultatet.** Tabellen ska ligga under diagrammen och börja med januari. Jämför en månads stapel med summan av dess kategorirader.

<details>
<summary>Behöver du hjälp? Vilken DataFrame ska du visa?</summary>

Skicka in `frame` eftersom den har en rad per månad och kategori. `by_month` och `by_category` har redan slagit ihop raderna för sina diagram. `sort_values` sorterar tabellraderna och `hide_index=True` döljer pandas radnummer.

</details>

### F. Starta och kontrollera resultatet

Gör slutkontrollen i [steg 5](#5-starta-och-kontrollera-dashboarden) när de fem delarna är klara.

## 5. Starta och kontrollera dashboarden

**Vad ska vi göra?** Köra färdig lokal dashboard i webbläsaren.

```bash
python -m streamlit run app.py
```

**Din uppgift och kontroll.** Öppna [localhost:8501](http://localhost:8501). Det ska stå **Lokal JSON** och du ska se tre nyckeltal, två diagram och en tabell. Kör `python -m pytest`. När alla sex tester passerar och komponenterna visas är grundlabben klar.

<details>
<summary>Behöver du hjälp? Appen visar fortfarande startmeddelandet</summary>

Kontrollera att rätt `app.py` körs, att koden i steg 2–4 är sparad och att `DATA_SOURCE=local` står i `.env`. Välj **Rerun** eller starta om med **Ctrl+C** och kommandot ovan. Texten på sidan pekar på vilket steg som återstår. Om en tolk saknar paket, se felsökningen längst ned.

</details>

## 6. Frivilligt · Hämta data direkt från BigQuery

**Vad ska vi göra?** Skicka den riktiga SQL-frågan från Python. BigQuery sammanställer försäljningen i molnet. Googles officiella SDK hämtar resultatet. pandas och Streamlit tar emot samma slags rader som i det lokala läget. I dag 8 användes SQLAlchemy för att mappa Pythonobjekt till en operativ databas. Här använder vi SDK:n för att skicka ett frågejobb till en molntjänst.

**Din uppgift.** Vill du testa att ansluta direkt till lärarens BigQuery-dataset? Skicka ett **privat meddelande till Marcus på Omniway** med e-postadressen till det Google-konto du vill använda. Gör gärna detta i förväg. Om du väntar till onsdagens lektion är det inte säkert att läraren hinner ge dig åtkomst under lektionen.

Vänta på bekräftelse och välj sedan samma konto vid inloggningen. Du behöver inget eget Google Cloud-projekt. Kontot behöver kunna läsa kursens dataset och köra frågejobb i kursprojektet. Du använder lärarens projekt `systementor-bigquery-lab`, datasetet `course_analytics`, tabellen `sales` och platsen `EU`. Håll adressen borta från GitHub och dela aldrig lösenord, tokens eller filer med inloggningsuppgifter.

**Kodexempel · inloggning**

```bash
gcloud --version
gcloud auth application-default login
```

Om `gcloud` saknas finns installationsguiden i dag 11:s HTML-lektion och kompendium. **Application Default Credentials (ADC)** gör ditt Google-konto tillgängligt för Googles Python-SDK. `gcloud init` behövs inte eftersom appen får kursprojektet från `.env`. Välj samma behöriga Google-konto även om du redan har använt `gcloud init`. ADC-filen hör hemma i Googles konfigurationsmapp. Projekt-ID kan stå i `.env`. Inloggningsuppgifter och service account-nycklar ska hållas utanför projektmappen. [Googles guide till lokal ADC](https://docs.cloud.google.com/docs/authentication/set-up-adc-local-dev-environment)

**Kodexempel · klient och frågejobb**

```python
with bigquery.Client(project=settings.project, location=LOCATION) as client:
    job = client.query(sql, location=LOCATION, job_config=job_config, timeout=30)
    rows = job.result(timeout=60)
```

I [data_source.py](data_source.py) finns `load_bigquery(settings)`, där `sql` får tabellnamnet från den validerade konfigurationen. `location=LOCATION` kör jobbet i EU, `job_config` begränsar den debiterbara datamängden till 100 MiB och `job.result()` väntar på svaret. Frågan i [sales_summary.sql](sales_summary.sql) läser data. Streamlits cache återanvänder ett resultat i fem minuter för samma konfiguration. [BigQuery-klienten](https://docs.cloud.google.com/python/docs/reference/bigquery/latest/google.cloud.bigquery.client.Client) · [Streamlits datacache](https://docs.streamlit.io/develop/api-reference/caching-and-state/st.cache_data)

**Din uppgift.** Ersätt `raise LabStep(...)` i `try`-blocket i `load_bigquery`. Lägg in klientanropet, omvandla varje rad från jobbet med `dict(row.items())` och skicka listan till `to_sales_frame`. Sätt `DATA_SOURCE=bigquery` i `.env` och starta om Streamlit.

**Kontrollera resultatet.** Källan ska visa **Google BigQuery (EU)**. Jämför de tre nyckeltalen, diagrammen och tabellen med det lokala resultatet. Vid ett molnfel visas ett felmeddelande. Du väljer själv när du vill byta tillbaka till `DATA_SOURCE=local` och starta om.

<details>
<summary>Behöver du hjälp? Fyll i try-blocket och kontrollera tabellen</summary>

Lägg följande där `raise LabStep(...)` står inne i `try` och behåll de befintliga `except`-blocken.

```python
with bigquery.Client(project=settings.project, location=LOCATION) as client:
    job = client.query(sql, location=LOCATION, job_config=job_config, timeout=30)
    records = [dict(row.items()) for row in job.result(timeout=60)]
return to_sales_frame(records)
```

`records` behöver skapas innan du lämnar `with`-blocket. `return` ligger i `try`-blocket, men på samma nivå som `with`. Vill du läsa samma fråga i BigQuery Studio, ersätt `{table_id}` i [sales_summary.sql](sales_summary.sql) med `systementor-bigquery-lab.course_analytics.sales` och behåll backticks runt tabellnamnet.

</details>

## 7. Kontrollera förståelsen och fortsätt med projektet

- Vad gör BigQuery med försäljningsraderna?
- Varför passar MySQL för att registrera en order? Vad gör analysfrågan i BigQuery?
- Vad gör `COUNT`, `GROUP BY` och `SUM`?
- Vilka uppgifter hämtar Python? Vad gör pandas med dem? Vad visar Streamlit?
- Vilken liknande analys skulle kunna hjälpa någon i ditt eget projekt?

**Vad kan vi lära oss av försäljningsdatan?** Vilka månader ligger högst i månadsdiagrammet? Vad visar staplarna, och vilken annan information skulle behövas för att förklara varför omsättningen är högre just då? Använd frågan som egen reflektion.

Fortsätt med ditt individuella projekt. I den obligatoriska **PDF-projektrapporten** beskriver du vad BigQuery används till, vad dataset och tabell är, en analysfråga från din domän och hur den skiljer sig från det dagliga arbetet i projektets MySQL-databas. Följ den fastställda projektbeskrivningen. Den skrivna förklaringen räcker för den delen av rapporten.

**Frivillig fördjupning.** När dashboarden fungerar kan du prova att filtrera månadsdiagrammet på en kategori och jämföra staplarna med motsvarande tabellrader.

## Om något strular

| Symtom | Kontroll |
| --- | --- |
| `gcloud: command not found` | Öppna en ny terminal. Följ annars dag 11:s installationsguide och kör `gcloud --version`. |
| ADC saknas eller Google-kontot är fel | Kör `gcloud auth application-default login` med kontot du angav privat i Omniway. En redan satt `GOOGLE_APPLICATION_CREDENTIALS` kan ge en annan ADC-konfiguration företräde. Kontrollera med läraren utan att dela filen. |
| `bigquery.tables.getData` eller nekad läsning | Kontrollera ADC-kontot och be Marcus kontrollera läsrätten till `course_analytics`. |
| `bigquery.jobs.create` saknas | Be Marcus kontrollera rätten att köra frågejobb i `systementor-bigquery-lab`. |
| Fel om quota project eller `serviceusage.services.use` | Ett tidigare valt kvotprojekt kan följa med inloggningen. Ta upp feltypen med Marcus. |
| Tabell hittas inte eller platsen avviker | Kontrollera projekt, dataset, tabellnamn och `EU` med läraren. |
| Python hittar inte ett paket | Aktivera `.venv` och kör `python -m pip install -r requirements.txt`. Använd samma tolk för Streamlit och testkontrollen. |
| Streamlit visar inga data | Följ meddelandet på sidan, kontrollera TODO-stegen och kör `python -m pytest`. I molnläge kan du själv välja lokal data i `.env`. |
| Fel datakälla visas | Kontrollera `DATA_SOURCE` i `.env` och starta om appen. En terminalvariabel med samma namn har företräde. |
