from binary_search_tree import BinarySearchTree
from disjoint_set import DisjointSets

encyclopedia = BinarySearchTree()
encyclopedia.insert("Clownfish", "Small, colorful fish that lives in symbiotic relationships with sea anemones.")
encyclopedia.insert("Shark", "Apex predator of the ocean with an incredible sense of smell.")
encyclopedia.insert("Jellyfish", "Gelatinous zooplankton drifting along ocean currents, some species glow in the dark.")

schools = DisjointSets()
schools.make_set("Fish_1")
schools.make_set("Fish_2")
schools.make_set("Fish_3")
schools.make_set("Fish_4")

print("--- TESTING ENCYCLOPEDIA (BST) ---")
print("Searching for Clownfish:")
print(encyclopedia.search("Clownfish"))
print("\nSearching for an unknown species:")
print(encyclopedia.search("Whale"))

print("\n--- TESTING FISH SCHOOLS (DISJOINT SETS) ---")
schools.union("Fish_1", "Fish_2")
print(f"Leader of Fish_1: {schools.find('Fish_1')}")
print(f"Leader of Fish_2: {schools.find('Fish_2')}")
print(f"Are Fish_1 and Fish_2 in the same school? {schools.find('Fish_1') == schools.find('Fish_2')}")

print(f"\nAre Fish_1 and Fish_3 in the same school? {schools.find('Fish_1') == schools.find('Fish_3')}")

schools.union("Fish_3", "Fish_4")
schools.union("Fish_1", "Fish_3")

print("\n--- AFTER MERGING ALL INTO ONE BIG SCHOOL ---")
print(f"Are Fish_1 and Fish_3 in the same school now? {schools.find('Fish_1') == schools.find('Fish_3')}")
print(f"The supreme leader of Fish_3's school is: {schools.find('Fish_3')}")