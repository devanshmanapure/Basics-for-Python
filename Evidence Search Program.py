#Evidence Search Program
evidence = {
    "Scene A": ["Fingerprint", "Footprint", "Hair"],
    "Scene B": ["Hair", "Blood", "Fingerprint"],
    "Scene C": ["Glass", "Blood", "Footprint"]
}
search = input("Enter evidence: ").capitalize()
found = False
for scene in evidence:
    if search in evidence[scene]:
        print("Evidence found at:", scene)
        found = True
if not found:
    print("No matching evidence!")