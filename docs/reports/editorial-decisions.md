# Decisioni sulle 68 proposte editoriali

Revisione delegata del 24 dicembre 2026 sul testo di `2a3fd471`. Non attribuisce approvazioni retroattive al proprietario.

Gli ID identificano la [scheda originaria](proposal-sheet.md). La seconda decisione riguarda la richiesta storica nel [registro delle 43](claim-replacements-review.md). Il trattino indica che quella richiesta non esiste. Le due versioni possono differire. La formulazione finale prevale su entrambe.

Il [registro strutturato](editorial-decisions.json) conserva le frasi precedenti e le impronte. La [coda](claim-check-queue.json) conserva estratti, pagine, percorsi e SHA-256 delle prove. Le posizioni di coda sono riferimenti, non identificativi delle proposte.

Per le proposte 175, 177 e 182 sono stati esaminati GHGP-S3 §7.3 e cap. 11 e gli allegati II–IV del regolamento UE 2024/1364. La guida interna è distinta dalle prescrizioni. Per 183 e 187 resta in sospeso il riscontro diretto della clausola ISO a pagamento. Il corpus usa la formula pubblica dell’allegato III(a) e il §5.5 di GHGP-S3.

## 15 · applicata

Richiesta storica **-**. Il cap. 9 p. 63 richiede di indicare il criterio di consolidamento insieme al perimetro. Aggiunto il punto preciso.

