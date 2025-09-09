HF_TOKEN = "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"

drug_database = {
    "Paracetamol": ["Crocin", "Dolo", "Calpol", "Metacin"],
    "Ibuprofen": ["Brufen", "Ibugesic"],
    "Amoxicillin": ["Mox", "Amoxil", "Novamox"]
}

def detect_duplicates(prescription):
    prescription = [med.strip().lower() for med in prescription]

    mapped_drugs = []
    for med in prescription:
        found = False
        for generic, brands in drug_database.items():
            if med == generic.lower() or med in [b.lower() for b in brands]:
                mapped_drugs.append(generic)
                found = True
                break
        if not found:
            mapped_drugs.append(med + " (Unknown Drug)")

    duplicates = []
    for drug in set(mapped_drugs):
        if mapped_drugs.count(drug) > 1:
            duplicates.append(drug)

    if duplicates:
        print(" Duplicate medicine detected:")
        for d in duplicates:
            print(f" - {d}")
    else:
        print(" No duplicate medicines found.")

if __name__ == "__main__":
    prescription = ["Crocin", "Dolo", "Vitamin C"]
    print("Prescription:", prescription)
    detect_duplicates(prescription)