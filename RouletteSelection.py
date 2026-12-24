import random

population = {
    'P1': [4, 1, 2, 5, 1, 6],
    'P2': [6, 4, 1, 5, 2, 1],
    'P3': [3, 4, 5, 6, 5, 4],
    'P4': [6, 1, 5, 4, 1, 3]
}

def fitness(chromosome):
    conflicts = 0
    for i in range(len(chromosome)):
        for j in range(i + 1, len(chromosome)):
            if chromosome[i] == chromosome[j]:
                conflicts += 1
    return 15 - conflicts

def roulette_selection(pop, fit_vals):
    names = list(pop.keys())
    total_fitness = sum(fit_vals.values())
    wheel = []
    cumulative = 0
    for name in names:
        cumulative += fit_vals[name] / total_fitness
        wheel.append((name, cumulative))
    selected = []
    while len(selected) < 2:
        r = random.random()
        for name, cum_prob in wheel:
            if r <= cum_prob:
                winner = name
                break
        if winner not in selected:
            selected.append(winner)
    return selected

random.seed(1)

for gen in range(1, 11):
    fit_vals = {name: fitness(chrom) for name, chrom in population.items()}

    parents = roulette_selection(population, fit_vals)
    p1_name, p2_name = parents[0], parents[1]
    parent1 = population[p1_name]
    parent2 = population[p2_name]

    offspring1 = parent1[:2] + parent2[2:]
    offspring2 = parent2[:2] + parent1[2:]
    offspring1[5] = 6

    fit1 = fitness(offspring1)
    fit2 = fitness(offspring2)

    print(f"Gen {gen}: Parents {p1_name} & {p2_name} -> Offspring1 {offspring1} (Fit {fit1}), Offspring2 {offspring2} (Fit {fit2})")

    sorted_pop = sorted(population.items(), key=lambda x: fitness(x[1]))
    worst1, worst2 = sorted_pop[0][0], sorted_pop[1][0]

    population[worst1] = offspring1
    population[worst2] = offspring2

print("\nFinal Population:")
for name, chrom in population.items():
    print(name, chrom, "Fitness =", fitness(chrom))

best_name = max(population, key=lambda x: fitness(population[x]))
print("\nBest:", best_name, population[best_name], "Fitness =", fitness(population[best_name]))