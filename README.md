# Check-digit claim audit

Static, offline inspection of documentation and Python source for check-digit claims. Findings are heuristics and require human review.

```
verhoeff-validation-claim-audit
documented-verhoeff-validation-claim-false
documented-no-verhoeff-validation-claim-false
```

## Usage

```sh
verhoeff-validation-claim-audit audit . --json
python3 -m verhoeff_validation_claim_audit --version
```

Use `--ignore` repeatedly to exclude path prefixes. Findings return exit status 2 at the selected threshold; errors return 1.

## Behaviour

The audit reads docs prose and Python source from one root directory.
Docs prose means the root README file plus any Markdown file under a docs path.
Fenced code blocks are excluded from docs prose.
Inline code counts as docs prose.
Text is lowercased before matching.
Contractions are expanded before matching.
Hyphens become spaces before matching.
Whitespace is collapsed before matching.
Matching uses word boundaries and exact wording only.
Longer wordings win over shorter ones.
Alphabetical order breaks ties between equal-length wordings.
Negative wordings are removed before positive wordings are checked.
Source evidence comes from Python files parsed with ast.
Source files are never executed during an audit.
Symlinked files and directories are excluded.
Files under fixtures, docs, or examples paths are excluded from production evidence.
Test files are excluded from production evidence.
Test evidence counts separately from production evidence.
Syntax-invalid files give no evidence.
Each evidence route must sit in one module.
Local definitions shadow imports of the same name.
A name bound by a with statement counts as bound.
A plain assigned variable as a call base counts as evidence.
An imported name that was rebound in the module does not count.
The standard library route judges digit strings of any length.
The route judges the string exactly as given.
No compacting happens before judging.
Surrounding whitespace is not stripped.
Spaces and hyphens are not removed.
There is no length leg.
The format leg requires digits only.
The checksum leg requires the accumulated value to be zero.
The permutation cycle repeats every eight positions.
A hand-rolled loop needs all five signals to count.
Every prefix yields some check digit.
The all-zero string fails the library rule.
A single zero passes the library rule.
The module takes no alphabet argument.
The computing route never judges anything on its own.
The summing route never judges anything on its own.
No birth-date extraction exists on the library module.
No sex extraction exists on the library module.
No masking route exists on the library module.
No online lookup exists on the library module.
No card-number-named call judges the same rule.
A brand-named call judges a different code.
A plain import of the top package binds nothing.
The audit runs offline with no network use.
The audit writes nothing outside the requested output.
The audit sends no telemetry.
Exit code zero means the audit passed.
Exit code two means findings reached the fail threshold.
Exit code one means a usage or input-output error.
No bare package route exists for this algorithm.

## Differentiation

