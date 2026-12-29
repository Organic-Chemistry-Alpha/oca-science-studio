# OCA Science Studio replacement cost

29 December 2026 · indicative procurement budget · contractor currency, excluding taxes

[Polski](Wycena-PL.md) · [PL/EN calculator](OCA-Costs.html) — download the HTML file and open it in a browser.

The base budget for building and testing distribution from scratch for a working application is **USD 150,500** in the United States. Recreating the complete product, including distribution, comes to approximately **USD 2.43 million**. The two scopes answer different questions. Scope B already includes all of A.

## Budget comparison before tax

### A · Distribution of a working application

| Country and currency | Low | Base | High |
|---|---:|---:|---:|
| Poland · PLN | 100,000 | 215,000 | 414,000 |
| Germany · EUR | 65,000 | 116,100 | 248,400 |
| United States · USD | 70,000 | 150,500 | 289,800 |

### B · Complete platform including distribution

| Country and currency | Low | Base | High |
|---|---:|---:|---:|
| Poland · PLN | 1,454,000 | 3,467,500 | 7,188,000 |
| Germany · EUR | 945,100 | 1,872,450 | 4,312,800 |
| United States · USD | 1,017,800 | 2,427,250 | 5,031,600 |

## Scope of work

A assumes a working application with data, media and distribution rights in place. The vendor builds a shared release process from scratch. Deliverables include four desktop packages, an Android APK, an iOS web app and a Kiwix reader archive. This means seven formats across five operating system families. The iOS budget covers HTTPS deployment of the PWA. A native App Store release would require separate pricing.

B covers building comparable software and publications from scratch using available libraries and legally sourced reference data. The assumed scope includes 36,928 records, three atlases of about 38,000 pages each, a multilingual catalog, interactive models, scientific workspaces and about 110 video files including localized versions. Page layout and some video production are automated. Record counts do not establish the number of unique substances or verified geometries.

## Estimation method

Country budget = total person-hours × assumed team rate for the same scenario. Each country uses the same workload. Totals are shown to the nearest currency unit for arithmetic checks only. The model applies no currency conversion, extra margin or separate contingency.

- **Low** assumes clean inputs, proven libraries and one round of fixes.
- **Base** assumes routine data exceptions and two test and correction cycles.
- **High** assumes more discrepancies, greater specialist involvement and more device configurations. Actual costs could exceed this scenario.

### Assumed hourly contractor rates

| Country and currency | Low | Base | High |
|---|---:|---:|---:|
| Poland · PLN/h | 200 | 250 | 300 |
| Germany · EUR/h | 130 | 135 | 180 |
| United States · USD/h | 140 | 175 | 210 |

These are published business service prices. They inform illustrative blended team rates, including specialist work. The providers price different roles and scopes. Work hours are planning assumptions with limited certainty. No binding quotations or representative market averages were obtained. The model estimates replacement costs. It does not measure intellectual property value, business valuation, fundraising targets or historical spending.

## Work breakdown

### A · Distribution of a working application

| Work in person-hours | Low | Base | High |
|---|---:|---:|---:|
| Application audit, rights inventory and requirements | 40 | 64 | 96 |
| Shared build pipeline, data and integrity checks | 56 | 96 | 160 |
| Windows EXE, signing and uninstall | 32 | 56 | 88 |
| macOS PKG, Developer ID and notarization | 48 | 72 | 112 |
| Linux DEB and RUN, dependencies and uninstall | 32 | 48 | 80 |
| Android APK, WebView and publisher key integration | 48 | 80 | 120 |
| iOS PWA, HTTPS setup and offline storage | 48 | 80 | 128 |
| Kiwix ZIM archive, index and reader smoke test | 32 | 56 | 88 |
| Device, upgrade and network failure testing | 80 | 152 | 240 |
| Fixes, regression tests and PL/EN instructions | 48 | 96 | 168 |
| Release coordination, acceptance and handover | 36 | 60 | 100 |
| **Total A** | 500 | 860 | 1,380 |

### Product development before distribution

| Work in person-hours | Low | Base | High |
|---|---:|---:|---:|
| Architecture, user experience and accessibility | 320 | 560 | 880 |
| Ingestion, identifiers, provenance and exceptions | 650 | 1,100 | 1,800 |
| Search, indexes and multilingual infrastructure | 450 | 850 | 1,400 |
| 2D and 3D models, geometry, MEP and ESP displays | 950 | 1,650 | 2,650 |
| Brain atlases, meshes and reference layers | 550 | 1,000 | 1,700 |
| Other workspaces, projects, notebook and export | 800 | 1,400 | 2,250 |
| Automated layout and checks for PL, DE and EN PDF atlases | 400 | 750 | 1,250 |
| Lesson templates and audiovisual production | 450 | 900 | 1,600 |
| Scientific logic tests and sampled reproducibility checks | 500 | 900 | 1,500 |
| Product management and technical documentation | 450 | 800 | 1,350 |
| Record review and anomaly triage | 1,250 | 3,100 | 6,200 |
| **Subtotal before distribution** | 6,770 | 13,010 | 22,580 |
| **Total B including A** | 7,270 | 13,870 | 23,960 |

## What changes the result most

The initial review and triage allowance is about 2, 5 or 10 minutes per record, rounded to budgets of 1,250, 3,100 or 6,200 hours. These are screening checks. Peer review of each research result and manual testing of every record on every device fall outside the allowance.

One extra minute per record adds 36,928 ÷ 60 ≈ 615.5 hours. At base rates this raises B by approximately PLN 154,000, EUR 83,000 or USD 108,000. A 10% change in the team rate alone moves the total budget by 10%.

Before procurement, time a stratified sample of 200 records in total, proportional to each data group, and investigate rare identifier and geometry errors separately. Agree on the device list and obtain three comparable bids. Acceptance criteria should include a complete asset manifest comparison, offline operation, signing, upgrades and restoring a sample project. These are criteria for future procurement.

## Costs outside the model

VAT and sales taxes, hardware, certificates and developer accounts, hosting and ongoing maintenance, licenses and rights purchases, legal services, campaigns and storefront deployments, specialist editing in every supported language, new experimental data, catalog-wide DFT calculations and infrastructure, independent replication of the entire catalog and clinical validation. Signing setup labor is included subject to the publisher providing the required authorizations.

## Published rate cards used in this model

- [Wilda Software](https://wildasoftware.pl/cennik) — development 200, analysis 250, advanced development 300 PLN/h.
- [CodePort](https://codeport.pl/) — development 200 PLN/h.
- [ambarics](https://ambarics.com/wp-content/uploads/2026/02/Preisliste_2026.01_short_Homepage.pdf#page=2) — developer 130, senior developer 180 EUR/h.
- [Montastec](https://montastec.de/preisliste-dienstleistungen/) — development 135, consulting 180 EUR/h.
- [SSW USA](https://www.ssw.com/terms-conditions/) — standard rates of 140 for a developer and 210 USD/h for a senior engineer II.
- [Taliferro Group](https://taliferro.com/assets/files/taliferro-group-pricing.pdf#page=7) — 175 USD/h across analysis, development, testing and management.
