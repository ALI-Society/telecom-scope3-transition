# Revisione scientifico-editoriale del 24 dicembre 2026

Base del confronto `2a3fd47122a6f85c907c788cf36e16bf15c956a1`. La revisione
riguarda il branch `fix/verification-integrity`. Le decisioni sono delegate,
senza attribuire al proprietario approvazioni precedenti.

Il [registro delle 68 decisioni](../docs/reports/editorial-decisions.md)
riporta motivazione, posizione, testo finale e fonte. Il corrispondente
[JSON](../docs/reports/editorial-decisions.json) lega ogni versione alla
[coda delle prove](../docs/reports/claim-check-queue.json) mediante SHA-256.
Il testo della proposta, il riepilogo storico e la sezione dettagliata sono
controllati separatamente. Per riprodurre il confronto originale si può
consultare la base con `git show 2a3fd471:docs/reports/proposal-sheet.md`.

## Esito

| Insieme | Esito |
|---|---|
| 68 proposte | 50 corrette, 10 applicate letteralmente, 4 già applicate, 2 duplicate, 1 obsoleta, 1 respinta |
| 43 richieste precedenti | 30 accolte nel merito, 10 riformulate, 3 respinte (24, 74, 261) |
| Coda | 70 record collegati e riesaminati su 335 registrati. Le altre 265 valutazioni sono invariate |
| Fonti | Controllate le impronte dei 26 file citati dalle valutazioni riesaminate. Le due attribuzioni ISO rimangono in sospeso |

La coda distingue 328 riscontri positivi, 2 ripetizioni coperte dalla
voce 33, 4 affermazioni eccessive e 1 priva di sostegno. Le 337 frasi
della coda e le 335 verifiche registrate sono insiemi diversi. Una
corrispondenza testuale non dimostra da sola l'interpretazione di una fonte.

Le proposte 261, 264, 275 e 278 puntano rispettivamente alle voci 301,
263, 274 con duplicato 313 e 277. La proposta 245 copre anche la
ripetizione 330. Le voci 69 e 94 ripetono la 33 sulle condizioni della
doppia rendicontazione. La 31 riguarda esclusioni Scope 3. La 123 richiede
un esame ESRS autonomo. Gli identificativi storici restano invariati.

## Riscontri determinanti

