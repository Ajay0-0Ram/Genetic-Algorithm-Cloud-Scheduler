import random
from fitness import eval_fitness

def run_ga(jobs, servers):
    num_jobs = len(jobs)
    num_servers = len(servers)

    #--------------------------------------
    # Initialize the population of solutions
    #--------------------------------------
    population = []
    population_size = min(20, num_servers**num_jobs)

    for i in range(population_size):
        solution = []
        for j in range(num_jobs):
            server = random.randint(0, num_servers - 1)
            solution.append(server)
        population.append(solution)

    #--------------------------------------
    # Repeat until either 100 generations have been reach or no improvement in 10 consecutive generations
    #--------------------------------------
    best_solution = None
    best_fitness = float("inf")
    no_improvement_count = 0
    generation = 0
    population_limit = min(20, num_servers ** num_jobs)

    while generation < 100 and no_improvement_count < 10:
        #--------------------------------------
        # Evaluate the fitness of each solution
        #--------------------------------------
        fitness_values = []
        for solution in population:
            fitness_values.append(eval_fitness(solution, jobs, servers))
        
        #--------------------------------------
        # Select the best half of solutions to be parents
        #--------------------------------------
        #take the best half of the population as parents
        scored_population = []

        for i in range(len(population)):
            pair = (population[i], fitness_values[i])
            scored_population.append(pair)

        #sort by fitness
        scored_population.sort(key=lambda x: x[1]) 

        #take the best half of the population as parents
        num_parents = max(2, len(population) // 2)
        parents = [] 
        for i in range(num_parents):
            parents.append(scored_population[i][0])

        #--------------------------------------
        # One-point crossover of the parents in the middle to create offspring
        #--------------------------------------
        offspring = []

        #don't make too many babies (and reserve space for the best 2)
        while len(offspring) < population_limit - 2:
            parent1 = random.choice(parents)
            parent2 = random.choice(parents)

            crossover_point = num_jobs // 2
            #:crossover_point is everything before the middle
            #crossover_point: is everything after and including the middle
            child1 = parent1[:crossover_point] + parent2[crossover_point:]
            child2 = parent2[:crossover_point] + parent1[crossover_point:]

            if len(offspring) < population_limit - 2:
                offspring.append(child1)

            if len(offspring) < population_limit - 2:
                offspring.append(child2)

        #--------------------------------------
        # Mutate the each job with a probability of 0.1
        #--------------------------------------
        for child in offspring:
            for i in range(num_jobs):
                if random.random() < 0.1:
                    new_server = random.randint(0, num_servers - 1)
                    while new_server == child[i] and num_servers > 1:
                        new_server = random.randint(0, num_servers - 1)
                    child[i] = new_server


        #--------------------------------------
        # Keep either up to either 20 solutions or numserver^num_jobs solutions. (whichever is smaller)
        #--------------------------------------
        new_population = []

        #keep the best 2 solutions
        new_population.append(scored_population[0][0])
        if len(scored_population) > 1:
            new_population.append(scored_population[1][0])

        #fill the rest with offspring
        for child in offspring:
            if len(new_population) < population_limit:
                new_population.append(child)

        population = new_population

        #--------------------------------------
        # Check for improvement 
        #--------------------------------------
        current_best_fitness = scored_population[0][1]

        if current_best_fitness < best_fitness:
            best_fitness = current_best_fitness
            best_solution = scored_population[0][0][:]
            no_improvement_count = 0
        else:
            no_improvement_count += 1

        generation += 1

    return best_solution, best_fitness, generation