# Phase 82 — UniProt API: KRAS Protein Sequence + Domain Map

**Version:** 1.1 | **Tier:** Micro | **Date:** 2026-03-27

## Goal
Fetch KRAS protein sequence and domain annotations from the UniProt REST API. Connects target-level protein data to compound-level data from Phase 80.

CLI: `python main.py --uniprot P01116`

Outputs: kras_protein.json, uniprot_report.txt

## Logic
1. Query UniProt REST API for KRAS (P01116) with Accept: application/json
2. Extract: protein name, gene, organism, sequence (189 aa), function description
3. Extract all features: domains, binding sites, mutations, modifications
4. Save structured JSON + human-readable report

## Key Concepts
- **UniProt REST API**: `https://rest.uniprot.org/uniprotkb/{accession}` with `Accept: application/json`
- **Features array**: type/description/location for each annotation (domains, binding sites, variants)
- **KRAS P01116**: GTPase KRas, 189 aa, effector region aa 32-40, hypervariable region 166-185
- **G12 site**: position 12 mutations (G12C/D/V) — the covalent inhibitor targets

## Verification Checklist
- [x] UniProt returns protein entry for P01116
- [x] Sequence: 189 aa, GTPase KRas
- [x] 85 features extracted (domains, binding sites, modifications, lipidation)
- [x] Effector region (32-40) and hypervariable region (166-185) identified
- [x] --help works
- [x] $0.00 cost

## Risks (resolved)
- UniProt API format change — JSON format stable, Accept header works correctly
- Feature annotation nesting — handled with safe .get() chains

## Results
| Metric | Value |
|--------|-------|
| Accession | P01116 |
| Protein | GTPase KRas |
| Gene | KRAS |
| Organism | Homo sapiens |
| Length | 189 aa |
| Features | 85 |
| Cost | $0.00 |

Key finding: KRAS has 85 annotated features including effector region (32-40), multiple binding sites, and C186 cysteine methyl ester + S-palmitoylation at C180 — critical for membrane localization that drug designers must consider.