- [Capitolo 12, riga 23](../corpus/12-network-energy-efficiency.md#L23).
  GSMA 2026 p. 3 attribuisce alle rinnovabili il ruolo principale nella
  riduzione. Il testo conserva i dati sulle emissioni, connessioni e traffico.
- [Ricette, righe 134–166](../corpus/20-calculation-recipes.md#L134).
  Il rapporto IHS separa consistenza a fine anno (p. 4) e consumi (p. 31).
  La media è un calcolo redazionale. La prova di cr-69 ora cita la riga
  del diesel, distinta dal totale. PCAF §5.3 p. 67 usa debito e capitale
  proprio del progetto al denominatore.
- [Capitolo 22, riga 36](../corpus/22-csrd-esrs-2026.md#L36).
  L'articolo 5(1) della direttiva 2026/470 distingue due scadenze.
  Per 138, 139, 149, 157, 179 e 215 il vecchio file ESRS conteneva un
  messaggio di errore. Il PDF `.verify/lotto10/api-esrs.pdf` della Gazzetta
  ufficiale contiene 163 pagine. Riscontri alle pp. 73, 72–74, 68, 64, 74 e 3.
- [Capitolo 24, righe 75–101](../corpus/24-data-centres-ai-demand.md#L75).
  Per 175, 177 e 182 le indicazioni operative sono distinte dagli obblighi.
  GHGP-S3 §11.1 p. 119 richiede metodi di allocazione e ipotesi per categoria.
  ESRS AR 24(g) riguarda i servizi acquistati ove applicabile.
  Per 183 e 187 la [norma UE pubblica](https://eur-lex.europa.eu/eli/reg_del/2024/1364/oj/eng)
  distingue energia complessiva ed energia IT (allegato II, pp. 8–9) e
  definisce EDC/EIT (III, p. 15). EDC include combustibili. Il Box 5.4
  esclude l'ammortamento delle emissioni dei beni capitali. Questa revisione
  copre anche il rimando di catalogo a riga 43 e il [registro a riga 224](../corpus/reference/verification.md#L224).
  Il testo ISO/IEC 30134-2:2026 §3.1.2 richiede accesso legittimo. Non è stato
  acquisito. La formula UE non è una verifica di quella clausola.
- [Schede aziendali, righe 150–162](../corpus/reference/company-data-cards.md#L150).
  La proposta 200 scambiava Telefónica con Orange. La somma delle cinque
  categorie è 1.970.583 tCO2e. Aggiungendo 35.060 si ottengono 2.005.643.
  Su Orange p. 381 il 100% esclude Orange Energia e i dati primari sono il 79%.
- [Glossario, righe 59–67](../corpus/reference/glossary.md#L59).
  La guida di calcolo GHGP-S3-GUIDE pp. 14–15 esplicita l'emendamento
  che richiede NF3. Il §5.4 p. 31 dello standard ammette esclusioni
  dichiarate e giustificate dal perimetro minimo.

## Riproduzione e controlli

Eseguire dalla radice con l'ambiente documentato. Il timestamp è quello
del manifest di questa revisione. Le pagine della coda e della copertura
includono la data di generazione e si verificano con `--check`.

```bash
export SOURCE_DATE_EPOCH=1798140688
python3 tools/build_corpus.py
python3 tools/build_reference_pages.py
python3 tools/export_tables.py
python3 tools/refresh_exports.py
python3 tools/build_status.py
python3 tools/check_numbers.py --ledger docs/numbers/calculation-recipes.json --page docs/numbers-recipes.html
python3 tools/build_numbers_inventory.py
python3 tools/check_source_freshness.py
python3 tools/check_site_numbers.py
python3 tools/editorial_decisions.py --write
python3 tools/build_claim_check_queue.py --check
python3 tools/build_evidence_coverage.py --check
bash check_all.sh
python3 tools/check_claim_check_consistency.py --check
```

Il secondo passaggio ha riprodotto gli stessi byte nei 42 file confrontati.
I 16 token numerici aggiuntivi nel censimento (6.678 → 6.694) sono il
saldo di 4 anni, 1 percentuale, 10 conteggi e 1 altro token. La differenza
per file, riga, tipo e valore ricade interamente sulle righe modificate.
Energia (20) ed emissioni (140) sono invariate. L'indicatore di dipendenza
dalle fonti passa da 316 a 317 riferimenti numerici in prosa, inclusi 38
per GHGP-S3 contro 34. Restano 161 righe di registro e 266 associazioni
alle celle aziendali. Il censimento del sito conserva un solo numero
orfano preesistente nel glossario. La scheda delle citazioni con lettura
di valore o OCR scende da 40 a 39 perché la proposta 186 elimina la
generalizzazione sugli errori frequenti attribuita a IEA.

## Questioni esterne alle 68 proposte

Il controllo separato di coerenza della coda restituisce 1 per cinque
valutazioni negative preesistenti. Non sono comprese nella delega sulle 68.

| Coda | Posizione | Punto aperto |
|---|---|---|
| 311 | capitolo 01, r. 111 | Distinguere l'accordo sui gas dal disallineamento sulla disaggregazione Scope 2 |
| 317 | capitolo 10, r. 76 | L'articolo dà 62% + 16% per materiali e assemblaggio. Il 76% proviene dal rapporto JRC |
| 318 | capitolo 10, r. 76 | La tabella JRC non documenta l'accessibilità dell'articolo |
| 320 | capitolo 13, r. 39 | La data della sintesi non prova la data del workshop |
| 331 | glossario, r. 27 e docs/glossary.html, r. 50 | Verificare la portata della facoltà di rendicontazione separata delle emissioni evitate e reperire ITU-L1480 §3.2 |

Le distribuzioni precedenti alla v0.6 e i documenti storici di audit
restano testimonianze del testo all'epoca esaminato.

## Esiti delle prove

Il primo giro ha individuato riferimenti obsoleti nelle ricette, nei
censimenti, nell'indice e nelle attese dei test. Dopo la riconciliazione
sono passati tutti i 138 test mirati su registri, date e inventari.
Il controllo della riga del diesel usa ora il valore e l'intestazione della
tabella originale. Tutti i 21 valori delle ricette, le unità, i verdetti e
gli ID sono rimasti invariati.

Nell'ultima esecuzione di `bash check_all.sh` sono passati 54 controlli su
55, senza errori. L'uscita complessiva è 2 per un controllo in sospeso.
Tutti i 68 passaggi sono stati ritrovati, 22 senza pagina specificata.
La corrispondenza con altri documenti non chiude le due citazioni ISO.
La suite Python ha eseguito 486 test con 485 superati e uno saltato
perché il programma ausiliario locale non è incluso nel repository.
La suite Node ha superato 3 test su 3. Il controllo separato della coda
ha segnalato le cinque voci descritte sopra. Nessun esito è una
certificazione del corpus completo o un giudizio di assurance esterna.