**Coda 15** · [`corpus/01-scopes-boundaries-consolidation.md:41`](../../corpus/01-scopes-boundaries-consolidation.md#L41) · GHGP-CORP ch. 9, printed p. 63 (PDF p. 65)

> The Corporate Standard requires the consolidation approach to be disclosed together with the inventory. `[GHGP-CORP, ch. 9, p. 63]`

## 17 · corretta

Richiesta storica **accolta**. NGMN §2.2 p. 15 ammette di indicare la ripartizione e raccomanda la misurazione. Specificare i responsabili è un consiglio pratico.

**Coda 17** · [`corpus/01-scopes-boundaries-consolidation.md:65`](../../corpus/01-scopes-boundaries-consolidation.md#L65) · p. 15

> NGMN suggests including the split in the contract and providing for metering to support accurate reporting. `[NGMN-ESR, §2.2, p. 15]`

## 24 · corretta

Richiesta storica **respinta**. Il §5.4 p. 31 riguarda le categorie di una stessa impresa. Cambiare il rinvio senza limitare il soggetto non risolveva il problema.

**Coda 24** · [`corpus/02-scope3-categories.md:76`](../../corpus/02-scope3-categories.md#L76) · GHGP-S3 §5.4, printed p. 31 (PDF p. 33)

> **No double counting inside the inventory.** The Scope 3 categories are mutually exclusive for a given reporting company. `[GHGP-S3, §5.4, p. 31]`

## 26 · corretta

Richiesta storica **-**. L’appendice B p. 96 descrive il consumatore. La tabella 5.5(d) contempla anche la rivendita, perciò cade l’esclusiva.

**Coda 26** · [`corpus/02-scope3-categories.md:78`](../../corpus/02-scope3-categories.md#L78) · GHGP-S2 Appendix B p. 96 and GHGP-S3 Table 5.5 p. 41

> For an energy consumer, Category 3 includes upstream fuel extraction and processing and transmission and distribution losses, excluding emissions already counted in Scope 1 or 2. `[GHGP-S2, Appendix B, p. 96]` `[GHGP-S3, §5.5, Category 3]`

## 27 · corretta

Richiesta storica **accolta**. GHGP-S3 p. 51 esclude gli investimenti già negli Scope 1 e 2. PCAF p. 41 illustra separatamente il rapporto per azioni quotate e obbligazioni.

**Coda 27** · [`corpus/02-scope3-categories.md:80`](../../corpus/02-scope3-categories.md#L80) · GHGP-S3 Category 15 p. 51 and PCAF Part A p. 41

> **Category 15 covers investment emissions outside the investor's Scope 1 and 2.** For listed equity and corporate bonds, PCAF attributes emissions in proportion to the outstanding amount divided by the financed company's value. `[GHGP-S3, §5.5, Category 15]` `[PCAF, Part A, p. 41]`

## 30 · corretta

Richiesta storica **accolta**. Box 7.2 distingue gli indicatori. Tecnologia o area differenti valgono Fair, oltre dieci anni vale Poor per il tempo.

**Coda 30** · [`corpus/03-data-quality-uncertainty.md:31`](../../corpus/03-data-quality-uncertainty.md#L31) · GHGP-S3 §7.3, Box 7.2, printed p. 77 (PDF p. 79)

> A different technology or geographical area scores Fair for that indicator, while data more than ten years old score Poor for temporal representativeness. `[GHGP-S3, §7.3, Box 7.2, p. 77]`

## 32 · applicata

Richiesta storica **accolta**. I due fogli WTT indicano Scope 3. La precisazione di categoria richiederebbe un altro riferimento.

**Coda 32** · [`corpus/04-emission-factors.md:56`](../../corpus/04-emission-factors.md#L56) · worksheets `WTT- UK electricity` rows 4-7 and `WTT- fuels` rows 4-7

> These belong in Scope 3, not in the Scope 1 or Scope 2 totals. `[DESNZ-2026, "WTT- UK electricity" and "WTT- fuels" worksheets]`

## 33 · corretta

Richiesta storica **-**. La condizione del §1.5.1 riguarda i mercati che forniscono dati specifici mediante strumenti contrattuali. Sono richiesti due risultati identificati.

**Coda 33** · [`corpus/04-emission-factors.md:100`](../../corpus/04-emission-factors.md#L100) · GHGP-S2 §1.5.1, printed p. 8 (PDF p. 10)

> If any operations are in markets providing product- or supplier-specific data through contractual instruments, report and label both location-based and market-based Scope 2 results. `[GHGP-S2, §1.5.1, p. 8]`

## 43 · corretta

Richiesta storica **accolta**. Tabella 5.5(d) riguarda la generazione acquistata e rivenduta a utenti finali da utility o rivenditori. La sola presenza di inquilini non basta.

**Coda 43** · [`corpus/07-cat3-fuel-energy-related.md:26`](../../corpus/07-cat3-fuel-energy-related.md#L26) · GHGP-S3 §5.5 Category 3, Table 5.5, printed p. 41 (PDF p. 43)

> Generation of purchased electricity sold to end users by a utility company or energy retailer. `[GHGP-S3, §5.5, Category 3, Table 5.5 row d]`

## 46 · applicata

Richiesta storica **riformulata**. Il criterio 6 tratta l’uso di certificati nel fattore del fornitore. Ometto la prescrizione non dimostrata sulle perdite.

**Coda 46** · [`corpus/07-cat3-fuel-energy-related.md:79`](../../corpus/07-cat3-fuel-energy-related.md#L79) · GHGP-S2 §7.5, printed pp. 63-65 (PDF pp. 65-67)

> The supplier or utility should disclose whether and how certificates are used in the emission factor calculation. `[GHGP-S2, §7.5, criterion 6]`

## 51 · applicata

Richiesta storica **-**. NGMN p. 15 sostiene la clausola di ripartizione e la misurazione. Non ne deduco la scomparsa automatica delle emissioni.

**Coda 51** · [`corpus/08-other-upstream.md:112`](../../corpus/08-other-upstream.md#L112) · printed p. 15 (PDF p. 15)

> The split can be mentioned in the contract, and metering provisions are desirable for accurate reporting. `[NGMN-ESR, §2.2, p. 15]`

## 60 · applicata

Richiesta storica **accolta**. Il §2.3 riguarda unità funzionale e confine del servizio di rete. Tolta l’estensione alla rivendita di apparati.

**Coda 60** · [`corpus/10-cat11-use-of-sold-products.md:37`](../../corpus/10-cat11-use-of-sold-products.md#L37) · GHGP-ICT ch. 2, §2.3, printed pp. 2-5 and 2-7 (PDF pp. 43 and 45)

> The GHG Protocol ICT Sector Guidance treats a telecommunications network service as a product system with a functional unit and a defined boundary. `[GHGP-ICT, ch. 2, §2.3]`

## 67 · applicata

Richiesta storica **accolta**. GSMA p. 3 attribuisce alle rinnovabili il ruolo principale nel calo del 13%. Confermati connessioni +10% e traffico oltre quattro volte.

**Coda 67** · [`corpus/12-network-energy-efficiency.md:23`](../../corpus/12-network-energy-efficiency.md#L23) · printed p. 3 (PDF p. 5)

> Renewable energy was the main driver of the reduction; operational emissions fell 13% between 2019 and 2024 even as mobile connections rose 10% and data traffic more than quadrupled. `[GSMA-MNZ-2026, Executive summary, p. 3]`

## 69 · duplicata

Richiesta storica **-**. Stessa condizione di 33. La formula assoluta del capitolo 12 è sostituita dalla regola condizionata del §1.5.1.

**Coda 69** · [`corpus/12-network-energy-efficiency.md:83`](../../corpus/12-network-energy-efficiency.md#L83) · GHGP-S2 §1.5.1, printed p. 8 (PDF p. 10)

> If any operations are in markets providing product- or supplier-specific data through contractual instruments, report and label both location-based and market-based Scope 2 results. `[GHGP-S2, §1.5.1, p. 8]`

## 72 · applicata

Richiesta storica **accolta**. Il criterio 8 richiede di segnalare l’assenza del fattore rettificato e il possibile doppio conteggio.

**Coda 72** · [`corpus/13-renewables-self-generation.md:58`](../../corpus/13-renewables-self-generation.md#L58) · GHGP-S2 §7.5, criterion 8, printed p. 65 (PDF p. 67)

> If a residual mix is not available, companies shall disclose that an adjusted emissions factor is not available or has not been estimated, and this may result in double counting between electricity consumers. `[GHGP-S2, §7.5, criterion 8]`

## 73 · corretta

Richiesta storica **-**. Le pp. 38–39 distinguono acquisti e beni capitali secondo la contabilità. Il Box 5.4 colloca le emissioni nell’anno di acquisizione.

**Coda 73** · [`corpus/13-renewables-self-generation.md:68`](../../corpus/13-renewables-self-generation.md#L68) · GHGP-S3 pp. 38–39, Box 5.4

> For capital goods, recognise the full cradle-to-gate emissions in Category 2 in the year of acquisition. `[GHGP-S3, §5.5, Categories 1-2, Box 5.4]`

## 74 · applicata

Richiesta storica **respinta**. GSMA confronta il 10% con il 24%. Aggiungere una seconda fonte non rende la misura location-based una descrizione fisica esaustiva.

**Coda 74** · [`corpus/13-renewables-self-generation.md:82`](../../corpus/13-renewables-self-generation.md#L82) · printed p. 3 (PDF p. 5)

> The share of operators' electricity from renewables has more than doubled from 10% in 2019 to 24% in 2024; renewable energy continues to be the main driver of emission reductions. `[GSMA-MNZ-2026, Executive summary, p. 3]`

## 77 · già applicata

Richiesta storica **-**. Le tabelle 29–30 sono sulla pagina stampata 20. I due intervalli e la diversa base temporale coincidono già.

**Coda 77** · [`corpus/14-circular-economy.md:66`](../../corpus/14-circular-economy.md#L66) · ITU-T L.1024 printed p. 20 (PDF p. 26)

> ITU-T L.1024 estimates that extending the lifetime of desktops, laptops and Wi-Fi modems by five years could avoid 80–160 MtCO2e globally, and that reusing all Wi-Fi modems produced could avoid around 10–20 MtCO2e per year. `[ITU-L1024, Tables 29-30, p. 20]`

## 81 · corretta

Richiesta storica **accolta**. C23 della V1.3.2 p. 40 consente la quota di spesa solo se la percentuale di emissioni non è disponibile.

**Coda 81** · [`corpus/15-supplier-engagement.md:101`](../../corpus/15-supplier-engagement.md#L101) · SBTi Corporate Net-Zero Standard V1.3.2, C23, printed p. 40 (PDF p. 40)

> Under SBTi V1.3.2, a near-term supplier or customer engagement target must state the percentage of relevant emissions covered or, if unavailable, the percentage of annual procurement spend covered. `[SBTI-CNZS, C23, p. 40]`

## 83 · corretta

Richiesta storica **riformulata**. Tre quarti è una media settoriale GSMA. Il superamento della soglia va accertato sul singolo inventario.

**Coda 83** · [`corpus/16-target-setting-sbti.md:50`](../../corpus/16-target-setting-sbti.md#L50) · printed p. 3 (PDF p. 5)

> GSMA estimates that Scope 3 accounts for about three quarters of the industry's footprint. `[GSMA-MNZ-2026, Executive summary, p. 3]`

## 86 · già applicata

Richiesta storica **-**. La guida di giugno 2025 p. 2 conferma il passaggio nel 2024. La variante possessiva è equivalente.

**Coda 86** · [`corpus/17-transition-plan-frameworks.md:32`](../../corpus/17-transition-plan-frameworks.md#L32) · IFRS S2 June 2025 guidance, p. 2 (PDF p. 2)

> The IFRS Foundation assumed responsibility for the TPT's disclosure-specific materials in 2024. `[IFRS-S2, June 2025 guidance, p. 2]`

## 87 · applicata

Richiesta storica **riformulata**. Il paragrafo 14(a)(iv) p. 9 copre il piano esistente, ipotesi e dipendenze. Il riferimento TPT non è necessario per questa regola.

**Coda 87** · [`corpus/17-transition-plan-frameworks.md:54`](../../corpus/17-transition-plan-frameworks.md#L54) · IFRS S2 para. 14(a)(iv), printed p. 9 (PDF p. 10)

> The standard requires disclosure of any climate-related transition plan the entity has, including key assumptions and dependencies. `[IFRS-S2, para. 14(a)(iv), p. 9]`

## 88 · applicata

Richiesta storica **-**. La guida p. 2 dichiara il debito verso i materiali TPT. Evitata l’ulteriore generalizzazione sull’adattamento globale.

**Coda 88** · [`corpus/17-transition-plan-frameworks.md:56`](../../corpus/17-transition-plan-frameworks.md#L56) · IFRS S2 June 2025 guidance, p. 2

> The guidance builds on the TPT disclosure materials. `[IFRS-S2, June 2025 guidance, p. 2]`

## 91 · corretta

Richiesta storica **accolta**. Il §8.8.5 avverte sul totale settoriale comprensivo di Scope 3. Non autorizza una somma automatica delle reti.

**Coda 91** · [`corpus/19-measurement-workflow.md:100`](../../corpus/19-measurement-workflow.md#L100) · ITU-L1420 §8.8.5, p. 16

> ITU-T L.1420 warns that aggregating reported emissions including Scope 3 cannot give an accurate sector total. `[ITU-L1420, §8.8.5]`

## 94 · duplicata

Richiesta storica **-**. Come 33, il §1.5.1 contiene la condizione di mercato. Uniformata anche la ricetta di calcolo.

**Coda 94** · [`corpus/20-calculation-recipes.md:44`](../../corpus/20-calculation-recipes.md#L44) · GHGP-S2 §1.5.1, printed p. 8 (PDF p. 10)

> If any operations are in markets providing product- or supplier-specific data through contractual instruments, report and label both location-based and market-based Scope 2 results. `[GHGP-S2, §1.5.1, p. 8]`

## 100 · corretta

Richiesta storica **-**. IHS pp. 4 e 31 distinguono torri a fine anno, energia del gruppo e diesel. 3.833.903 / 37.590 arrotonda a 102,0, calcolo redazionale.

**Coda 100** · [`corpus/20-calculation-recipes.md:134`](../../corpus/20-calculation-recipes.md#L134) · IHS pp. 4 and 31

> IHS Towers reports **3,833,903 MWh** of energy consumption in 2025, including **3,426,268 MWh** of tower diesel, and **37,590 towers** at year end, giving **102.0 MWh per tower** by our division of those figures `[IHS-2025, p. 4; p. 31]`.

## 101 · corretta

Richiesta storica **accolta**. American Tower nota 4 distingue la Categoria 13. Cellnex p. 97 misura energia degli apparati e IHS p. 31 il diesel. Non attribuisco proprietà o utenze.

**Coda 101** · [`corpus/20-calculation-recipes.md:138`](../../corpus/20-calculation-recipes.md#L138) · Cellnex p. 97, IHS p. 31, American Tower supplement p. 2 (note 4)

> American Tower excludes customer equipment energy from its Scope 1 and 2 inventory and reports it in Category 13 `[AMERICAN-TOWER-2025, p. 2, note 4]`, Cellnex defines its Tower Energy Efficiency Index as total site energy divided by telecom equipment energy `[CELLNEX-2025, p. 97]`, and IHS lists diesel used at towers separately `[IHS-2025, p. 31]`.

## 102 · corretta

Richiesta storica **accolta**. PCAF §5.3 p. 67 definisce il denominatore come capitale proprio più debito del progetto. Il costo totale non è la definizione.

**Coda 102** · [`corpus/20-calculation-recipes.md:166`](../../corpus/20-calculation-recipes.md#L166) · p. 43 for the general attribution factor; §5.3, p. 67 for project finance

> For project finance, divide the institution's outstanding amount by the financed project's total equity and debt. `[PCAF, Part A, §5.3, p. 67]`

## 107 · corretta

Richiesta storica **accolta**. Art. 5(1) distingue il 19 marzo 2027 per gli artt. 1–3 e il 26 luglio 2028 per l’art. 4.

**Coda 107** · [`corpus/22-csrd-esrs-2026.md:36`](../../corpus/22-csrd-esrs-2026.md#L36) · Art. 5(1), p. 35 (PDF p. 35); Article 4 has a later deadline of 26 July 2028

> Member States must transpose Articles 1–3 by 19 March 2027 and Article 4 by 26 July 2028 `[CSRD-2026-470, Art. 5(1)]`.

## 108 · già applicata

Richiesta storica **accolta**. Il considerando 31 è già indicato per l’esercizio che inizia dal 1 gennaio 2027.

**Coda 108** · [`corpus/22-csrd-esrs-2026.md:36`](../../corpus/22-csrd-esrs-2026.md#L36) · CSRD-2026-470 recital 31, p. 8; Art. 5(2) of this Directive is the transposition clause

> The new scope applies to financial years beginning on or after 1 January 2027 `[CSRD-2026-470, recital 31]`.

## 123 · corretta

Richiesta storica **-**. ESRS E1-8 30(a)(ii) e AR 23(b) richiedono entrambi i valori e le informazioni necessarie sugli strumenti. Non è un duplicato del solo §1.5.1.

**Coda 123** · [`corpus/22-csrd-esrs-2026.md:81`](../../corpus/22-csrd-esrs-2026.md#L81) · ESRS E1-8, para. 30(a)(ii), p. 72 (PDF p. 72); AR 23, p. 74 (PDF p. 74); GHGP-S2 §1.5.1, printed p. 8 (PDF p. 10); §7.4-7.5, printed pp. 62-63 (PDF pp. 64-65)

> Report both gross Scope 2 figures and provide the information on contractual instruments needed to understand the market-based result `[ESRS-2026-1563, ESRS E1-8, para. 30(a)(ii); AR 23(b)]` `[GHGP-S2, §1.5.1, p. 8; §7.5, pp. 63-65]`.

## 124 · corretta

Richiesta storica **accolta**. AR 24(e) distingue aggiornamento annuale con dati correnti e inventario completo triennale o per eventi significativi. AR 24(f) riguarda PCAF.

**Coda 124** · [`corpus/22-csrd-esrs-2026.md:83`](../../corpus/22-csrd-esrs-2026.md#L83) · ESRS E1-8, AR 24(e), printed p. 74 (PDF p. 74); AR 24(f) is the PCAF option

> Update each significant category annually using current activity data and refresh the full inventory at least every three years or when a significant event or change in circumstances occurs `[ESRS-2026-1563, ESRS E1-8, AR 24(e)]`.

## 125 · corretta

Richiesta storica **-**. Paragrafo 30 e GDR-M 49(a) distinguono emissioni per categoria, metodi e fonti. Evitata una prescrizione autonoma sulla descrizione dello screening.

**Coda 125** · [`corpus/22-csrd-esrs-2026.md:83`](../../corpus/22-csrd-esrs-2026.md#L83) · ESRS E1-8 p. 72, ESRS 2 GDR-M p. 51

> The undertaking discloses gross emissions for each significant category and the calculation methods and data sources used `[ESRS-2026-1563, ESRS E1-8, para. 30(a)(iii); AR 24(b)-(d); ESRS 2 GDR-M, para. 49(a)]` `[GHGP-S3, ch. 5]`.

## 128 · corretta

Richiesta storica **accolta**. AR 24(c) richiede di identificare e comunicare categorie significative in base a grandezza e altri criteri, fra cui spesa e influenza.

**Coda 128** · [`corpus/22-csrd-esrs-2026.md:91`](../../corpus/22-csrd-esrs-2026.md#L91) · ESRS E1-8, AR 24(c), printed p. 74 (PDF p. 74); ESRS 2 GDR-M, para. 49(a), printed p. 51 (PDF p. 51)

> The undertaking identifies and discloses its significant Scope 3 categories based on estimated emissions and other criteria such as spend, influence or stakeholder views `[ESRS-2026-1563, ESRS E1-8, AR 24(c)]`.

## 129 · corretta

Richiesta storica **accolta**. AR 24(e) prescrive dati di attività correnti. GDR-M 49(a) precisa quando esporre metodologia di stima, ipotesi e limiti.

**Coda 129** · [`corpus/22-csrd-esrs-2026.md:93`](../../corpus/22-csrd-esrs-2026.md#L93) · ESRS E1-8, AR 24(e), printed p. 74 (PDF p. 74); ESRS 2 GDR-M, para. 49(a), printed p. 51 (PDF p. 51)

> Use current activity data for annual updates and, where relevant, disclose the estimation method, significant assumptions and limitations `[ESRS-2026-1563, ESRS E1-8, AR 24(e); ESRS 2 GDR-M, para. 49(a)]`.

## 130 · corretta

Richiesta storica **accolta**. ESRS 1 §123 impone la spiegazione se mancano informazioni necessarie nei primi tre esercizi soggetti alla rendicontazione.

**Coda 130** · [`corpus/22-csrd-esrs-2026.md:95`](../../corpus/22-csrd-esrs-2026.md#L95) · ESRS 1, para. 123, p. 29 (PDF p. 29)

> If necessary value-chain information is unavailable during the first three financial years subject to reporting requirements, the undertaking must explain its efforts to obtain it, why those efforts fell short and how it plans to obtain the information `[ESRS-2026-1563, ESRS 1, para. 123]`.

## 138 · corretta

Richiesta storica **accolta**. AR 19 ammette controllo finanziario, quota di partecipazione e controllo operativo. Non vi attribuisco un obbligo generale di documentare deroghe.

**Coda 138** · [`corpus/22-csrd-esrs-2026.md:122`](../../corpus/22-csrd-esrs-2026.md#L122) · ESRS E1-8 AR 19, p. 73 (PDF p. 73)

> The reporting boundary corresponds to financial control, with equity share and operational control permitted as alternatives `[ESRS-2026-1563, ESRS E1-8, AR 19]`.

## 139 · corretta

Richiesta storica **accolta**. Paragrafo 30 e AR 23(b) coprono i due valori lordi e le informazioni sugli strumenti necessarie alla comprensione del valore market-based.

**Coda 139** · [`corpus/22-csrd-esrs-2026.md:123`](../../corpus/22-csrd-esrs-2026.md#L123) · ESRS E1-8 pp. 72 and 74

> **Scope 2 dual reporting.** Check both gross results and the contractual instrument information needed to understand the market-based figure `[ESRS-2026-1563, ESRS E1-8, para. 30(a)(ii); AR 23(b)]`.

## 149 · corretta

Richiesta storica **-**. E1-6 §24(a) precisa quali quote e ambiti indicare per obiettivi combinati. Evitato di attribuire a quel solo paragrafo il contenuto di AR 14.

**Coda 149** · [`corpus/23-esrs-e1-1-transition-plan.md:50`](../../corpus/23-esrs-e1-1-transition-plan.md#L50) · ESRS E1-6 paras. 23-24, p. 68 (PDF p. 68)

> E1-6 requires disclosure of the emissions reduction targets set and, for combined targets, the scopes included and each scope's share `[ESRS-2026-1563, ESRS E1-6, paras. 23-24]`.

## 157 · corretta

Richiesta storica **accolta**. E1-1 §12(a) elenca leve, azioni, investimenti e finanziamenti. Le tappe sono un elemento del modello TPT.

**Coda 157** · [`corpus/23-esrs-e1-1-transition-plan.md:96`](../../corpus/23-esrs-e1-1-transition-plan.md#L96) · ESRS E1-1 §12(a) p. 64 and TPT §1.1(e) PDF p. 22

> E1-1 identifies decarbonisation levers, key actions, investments and funding `[ESRS-2026-1563, ESRS E1-1, para. 12(a)]`, while the treatment of implementation milestones draws on the TPT framework `[TPT, §1.1(e), PDF p. 22]`.

## 162 · già applicata

Richiesta storica **-**. Le due frasi coincidono. Il §5.5 p. 38 copre il servizio acquistato dal cliente, distinto dall’uso dei prodotti venduti.

**Coda 162** · [`corpus/24-data-centres-ai-demand.md:27`](../../corpus/24-data-centres-ai-demand.md#L27) · GHGP-S3 §5.5 Category 1, printed p. 38 (PDF p. 40); Category 11, printed p. 48 (PDF p. 50), is the provider-side view

> The customer's purchase of that service is Category 1. `[GHGP-S3, §5.5, Category 1]`

## 165 · corretta

Richiesta storica **accolta**. Le due versioni della scheda coincidono. Gli allegati II e III definiscono energia IT e indicatori. L’utilizzo rimane un consiglio operativo.

**Coda 165** · [`corpus/24-data-centres-ai-demand.md:49`](../../corpus/24-data-centres-ai-demand.md#L49) · EU-DC-2024 Annex II pp. 8–9, Annex III p. 15

> Annex II specifies IT energy and Annex III defines PUE, water usage effectiveness (WUE), the energy reuse factor (ERF) and the renewable energy factor (REF). `[EU-DC-2024, Annex II]` `[EU-DC-2024, Annex III]`

## 166 · corretta

Richiesta storica **accolta**. La guida p. 12 raccomanda di descrivere caratteristiche e certificazioni. Non le attribuisco una regola generale sul perimetro dello strumento.

**Coda 166** · [`corpus/24-data-centres-ai-demand.md:51`](../../corpus/24-data-centres-ai-demand.md#L51) · GHGP-S2 p. 12 (PDF p. 14)

> Companies should disclose key features of contractual instruments, including certification labels where relevant. `[GHGP-S2, p. 12]`

## 167 · corretta

Richiesta storica **accolta**. La tabella 5.5 classifica gli acquisti energetici. Eliminato il giudizio sulla frequenza delle omissioni.

**Coda 167** · [`corpus/24-data-centres-ai-demand.md:53`](../../corpus/24-data-centres-ai-demand.md#L53) · GHGP-S3 Table 5.5 p. 41

> Category 3 includes upstream fuel emissions and transmission and distribution losses outside Scopes 1 and 2. `[GHGP-S3, §5.5, Category 3, Table 5.5]`

## 168 · obsoleta

Richiesta storica **-**. Entrata e uscita coincidevano. Il corpus rinvia già al Box 5.4 pertinente, non al 5.3 della proposta.

**Coda 168** · [`corpus/24-data-centres-ai-demand.md:57`](../../corpus/24-data-centres-ai-demand.md#L57) · GHGP-S3 Box 5.4, printed p. 39 (PDF p. 41)

> The GHG Protocol does not permit depreciating those emissions over the asset's useful life; the emissions are counted once, in the year of acquisition. `[GHGP-S3, §5.5, Category 2, Box 5.4]`

## 169 · corretta

Richiesta storica **accolta**. Il §5.5 p. 38 esclude dalla Categoria 1 quanto ricade nelle altre categorie a monte. Confrontare la PCF con il servizio è un consiglio.

**Coda 169** · [`corpus/24-data-centres-ai-demand.md:59`](../../corpus/24-data-centres-ai-demand.md#L59) · GHGP-S3 §5.5 p. 38

> Category 1 covers upstream emissions of purchased goods and services outside Categories 2–8. `[GHGP-S3, §5.5, Category 1, p. 38]`

## 172 · corretta

Richiesta storica **accolta**. §7.3 e §11.1 richiedono tipi, fonti, qualità e quota calcolata da dati dei partner per categoria.

**Coda 172** · [`corpus/24-data-centres-ai-demand.md:67`](../../corpus/24-data-centres-ai-demand.md#L67) · GHGP-S3 pp. 75 and 119

> For each category, describe data types, sources and quality and report the share of emissions calculated using supplier or other value-chain partner data. `[GHGP-S3, §7.3, p. 75; §11.1, p. 119]`

## 173 · corretta

Richiesta storica **riformulata**. Il §2.3 tratta unità funzionale e confine. Sostituita la previsione di un doppio conteggio automatico con questa indicazione.

**Coda 173** · [`corpus/24-data-centres-ai-demand.md:69`](../../corpus/24-data-centres-ai-demand.md#L69) · GHGP-ICT ch. 2, §2.3, printed pp. 2-7 to 2-9 (PDF pp. 45-47)

> For a telecommunications network service, define the functional unit and inventory boundary. `[GHGP-ICT, ch. 2, §2.3]`

## 175 · corretta

Richiesta storica **riformulata**. L’allegato II elenca grandezze energetiche. La richiesta al fornitore è operativa. GHGP-S3 §11.1 richiede comunque di descrivere i metodi di allocazione per categoria.

**Coda 175** · [`corpus/24-data-centres-ai-demand.md:75`](../../corpus/24-data-centres-ai-demand.md#L75) · EU-DC-2024 Annex II pp. 8–9

> The EU data-centre indicators include total energy consumption and IT equipment energy. `[EU-DC-2024, Annex II]`

## 177 · corretta

Richiesta storica **riformulata**. §7.3 p. 75 elenca cinque dimensioni di qualità. Le ipotesi per confronti AI sono consigli interni, senza conclusioni universali sulle metriche.

**Coda 177** · [`corpus/24-data-centres-ai-demand.md:79`](../../corpus/24-data-centres-ai-demand.md#L79) · GHGP-S3 §7.3 p. 75

> The Scope 3 data quality indicators address technology, time, geography, completeness and reliability. `[GHGP-S3, §7.3, p. 75]`

## 179 · corretta

Richiesta storica **-**. AR 24(g) p. 74 riguarda servizi acquistati, ove applicabile. La sola proprietà non classifica tutti i consumi o gli apparati.

**Coda 179** · [`corpus/24-data-centres-ai-demand.md:85`](../../corpus/24-data-centres-ai-demand.md#L85) · ESRS E1-8 AR 24(g) p. 74

> Where applicable, disclose emissions from purchased cloud computing and data-centre services as a subset of Scope 3 Category 1 `[ESRS-2026-1563, ESRS E1-8, AR 24(g)]`.

## 182 · corretta

Richiesta storica **riformulata**. §11.1 p. 119 richiede metodi e ipotesi per categoria. Hardware, vita utile e distinzione addestramento/inferenza sono consigli. L’allegato IV riguarda dati aggregati.

**Coda 182** · [`corpus/24-data-centres-ai-demand.md:87`](../../corpus/24-data-centres-ai-demand.md#L87) · GHGP-S3 §11.1 p. 119

> For each Scope 3 category, the GHG Protocol requires a description of the methodologies, allocation methods and assumptions used to calculate emissions. `[GHGP-S3, §11.1, p. 119]`

## 183 · corretta

Richiesta storica **-**. L’allegato III(a) definisce EDC/EIT. Il solo rapporto non determina intensità carbonica o emissioni incorporate. Resta da verificare il rinvio ISO.

**PENDING** — ISO-IEC-30134-2 §3.1.2

**Coda 183** · [`corpus/24-data-centres-ai-demand.md:91`](../../corpus/24-data-centres-ai-demand.md#L91) · EU-DC-2024 Annex III(a) p. 15

> The EU formula divides total data-centre energy by IT equipment energy, so the ratio alone cannot determine grid carbon intensity or embodied emissions. `[EU-DC-2024, Annex III(a)]`

## 184 · corretta

Richiesta storica **riformulata**. Il Box 5.4 registra una volta l’acquisto. Una vita utile più lunga non ripartisce le emissioni nell’inventario.

**Coda 184** · [`corpus/24-data-centres-ai-demand.md:93`](../../corpus/24-data-centres-ai-demand.md#L93) · GHGP-S3 Box 5.4 p. 39

> Extending hardware life does not spread its Category 2 footprint over additional years because capital goods are accounted for in the year of acquisition. `[GHGP-S3, §5.5, Category 2, Box 5.4]`

## 185 · corretta

Richiesta storica **accolta**. Il §7.5 sostiene i criteri per gli strumenti contrattuali. Non deduco prescrizioni su materiali da costruzione o PCF.

**Coda 185** · [`corpus/24-data-centres-ai-demand.md:95`](../../corpus/24-data-centres-ai-demand.md#L95) · GHGP-S2 §7.1 p. 60, Table 7.1

> For electricity procurement, check that contractual instruments used for market-based Scope 2 accounting meet the Scope 2 quality criteria. `[GHGP-S2, §7.1, Table 7.1]`

## 186 · corretta

Richiesta storica **riformulata**. Il criterio 8 documenta il rischio di doppio conteggio. La formula PUE non dimostra diffusione o frequenza di errori.

**Coda 186** · [`corpus/24-data-centres-ai-demand.md:97`](../../corpus/24-data-centres-ai-demand.md#L97) · GHGP-S2 §7.5 p. 65

> If a residual mix is unavailable, disclose the lack of an adjusted factor and the resulting risk of double counting. `[GHGP-S2, §7.5, criterion 8]`

## 187 · corretta

Richiesta storica **riformulata**. GHGP-S3 pp. 39–41 distingue beni acquisiti e filiera energetica. EDC include combustibili, quindi non vale come elettricità acquistata. Nessun ammortamento. Rinvio ISO in sospeso.

**PENDING** — ISO-IEC-30134-2 §3.1.2

**Coda 187** · [`corpus/24-data-centres-ai-demand.md:101`](../../corpus/24-data-centres-ai-demand.md#L101) · GHGP-S3 §5.5, Category 2, printed p. 39 (PDF p. 41); Category 3, printed p. 41 (PDF p. 43)

> Category 2 covers cradle-to-gate emissions of capital goods acquired during the year, while Category 3 covers fuel- and energy-related emissions outside Scopes 1 and 2. `[GHGP-S3, §5.5, Categories 2-3, Table 5.5]`

## 200 · respinta

Richiesta storica **-**. Il documento è Telefónica. Le cinque categorie a p. 113 sommano 1.970.583 e la Categoria 15 a p. 114 aggiunge 35.060. Totale derivato 2.005.643. Rifiutato il rinvio a Orange.

**Coda 200** · [`corpus/reference/company-data-cards.md:150`](../../corpus/reference/company-data-cards.md#L150) · TELEFONICA-AR-2023 pp. 113–114

> The 2023 headline excludes Category 15 (35,060 tCO2e); including it gives 2,005,643 tCO2e (D) [TELEFONICA-AR-2023, pp. 113-114].

## 201 · corretta

Richiesta storica **-**. Orange URD p. 381 esclude Orange Energia dal 100% del fatturato consolidato. Conservata la chiave bibliografica registrata.

**Coda 201** · [`corpus/reference/company-data-cards.md:160`](../../corpus/reference/company-data-cards.md#L160) · ORANGE-URD-2025 p. 381 (PDF p. 383)

> Scope 3 coverage is 100% of consolidated 2025 revenue except for Orange Energia, divested in 2025. [ORANGE-URD-2025, p. 381]

## 202 · corretta

Richiesta storica **-**. La tabella Orange p. 381 conferma il 79% di dati primari. Circoscritto il rinvio con la chiave URD registrata.

**Coda 202** · [`corpus/reference/company-data-cards.md:162`](../../corpus/reference/company-data-cards.md#L162) · ORANGE-URD-2025 E1-6 table, printed p. 381 (PDF p. 383)

> The 2025 report says 79% of Scope 3 was calculated with primary data. [ORANGE-URD-2025, p. 381]

## 215 · corretta

Richiesta storica **-**. L’art. 3 del regolamento ESRS, non quello della direttiva CSRD, stabilisce la decorrenza. Tolte le dichiarazioni di conformità non provate da questo articolo.

**Coda 215** · [`corpus/reference/company-data-cards.md:200`](../../corpus/reference/company-data-cards.md#L200) · ESRS-2026-1563 Art. 3 p. 3

> The revised ESRS apply to financial years beginning on or after 1 January 2027 `[ESRS-2026-1563, Art. 3]`.

## 219 · corretta

Richiesta storica **accolta**. TIM p. 193 indica otto categorie aggiunte e rettifiche ai dati 2024. Non prova che le altre cinque siano rimaste invariate.

**Coda 219** · [`corpus/reference/company-data-cards.md:202`](../../corpus/reference/company-data-cards.md#L202) · TIM-AR-2025 printed p. 193 (PDF p. 193)

> TIM adjusted the 2024 data and included eight previously unpublished categories (4, 5, 6, 7, 9, 13, 14 and 15). [TIM-AR-2025, p. 193]

## 245 · corretta

Richiesta storica **accolta**. Equinix p. 3 spiega gli scostamenti con l’aggiornamento del perimetro senza datarlo. Corretta anche la ripetizione a riga 347.

**Coda 245** · [`corpus/reference/company-data-cards.md:290`](../../corpus/reference/company-data-cards.md#L290) · Equinix p. 3

> The page states: "Due to rounding, some of the totals and breakouts may differ." The company updated its GHG boundary, and the resulting adjustments explain the minor discrepancies between current figures and historical values. [EQUINIX-2025, p. 3]

**Coda 330** · [`corpus/reference/company-data-cards.md:347`](../../corpus/reference/company-data-cards.md#L347) · Equinix p. 3

> Equinix states: "Due to rounding, some of the totals and breakouts may differ." The company updated its GHG boundary. [EQUINIX-2025, p. 3]

## 254 · corretta

Richiesta storica **-**. Il §5.5 p. 39 fornisce esempi generali. Gli apparati capitalizzati sono un’applicazione al settore.

**Coda 254** · [`corpus/reference/glossary.md:31`](../../corpus/reference/glossary.md#L31) · GHGP-S3 printed p. 39 (PDF p. 41), §5.5 Category 2

> Examples for telecom operators include capitalised network equipment, buildings and vehicles. `[GHGP-S3, §5.5, Category 2, p. 39]`

## 261 · corretta

Richiesta storica **respinta**. La guida di calcolo pp. 14–15 conferma che l’emendamento richiede NF3. Il testo originario sui sei gas non dimostra facoltatività attuale.

**Coda 301** · [`corpus/reference/glossary.md:59`](../../corpus/reference/glossary.md#L59) · GHGP-CORP Introduction p. 3 and GHGP-S3-GUIDE pp. 14–15

> The original six gases or groups were carbon dioxide (CO2), methane (CH4), nitrous oxide (N2O), hydrofluorocarbons (HFCs), perfluorocarbons (PFCs) and sulphur hexafluoride (SF6), and the amended Scope 3 requirements also include nitrogen trifluoride (NF3). `[GHGP-CORP, Introduction, p. 3]` `[GHGP-S3-GUIDE, Introduction, pp. 14-15]`

## 264 · corretta

Richiesta storica **accolta**. Il §5.4 p. 31 consente esclusioni di attività dal minimo se dichiarate e giustificate. Non estendo l’eccezione a esclusioni arbitrarie.

**Coda 263** · [`corpus/reference/glossary.md:67`](../../corpus/reference/glossary.md#L67) · GHGP-S3 §5.4, printed pp. 31-32 (PDF pp. 33-34)

> Companies may include optional activities and must disclose and justify any exclusion from the minimum boundary. `[GHGP-S3, §5.4, p. 31]`

## 275 · corretta

Richiesta storica **-**. Box 1.1 p. 22 distingue specificità e accuratezza. Non deduco una particolare causa. La coda 313 ripete 274, mentre 275 tratta un’altra frase.

**Coda 274** · [`corpus/03-data-quality-uncertainty.md:51`](../../corpus/03-data-quality-uncertainty.md#L51) · Box [1.1], printed p. 22 (PDF p. 22)

> Supplier-specific data can be less accurate than industry averages for a particular product. `[GHGP-S3-GUIDE, Box 1.1, p. 22]`

**Coda 313** · [`corpus/03-data-quality-uncertainty.md:51`](../../corpus/03-data-quality-uncertainty.md#L51) · Box [1.1], printed p. 22 (PDF p. 22)

> Supplier-specific data can be less accurate than industry averages for a particular product. `[GHGP-S3-GUIDE, Box 1.1, p. 22]`

## 278 · corretta

Richiesta storica **-**. GSMA indica un obiettivo 2030 per dispositivi usati raccolti tramite operatori. Tolto l’obbligo generalizzato sul riciclo controllato.

**Coda 277** · [`corpus/14-circular-economy.md:47`](../../corpus/14-circular-economy.md#L47) · GSMA-CIRC, Targets, PDF p. 2

> The 2030 target is for **100%** of used mobile devices collected through operator take-back schemes to be repaired, reused or recycled. `[GSMA-CIRC, "Targets"]`
