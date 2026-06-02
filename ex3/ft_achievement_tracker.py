import random


# Fixed list of acievements
achievements: list[str] = [
    "Crafting Genius",
    "World Savior",
    "Master Explorer",
    "Collector Supreme",
    "Untouchable",
    "Boss Slayer",
    "Strategist",
    "Speed Runner",
    "Survivor",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Sharp Mind",
    "Hidden Path Finder"
]


# Generation of player's achievements
def gen_player_achievements() -> set[str]:
    count = random.randint(1, len(achievements))
    selected = random.sample(achievements, count)
    return set(selected)


# Generate achievement sets for a minimum of four different players
alice = gen_player_achievements()
bob = gen_player_achievements()
charlie = gen_player_achievements()
dylan = gen_player_achievements()


# Track unique achievements among all the players
all_achievements = alice.union(bob, charlie, dylan)


# Find achievements shared by all players
shared_by_all = alice.intersection(bob, charlie, dylan)


# For each player, spot the achievements no one else has
unique_alice = alice.difference(bob.union(charlie, dylan))
unique_bob = bob.difference(alice.union(charlie, dylan))
unique_charlie = charlie.difference(alice.union(bob, dylan))
unique_dylan = dylan.difference(alice.union(bob, charlie))


# For each player, list the missing achievements to have them all
missing_alice = all_achievements.difference(alice)
missing_bob = all_achievements.difference(bob)
missing_charlie = all_achievements.difference(charlie)
missing_dylan = all_achievements.difference(dylan)


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print()
    print(f"Common achievements: {shared_by_all}")
    print()
    print(f"Only Alice has: {unique_alice}")
    print(f"Only Bob has: {unique_bob}")
    print(f"Only Charlie has: {unique_charlie}")
    print(f"Only Dylan has: {unique_dylan}")
    print()
    print(f"Alice is missing: {missing_alice}")
    print(f"Bob is missing: {missing_bob}")
    print(f"Charlie is missing: {missing_charlie}")
    print(f"Dylan is missing: {missing_dylan}")
