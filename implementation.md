# Phase 82 — UniProt API: KRAS Protein Sequence + Domain Map

**Version:** 1.0 | **Tier:** Micro | **Date:** 2026-03-27

## Goal
Fetch KRAS protein sequence and domain annotations from the UniProt REST API. Demonstrates bioinformatics data integration — connecting target-level protein data to the compound-level data from Phase 80.

CLI: `python main.py --uniprot P01116`

Outputs: kras_protein.json, uniprot_report.txt

## Logic
1. Query UniProt REST API for KRAS entry (P01116)
2. Extract: protein name, organism, sequence, length, function description
3. Extract domain/feature annotations (e.g., GTPase domain, switch regions, G12 mutation site)
4. Save structured JSON + human-readable report

## Key Concepts
- **UniProt REST API**: `https://rest.uniprot.org/uniprotkb/{accession}`
- **Accept header**: `application/json` for structured response
- **Features**: domain annotations, binding sites, mutagenesis data, variants
- **KRAS P01116**: GTPase KRas, 189 aa, key oncogene target
- **G12 position**: codon 12 mutations (G12C, G12D, G12V) are primary drug targets

## Verification Checklist
- [ ] UniProt returns protein entry for P01116
- [ ] Sequence extracted (189 aa)
- [ ] Domain features listed
- [ ] --help works
- [ ] $0.00 cost

## Risks
- UniProt API format may have changed (use Accept: application/json)
- Feature annotations may be deeply nested — handle gracefully