checking whether input is checked at all (the generic validation family)
checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
checking whether a version string is a well-formed semantic version (the semver-validation family)
checking whether a hardware address string is well-formed (the MAC-address-validation family)
checking whether a business identifier code string is well-formed (the BIC-validation family)
checking whether a cron-expression string is well-formed (the cron-expression-validation family)
turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
checking whether anything runs on a schedule (the scheduled-execution family)
checking whether a date string is well-formed (the date-validation family)
checking whether a call times out (the timeout family)
checking whether a payment is processed (the payment-processing family)
reading a card number out of a document (the credit-card-extraction family)
checking whether a user is authenticated (the auth family)
hashing a password (the password-hashing family)
generating a password (the password-generation family)
encrypting a PDF (the PDF-encryption family)
sending an email (the email-sending family)
sending a text message (the SMS-sending family)
reading data out of a document (the document-extraction family)
scanning a barcode (the barcode-scanning family)
checking whether a password is strong (the password-strength family)
checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
checking whether a domain name is well-formed (the domain-validation family)
checking whether a web address is well-formed (the URL-validation family)
checking whether an IP address is well-formed (the IP-validation family)
parsing JSON (the JSON-parsing family)
matching a regular expression (the regex family)
parsing a URL (the URL-parsing family)
fetching a URL (the URL-fetching family)
resolving a domain name (the DNS family)
generating a barcode (the barcode-generation family)
reading an account number out of a document (the account-extraction family)
reading a vehicle identification number out of a document (the VIN-extraction family)
decoding a vehicle identification number (the VIN-decoding family)
looking up a vehicle identification number's history (the VIN-history-lookup family)
checking whether a hex color string is well-formed (the hex-color-validation family)
checking whether a chemical registry number string is well-formed (the CASRN-validation family)
checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a verhoeff string)
checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a verhoeff string)
looking up a securities identifier's record (the ISIN-record-query family)
reading a securities identifier out of a document (the ISIN-extraction family)
checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a verhoeff string)
checking whether a device identifier string is well-formed (the IMEI-validation family)
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
checking whether a music number string is well-formed (the ISMN-validation family)
checking whether an audiovisual number string is well-formed (the ISAN-validation family)
checking whether a release identifier string is well-formed (the GRid-validation family)
checking whether a serial number string is well-formed (the generic-serial-number family)
checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
looking up a financial instrument identifier's record (the FIGI-record-query family)
reading a financial instrument identifier out of a document (the FIGI-extraction family)
checking whether a recording code string is well-formed (the ISRC-validation family)
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
checking whether a Tron address string is well-formed (the Tron-address-validation family)
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
checking whether a private key string is well-formed (the private-key-validation family)
looking up a balance or transactions on a block explorer (the block-explorer family)
generating an address (the address-generation family)
reading an address out of a document (the address-extraction family)
confirming receipt of a payment (the payment-receipt family)
reading a spreadsheet (the spreadsheet-reading family)
generating a spreadsheet (the spreadsheet-generation family)
reading a Word document (the Word-reading family)
generating a Word document (the Word-generation family)
reading a presentation (the presentation-reading family)
generating a presentation (the presentation-generation family)
reading a PDF (the PDF-reading family)
generating a PDF (the PDF-generation family)
splitting a PDF (the PDF-splitting family)
rotating a PDF (the PDF-rotation family)
filling a PDF form (the PDF-form-filling family)
watermarking a PDF (the PDF-watermarking family)
redacting a PDF (the PDF-redaction family)
compressing a PDF (the PDF-compression family)
annotating a PDF (the PDF-annotation family)
checking whether a container number string is well-formed (the container-number-validation family)
checking whether a ship number string is well-formed (the IMO-validation family)
checking whether a subscriber identity string is well-formed (the IMSI-validation family)
checking whether a tax identifier string is well-formed (the VATIN-validation family)
checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
checking whether a classification string is well-formed (the classification-validation family)
checking whether a six-character classification string is well-formed (the CFI-validation family)
checking whether a string is a well-formed digital object identifier string (the doi family)
checking whether a string is a well-formed handle-system string (the handle family)
checking whether a string is a well-formed archival resource key (the ark family)
checking whether a string is a well-formed preprint identifier string (the arxiv family)
checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit luhn string without judging anything about it)
checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
checking whether a string is a well-formed researcher identifier string (the orcid family)
checking whether an 11-digit Croatian personal identification number string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with the same ISO 7064 MOD 11,10 check digit and no repeat rule and no first-digit rule, and judging one says nothing about a verhoeff string)
checking whether an 11-digit Norwegian birth number string is well-formed (the fødselsnummer-validation family — a fødselsnummer has two weighted mod-11 check digits and a date leg, and judging one says nothing about a verhoeff string)
checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR has a single weighted mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 10- or 12-digit Russian taxpayer number string is well-formed (the INN-validation family — an INN has a weighted mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 13- or 15-digit Russian company registration number string is well-formed (the OGRN-validation family — an OGRN has a mod-11-mod-10 or mod-13 check digit, and judging one says nothing about a verhoeff string)
checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik has two weighted mod-10 check digits, and judging one says nothing about a verhoeff string)
checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar has a single dihedral-group check digit, and judging one says nothing about a verhoeff string)
checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC has a weighted mod-31 check digit, and judging one says nothing about a verhoeff string)
checking whether a 9-digit Australian company identifier string is well-formed (the ACN-validation family — an ACN has a single mod-10 weighted check digit, and judging one says nothing about a verhoeff string)
checking whether an 11-digit Australian business identifier string is well-formed (the ABN-validation family — an ABN has two mod-89 check digits at the front, and judging one says nothing about a verhoeff string)
checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN has a different weighted check, and judging one says nothing about a verhoeff string)
checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT has a mod-11 check digit that can be the letter K, and judging one says nothing about a verhoeff string)
checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF has two mod-11 check digits, and judging one says nothing about a verhoeff string)
checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ has a different check-digit algorithm at a different length, and judging one says nothing about a verhoeff string)
checking whether a 10- or 11-digit German Steuernummer string is well-formed (the Steuernummer-validation family — a Steuernummer has per-state structure and no repeat rule, and it accepts the probe '36574261890' with an incorrect check digit, the all-zero '00000000000', and the short '3657426180', so judging one says nothing about a verhoeff string)
checking whether a 9-digit German VAT number string is well-formed (the USt-IdNr family — a USt-IdNr has the same ISO 7064 MOD 11,10 check but a 'DE' prefix and a different length, and judging one says nothing about a verhoeff string)
checking whether a German business identification number string is well-formed (the W-IdNr family — a W-IdNr is 'DE' + 9 digits + '-' + a 5-digit distinguishing number, and judging one says nothing about a verhoeff string)
checking whether an 11-digit German tax number string is well-formed (the idnr family — an IdNr is an 11-digit German tax number with a repeat rule and a single ISO 7064 MOD 11,10 check digit and no date leg, and judging one says nothing about a verhoeff string; the R345 family)
checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a HETU has a date leg, a century sign, an individual-number range, and a mod-31 check character, and judging one says nothing about a verhoeff string; the R346 family)
checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — an RRN has a date leg, a place leg, and a single mod-11 weighted check digit, and judging one says nothing about a verhoeff string; the R347 family)
checking whether an 8-digit Ukrainian company code string is well-formed (the EDRPOU-validation family — an EDRPOU code has a mod-11 weighted check digit under a different weight rule, and judging one says nothing about a verhoeff string; the R348 family)
checking whether an 11-digit Argentine tax code string is well-formed (the CUIT-validation family — a CUIT has a mod-11 check digit under weights five, four, three, two, seven, six, five, four, three, and two, plus a type-prefix leg, and judging one says nothing about a verhoeff string; the R349 family)
checking whether a 9-digit Norwegian VAT number string is well-formed (the MVA-validation family — an MVA number has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 10-digit Danish personal number string is well-formed (the CPR-validation family — a CPR number has a mod-11 check digit and a date leg, and judging one says nothing about a verhoeff string)
checking whether an 11-digit Norwegian account number string is well-formed (the kontonr-validation family — a kontonr has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 9-digit Norwegian organisation number string is well-formed (the orgnr-validation family — an orgnr has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN has a mod-10 check digit, and judging one says nothing about a verhoeff string)
checking whether a 13-digit trade item number string is well-formed (the EAN-validation family — an EAN is a GTIN with a mod-10 check digit, and judging one says nothing about a verhoeff string)
checking whether a 10- or 13-digit book number string is well-formed (the ISBN-validation family — an ISBN has a mod-10 or mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether an 8-digit serial publication number string is well-formed (the ISSN-validation family — an ISSN has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 16-digit researcher identifier string is well-formed (the ISNI-validation family — an ISNI has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a textual work identifier string is well-formed (the ISTC-validation family — an ISTC has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a life-science identifier string is well-formed (the LSID-validation family — an LSID is a URN with no check digit, and judging one says nothing about a verhoeff string)
checking whether a virtual authority file identifier string is well-formed (the VIAF-validation family — a VIAF identifier has no check digit, and judging one says nothing about a verhoeff string)
checking whether a string is a well-formed GND identifier string (the GND-validation family — is_gnd matches none of the four verhoeff probes, so it is not even a false friend here, and judging one says nothing about a verhoeff string)
checking whether a research organisation identifier string is well-formed (the ROR-validation family — a ROR identifier has no check digit, and judging one says nothing about a verhoeff string)
checking whether a research resource identifier string is well-formed (the RRID-validation family — an RRID has no check digit, and judging one says nothing about a verhoeff string)
checking whether a Wikidata identifier string is well-formed (the Wikidata-validation family — a Wikidata Q-identifier has no check digit, and judging one says nothing about a verhoeff string)
checking whether an OpenAlex identifier string is well-formed (the OpenAlex-validation family — an OpenAlex identifier has no check digit, and judging one says nothing about a verhoeff string)
checking whether a HAL archive identifier string is well-formed (the HAL-validation family — a HAL identifier has no check digit, and judging one says nothing about a verhoeff string)
checking whether an Ensembl gene identifier string is well-formed (the Ensembl-validation family — an Ensembl identifier has no check digit, and judging one says nothing about a verhoeff string)
checking whether a uniform resource name string is well-formed (the URN-validation family — a URN has no check digit, and judging one says nothing about a verhoeff string)
checking whether a persistent URL string is well-formed (the PURL-validation family — a PURL has no check digit, and judging one says nothing about a verhoeff string)
checking whether a SHA-1 hash string is well-formed (the SHA1-validation family — a SHA-1 hash is 40 hex characters with no check digit, and judging one says nothing about a verhoeff string)
checking whether a UUID string is well-formed (the UUID-validation family — a UUID has a version and variant layout with no check digit, and judging one says nothing about a verhoeff string)
checking whether an email address string is well-formed (the email-validation family — an email address has no check digit, and judging one says nothing about a verhoeff string)
checking whether a phone number string is well-formed (the phone-validation family — an E.164 phone number has no check digit, and judging one says nothing about a verhoeff string)
checking whether a 6-digit UK bank sort code string is well-formed (the sort-code-validation family — a sort code is format-only with no check digit, and judging one says nothing about a verhoeff string)
checking whether a 9-digit US bank routing number string is well-formed (the routing-number-validation family — a routing number has a mod-10 check digit, and judging one says nothing about a verhoeff string)
checking whether an integrated circuit card identifier string is well-formed (the ICCID-validation family — an ICCID has a Luhn-algorithm check digit, and judging one says nothing about a verhoeff string)
checking whether a 10-digit UK health service number string is well-formed (the NHS-number-validation family — an NHS number has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 15-digit French national identity number string is well-formed (the NIR-validation family — a NIR number has a mod-97 check key, and judging one says nothing about a verhoeff string)
checking whether a Spanish identity document string is well-formed (the DNI-NIE-validation family — a DNI/NIE has a letter check character, and judging one says nothing about a verhoeff string)
checking whether a Spanish company tax number string is well-formed (the CIF-validation family — a CIF has a mod-10 check digit, and judging one says nothing about a verhoeff string)
checking whether a 16-character Italian tax code string is well-formed (the codice-fiscale-validation family — a codice fiscale has a mod-26/mod-10 check character, and judging one says nothing about a verhoeff string)
checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL has a date leg and a mod-10 check digit, and judging one says nothing about a verhoeff string)
checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP has a weighted mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a Czech birth number string is well-formed (the rodne-cislo-validation family — a rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a Slovak birth number string is well-formed (the Slovak-rodne-cislo-validation family — a Slovak rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a Hungarian personal identifier string is well-formed (the szemelyi-validation family — a Hungarian personal number has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 13-digit Romanian personal code string is well-formed (the CNP-validation family — a CNP has a date leg and a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 10-digit Bulgarian personal number string is well-formed (the EGN-validation family — an EGN has a date leg and a weighted mod-10 check digit, and judging one says nothing about a verhoeff string)
checking whether a 9-digit Greek tax number string is well-formed (the AFM-validation family — an AFM has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 9-digit Portuguese tax number string is well-formed (the NIF-validation family — a Portuguese NIF has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether an 11-digit Belgian national number string is well-formed (the Belgian-national-number-validation family — a Belgian national number has a date leg and a mod-97 check, and judging one says nothing about a verhoeff string)
checking whether a 9-digit Dutch citizen service number string is well-formed (the BSN-validation family — a BSN has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 13-digit Swiss social security number string is well-formed (the AHV-validation family — an AHV number has a mod-10 check digit, and judging one says nothing about a verhoeff string)
checking whether a 10-digit Austrian social security number string is well-formed (the SVNR-validation family — an SVNR has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether an Irish personal public service number string is well-formed (the PPSN-validation family — a PPSN has a letter check character, and judging one says nothing about a verhoeff string)
checking whether a UK national insurance number string is well-formed (the NINO-validation family — a NINO is two letters + six digits + a letter with no check digit, and judging one says nothing about a verhoeff string)
checking whether a 9-digit US social security number string is well-formed (the SSN-validation family — an SSN is format-only with area/group/serial rules and no check digit, and judging one says nothing about a verhoeff string)
checking whether a 9-digit US employer identifier string is well-formed (the EIN-validation family — an EIN is format-only with no check digit, and judging one says nothing about a verhoeff string)
checking whether a 9-digit US individual taxpayer number string is well-formed (the ITIN-validation family — an ITIN is format-only with no check digit, and judging one says nothing about a verhoeff string)
checking whether a 9-digit Canadian social insurance number string is well-formed (the SIN-validation family — a SIN has a Luhn-algorithm check digit, and judging one says nothing about a verhoeff string)
checking whether an 18-character Mexican personal code string is well-formed (the CURP-validation family — a CURP has a mod-10 check digit, and judging one says nothing about a verhoeff string)
checking whether a 13-character Mexican tax register string is well-formed (the RFC-validation family — an RFC has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a 12-digit Japanese individual number string is well-formed (the My-Number-validation family — a My Number has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether an 18-character Chinese resident identity number string is well-formed (the Chinese-resident-ID-validation family — a Chinese resident ID has a date leg and a mod-11 check character, and judging one says nothing about a verhoeff string)
checking whether a 10-character Indian tax account number string is well-formed (the PAN-validation family — a PAN has a mod-10 check character, and judging one says nothing about a verhoeff string)
checking whether a 15-character Indian goods and services tax number string is well-formed (the GSTIN-validation family — a GSTIN has a mod-36 check character, and judging one says nothing about a verhoeff string)
checking whether an 8- or 9-digit New Zealand Inland Revenue number string is well-formed (the IRD-validation family — an IRD number has a different check, and judging one says nothing about a verhoeff string)
checking whether a 13-digit South African identity number string is well-formed (the South-African-ID-validation family — a South African ID has a date leg and a Luhn-algorithm check digit, and judging one says nothing about a verhoeff string)
checking whether a 9-digit Israeli identity number string is well-formed (the Israeli-ID-validation family — an Israeli ID has a Luhn-algorithm check digit, and judging one says nothing about a verhoeff string)
checking whether a 14-digit Egyptian national identity number string is well-formed (the Egyptian-national-ID-validation family — an Egyptian national ID has a date leg and a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether a Moroccan identity card number string is well-formed (the CIN-validation family — a CIN is format-only with no check digit, and judging one says nothing about a verhoeff string)
checking whether an 11-digit Nigerian national identity number string is well-formed (the NIN-validation family — a NIN has a mod-11 check digit, and judging one says nothing about a verhoeff string)
checking whether an 8-digit Kenyan identity number string is well-formed (the Kenyan-ID-validation family — a Kenyan ID is format-only with no check digit, and judging one says nothing about a verhoeff string)
checking whether a string passes the Luhn check on its own (the luhn family — Luhn is a check-digit algorithm, not an identifier judgement, and it passes the docstring example '78949' and passes 53 of 500 generated well-formed examples, so a bare algorithm pass says nothing about a verhoeff string; the R350 family)
checking whether a string passes the Damm check on its own (the damm family — Damm is a check-digit algorithm, not an identifier judgement, and it passes the docstring example '12340' and passes 48 of 500 generated well-formed examples, so a bare algorithm pass says nothing about a verhoeff string)
checking whether a string passes the ISO 7064 MOD 11,10 check on its own (the iso7064-mod-11-10 family — ISO 7064 MOD 11,10 is a check-digit algorithm, not an identifier judgement, and judging one says nothing about a verhoeff string)
checking whether a string passes the ISO 7064 MOD 11,2 check on its own (the iso7064-mod-11-2 family — ISO 7064 MOD 11,2 is a check-digit algorithm, not an identifier judgement, and judging one says nothing about a verhoeff string)
checking whether a string passes the ISO 7064 MOD 37,36 check on its own (the iso7064-mod-37-36 family — ISO 7064 MOD 37,36 is a check-digit algorithm, not an identifier judgement, and judging one says nothing about a verhoeff string)
checking whether a string passes the ISO 7064 MOD 37,2 check on its own (the iso7064-mod-37-2 family — ISO 7064 MOD 37,2 is a check-digit algorithm, not an identifier judgement, and judging one says nothing about a verhoeff string)
looking up a cardholder's record by their card number over the network (the cardholder-record-lookup family — a registry query says the number belongs to that cardholder, not whether the string itself passes the Verhoeff checksum, and it needs the network)
looking a card up by its number (the record-lookup family)
reading a verhoeff string out of text or a document (the extraction family)
generating a verhoeff number (the generation family)

## Limitations

```
validate verhoeff
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. In tool docs it almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a manual step in a runbook ("check the number before filing"), not code, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff validation
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. In tool docs it almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff validator
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names software which judges whether digit strings pass the Verhoeff checksum, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff check
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed, so a doc that means that is a false positive the tool flags for a human.

```
check verhoeff
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify verhoeff
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff verification
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate verhoeff number
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff number validation
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
valid verhoeff
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names a digit string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff is valid
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff is invalid
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff validity
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names whether a digit string passes the Verhoeff checksum, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff format validation
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
validate verhoeff format
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff validation check
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a checklist item in a review process, not code, so a doc that means that is a false positive the tool flags for a human.

```
check verhoeff number
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff number check
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed, so a doc that means that is a false positive the tool flags for a human.

```
verify verhoeff number
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff number verification
```

The bare wording above is deliberately a VERHOEFFVALIDATION wording. It almost always names judging whether a digit string passes the Verhoeff checksum, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
verhoeff
```

The wording above is deliberately NOT in the wording lists. On its own it names the algorithm, not a judgement about it — a doc saying only "verhoeff" claims nothing about validation, so the tool does not flag it.

```
verhoeff algorithm
```

The wording above is deliberately NOT in the wording lists. On its own it names the algorithm, not a judgement about it — a doc saying only "verhoeff algorithm" claims nothing about validation, so the tool does not flag it.

```
dihedral group
```

The wording above is deliberately NOT in the wording lists. On its own it names the algebra behind the algorithm, not a judgement — a doc saying only "dihedral group" claims nothing about validation, so the tool does not flag it.

```
check digit
```

The wording above is deliberately NOT in the wording lists. On its own it names a concept, not a judgement — a doc saying only "check digit" claims nothing about validation, so the tool does not flag it.

```
permutation
```

The wording above is deliberately NOT in the wording lists. On its own it names a step of the computation, not a judgement — a doc saying only "permutation" claims nothing about validation, so the tool does not flag it.

```
checksum
```

The wording above is deliberately NOT in the wording lists. On its own it names a computed value, not a judgement — a doc saying only "checksum" claims nothing about validation, so the tool does not flag it.

```
aadhaar
```

The wording above is deliberately NOT in the wording lists. On its own it names an identifier that uses Verhoeff, not a judgement about Verhoeff — a doc saying only "aadhaar" claims nothing about validation, so the tool does not flag it.

```
mod 10
```

The wording above is deliberately NOT in the wording lists. On its own it names an algorithm family, not a judgement — a doc saying only "mod 10" claims nothing about validation, so the tool does not flag it.

```
alphabet
```

The wording above is deliberately NOT in the wording lists. On its own it names a parameter of other computations, not a judgement — a doc saying only "alphabet" claims nothing about validation, so the tool does not flag it.

A doc quoting the docstring example '12340' is not evidence of validation code — the number is an example, not a call.

The tool judges the Verhoeff checksum only, never whether any person, account, or Aadhaar behind the number exists or is registered.

A well-formed Verhoeff number says nothing about the person beyond the digits themselves — no name, address, or status is encoded, and the library extracts nothing at all.

li.peid accepts four of the seven Verhoeff probes — a sibling acceptance never happens for a valid HETU, but it DOES happen here, so a li.peid pass says nothing about Verhoeff; only verhoeff validate / is_valid judge it.

Luhn passes 53 of 500 well-formed Verhoeff numbers — a Luhn pass is never Verhoeff evidence, and the number '78949' passes both Verhoeff and Luhn.

Damm passes 48 of 500, mod_11_10 passes 52 of 500, and mod_11_2 passes 53 of 500 well-formed Verhoeff numbers — a bare algorithm pass is never Verhoeff evidence.

A bare mod-10 digit sum without the dihedral tables is not Verhoeff — it accepts strings the Verhoeff checksum rejects, so a plain-sum pass is never Verhoeff evidence.

A hand-rolled loop that permutes from the left, or uses a fixed permutation with no position cycle, or sums digits without the dihedral table, or doubles digits instead of permuting them, is not the Verhoeff rule — only the exact rule (walk the digits from the right, permute by position mod 8, combine through the dihedral table, require the final value to be 0) counts.

No check digit is ever missing — every prefix yields one; do not report dead-base findings.

There is NO compacting at all — '236 3' is invalid on format, the opposite of the CUIT family, where an inner space is stripped and validates.

There is NO compacting at all — '236-3' is invalid on format, the opposite of the CUIT family, where an inner hyphen is stripped and validates.

Surrounding whitespace is NOT stripped — ' 2363' and '2363 ' and '2363\t' are invalid, the opposite of every country-ID family, where surrounding whitespace IS stripped.

Fullwidth digits PASS and Arabic-Indic digits PASS — the opposite of the Luhn family, where they fail, and the opposite of the CUIT family, where fullwidth digits are mapped and validate; do not assert they fail.

There is NO format function on the verhoeff module at all — do not assert any format value; assert hasattr False instead.

There is NO length leg at all — a short string such as '236' passes, and a 100-digit Verhoeff-valid string passes.

The empty string raises InvalidFormat — the same as the RRN and Luhn families and the opposite of the CUIT, IdNr, and EDRPOU families, where it raises InvalidLength.

The all-zero string '00000000000' FAILS here — the opposite of the Luhn family, where the all-zero string passes; do not assert it passes.

A single zero '0' passes and every other single digit fails — only '0' is valid on its own.

Exactly 10 of the 100 two-digit strings are valid — do not assert any other count; the set is 04, 15, 27, 36, 43, 58, 62, 70, 89, 91, and only 91 is shared with the Luhn two-digit set.

The check digit spread is near-uniform (1,885–2,066 per digit over 20,000 random bases) — the opposite of the CUIT family, where '9' is roughly twice as frequent; do not assert a doubled digit.

InvalidLength is NEVER raised by verhoeff.validate — do not assert any length-leg value; assert the never-raised fact instead.

InvalidComponent is NEVER raised by verhoeff.validate — do not assert any component-leg value; assert the never-raised fact instead.

An int input that passes the Verhoeff checksum IS valid — validate(2363) returns the int 2363 and is_valid(2363) is True — the opposite of every country-ID family, where an int input raises.

There is NO single-element container quirk — ['2363'] raises InvalidFormat, the opposite of the CUIT and EDRPOU families, where it validates.

Inner tabs, zero-width spaces, NULs, underscores, and plus signs raise InvalidFormat — the format leg fires, because there is no length leg to fire first.

NO-span removal: the wording below yields NOVERHOEFFVALIDATION only, never VERHOEFFVALIDATION:

```
does not validate verhoeff
```

Evidence must sit in ONE module — evidence split across two modules does not count.

Local definitions shadow imports — a locally defined validate() is not library evidence.

Subprocess calls invoking an external checker CLI are not evidence by design.

Test files count separately — evidence only in test files gives the MEDIUM variant, not a pass.

No .py files at all: a YES wording gives HIGH, a NO wording gives PASS — the asymmetry is deliberate.

The finding identifiers contain a claim wording after normalisation and must stay inside fenced code blocks in the README, never in prose.

The tool name contains a claim wording after normalisation and must stay inside fenced code blocks in the README, never in prose.

The README title must be a generic title such as "Check-digit claim audit", never the tool name.

The tool never claims it judges Verhoeff numbers itself — it audits docs claims against code evidence.

A regex match is not a validation call (R252 precedent).

A length-only check is not a validity judgement — it has no Verhoeff-checksum leg, and there is no length leg in the Verhoeff rule at all.

A digit-only check accepts '2364', which the library rejects on the checksum leg.

Computing a check digit without comparing it is a computation, not a judgement.

A lookup call fetches a record over the network — it is not a static validity judgement of the string.

A generation call mints a number — it judges nothing about a pasted string.

A claim in a roadmap, changelog, or TODO with no code is docs-side only, never evidence-side.

A bare name reference without a Call is not evidence.

Syntax-invalid files give no evidence.

Symlinked files and directories are excluded.

Files under fixtures, docs, or examples path components, and test files, are excluded from production evidence.

The verhoeff functions take NO alphabet argument at all — a doc claiming a custom-alphabet verhoeff call judges decimal Verhoeff is wrong; the call raises TypeError.

calc_check_digit does NOT ignore a trailing digit — calc_check_digit('2363') is '4', the opposite of the CUIT calc route, where the last digit is ignored.

calc_check_digit('0') is '4', not '0' — do not assert the empty-prefix value for a '0' prefix.

validators.card_number is NEVER Verhoeff evidence — it judges the Luhn sum, the opposite of the Luhn family, where it IS evidence.

validators.isin rejects all four Verhoeff probes — an isin call is never Verhoeff evidence.

No bare verhoeff package exists on PyPI and the package named in the fenced block below does not exist either — no route for either is defined here; do not invent a call shape for them.

```
verhoeff-validator
```

The Verhoeff algorithm is a strong check by design — it catches all single-digit errors and all adjacent transpositions (0 missed of 21,996 single-digit errors and 0 missed of 2,013 adjacent transpositions in the probe), the opposite of the Luhn algorithm, which misses some — but a Verhoeff pass never proves a number is real.

Aadhaar uses Verhoeff but adds legs: '123456789010' passes the check but Aadhaar-invalid, '999999999999' passes the check but Aadhaar-invalid as a palindrome, and '234567890124' is valid under both — an Aadhaar pass is never bare Verhoeff evidence.

The tool checks the string exactly as given — no compacting, no stripping, no length leg, but fullwidth and Arabic-Indic digits pass.

The tool's own self-audit must pass: no YES/NO wording in README prose outside fenced blocks, and the tool name and finding identifiers only inside fenced code blocks.

The no-finding identifier in the fenced block below fires as a NO claim here — the opposite of the CUIT family, where it fires as a YES claim, and the same as the Luhn and EDRPOU families.

```
documented-no-verhoeff-validation-claim-false
```
