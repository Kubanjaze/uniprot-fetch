import sys
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

import argparse, os, json, warnings
warnings.filterwarnings("ignore")
import requests

UNIPROT_BASE = "https://rest.uniprot.org/uniprotkb"


def fetch_protein(accession: str) -> dict:
    url = f"{UNIPROT_BASE}/{accession}"
    resp = requests.get(url, headers={"Accept": "application/json"}, timeout=30)
    resp.raise_for_status()
    return resp.json()


def extract_info(data: dict) -> dict:
    protein_name = data.get("proteinDescription", {}).get("recommendedName", {}).get("fullName", {}).get("value", "Unknown")
    organism = data.get("organism", {}).get("scientificName", "Unknown")
    gene_name = ""
    for g in data.get("genes", []):
        gene_name = g.get("geneName", {}).get("value", "")
        break

    seq_data = data.get("sequence", {})
    sequence = seq_data.get("value", "")
    length = seq_data.get("length", 0)

    # Extract features/domains
    features = []
    for feat in data.get("features", []):
        ftype = feat.get("type", "")
        desc = feat.get("description", "")
        loc = feat.get("location", {})
        start = loc.get("start", {}).get("value", "?")
        end = loc.get("end", {}).get("value", "?")
        features.append({"type": ftype, "description": desc, "start": start, "end": end})

    # Extract function from comments
    function = ""
    for comment in data.get("comments", []):
        if comment.get("commentType") == "FUNCTION":
            for txt in comment.get("texts", []):
                function = txt.get("value", "")
                break
            break

    return {
        "accession": data.get("primaryAccession"),
        "protein_name": protein_name,
        "gene_name": gene_name,
        "organism": organism,
        "sequence_length": length,
        "sequence": sequence,
        "function": function[:500],
        "features": features,
        "n_features": len(features),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Phase 82 — UniProt API: KRAS protein sequence + domain map",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--uniprot", default="P01116", help="UniProt accession (P01116=KRAS)")
    parser.add_argument("--output-dir", default="output")
    args = parser.parse_args()
    os.makedirs(args.output_dir, exist_ok=True)

    print(f"\nPhase 82 — UniProt Protein Fetch")
    print(f"Accession: {args.uniprot}\n")

    data = fetch_protein(args.uniprot)
    info = extract_info(data)

    print(f"Protein: {info['protein_name']}")
    print(f"Gene: {info['gene_name']}")
    print(f"Organism: {info['organism']}")
    print(f"Length: {info['sequence_length']} aa")
    print(f"Features: {info['n_features']}")
    print(f"\nFunction: {info['function'][:200]}...")

    # Key features
    print(f"\nSelected features:")
    for f in info["features"][:15]:
        print(f"  {f['type']:25s} {f['start']:>4}-{f['end']:<4} {f['description'][:60]}")

    with open(os.path.join(args.output_dir, "kras_protein.json"), "w") as fp:
        json.dump(info, fp, indent=2)

    report = (
        f"Phase 82 — UniProt Protein Report\n{'='*45}\n"
        f"Accession: {info['accession']}\n"
        f"Protein: {info['protein_name']}\n"
        f"Gene: {info['gene_name']}\n"
        f"Organism: {info['organism']}\n"
        f"Length: {info['sequence_length']} aa\n"
        f"Features: {info['n_features']}\n"
        f"Cost: $0.00\n"
    )
    print(f"\n{report}")
    with open(os.path.join(args.output_dir, "uniprot_report.txt"), "w") as fp:
        fp.write(report)
    print("Done.")


if __name__ == "__main__":
    main()
