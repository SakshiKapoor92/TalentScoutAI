from backend.ai.skill_loader import load_skills

skills = load_skills()

print("=" * 50)
print("Skill Loader Test")
print("=" * 50)

print(f"\nTotal Skills Loaded: {len(skills)}")

print("\nFirst 10 Skills:")

for skill in skills[:10]:
    print("-", skill)