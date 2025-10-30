"""Drew Nye, Dawson Connet"""


import random


# print(int("10001111000110"))

def genPop(num_population,chromo_length=32):
    population=[]
    for i in range(num_population):
        random_string = random.randint(0,2**chromo_length-1)
        population.append(format(random_string,f'0{chromo_length}b'))
    return population
    

def fitness(chromo,geneBoundaries=16):
    ChromoX = chromo[0:geneBoundaries]
    totalX = int(ChromoX,2)
    ChromoY = chromo[geneBoundaries:]
    totalY = int(ChromoY,2)
    return totalX-totalY

def selection(population,fitness_score,tournament_size):
    tournament_size = tournament_size
    tournament = random.sample(list(zip(population,fitness_score)),tournament_size)
    winner = max(tournament, key = lambda x:x[1])
    return winner[0]

def crossover(parent1,parent2):
    point = random.randint(1,len(parent1)-1)
    child1 = parent1[:point]+parent2[point:]
    child2 = parent2[:point]+parent1[point:]
    return child1,child2

def mutate(chromo,mutation_rate):
    chromo_list = list(chromo)
    for i in range(len(chromo_list)):
        if random.random() < mutation_rate:
            if chromo_list[i] == '0':
                chromo_list[i] = '1' 
            else: 
                chromo_list[i] ='0'
    return ''.join(chromo_list)

def convergance_of_pop(pop):
    convergance = 0 
    for i in pop:
        if i == ("1"*16)+("0"*16):
            convergance +=1
    return convergance/100 

def original_fitness(pop):
    fitness_scores = []
    best_fitness = 0
    best_chromo = None
    for chromo in pop:
        fitness_score=fitness(chromo,geneBoundaries=16)
        fitness_scores.append(fitness_score)
        if fitness_score > best_fitness:
            best_fitness = fitness_score
            best_chromo = chromo
    return fitness_scores,best_chromo,best_fitness

def Genetic_algorithm(pop_size,mutation_rate,tournament_size,gennerations,convergance):
    finished = False
    num_gennerations=0
    pop=genPop(pop_size,chromo_length=32)

    while not finished:
        num_gennerations +=1 
        print('='*60)
        print(f"\nGeneration: {num_gennerations}")
        current_fitness,best_model,best_fitness = original_fitness(pop)
        print(f"\nthe best: {best_fitness} {best_model}")
        new_pop=[]
        avg_fitness = sum(current_fitness)/pop_size
        print (f"\naverage fittness per Gen {avg_fitness}")
        print('='*60)
        for i in range (pop_size//2):
            parent1 = selection(pop,current_fitness,tournament_size)
            parent2 = selection(pop,current_fitness,tournament_size)

            child1,child2 = crossover(parent1,parent2)

            child1_mutated = mutate(child1,mutation_rate)
            child2_mutated = mutate(child2,mutation_rate)

            new_pop.append(child1_mutated)
            new_pop.append(child2_mutated)

            # child1_fitness = fitness(child1_mutated,geneBoundaries=16)
            # child2_fitness = fitness(child2_mutated,geneBoundaries=16)
        pop = new_pop
        # print(f"pop converg {convergance_of_pop(pop)}")
        if convergance_of_pop(pop) >= convergance or num_gennerations == gennerations:
            finished = True


def main():
    Genetic_algorithm(
        pop_size=1000,
        mutation_rate=0.01,
        tournament_size=10,
        gennerations=300,
        convergance=.99
    )

main()

"testing"