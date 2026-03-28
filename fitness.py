def eval_fitness(solution, jobs, servers):

    num_servers = len(servers)

    # Track total resource usage on each server
    cpu_usage = [0] * num_servers
    ram_usage = [0] * num_servers

    # Add each job's usage to its assigned server
    for job_index, server_index in enumerate(solution):
        cpu_usage[server_index] += jobs[job_index]["cpu"]
        ram_usage[server_index] += jobs[job_index]["ram"]

    #1. Total cost
    total_cost = 0
    for i in range(num_servers):
        if cpu_usage[i] > 0 or ram_usage[i] > 0:
            total_cost += servers[i]["cost"]

    #2. Overload penalty
    overload_penalty = 0
    for i in range(num_servers):
        excess_cpu = max(0, cpu_usage[i] - servers[i]["cpu"])
        excess_ram = max(0, ram_usage[i] - servers[i]["ram"])
        overload_penalty += 1000 * (excess_cpu + excess_ram)

    # 3. Imbalance penalty
    cpu_ratios = []
    ram_ratios = []

    for i in range(num_servers):
        cpu_ratio = cpu_usage[i] / servers[i]["cpu"]
        ram_ratio = ram_usage[i] / servers[i]["ram"]
        cpu_ratios.append(cpu_ratio)
        ram_ratios.append(ram_ratio)

    # Measure between most-loaded and least-loaded servers
    cpu_imbalance = max(cpu_ratios) - min(cpu_ratios)
    ram_imbalance = max(ram_ratios) - min(ram_ratios)

    imbalance_penalty = 10 * cpu_imbalance + 10 * ram_imbalance

    # Return the fitness score (lower is better)
    fitness = total_cost + overload_penalty + imbalance_penalty
    return fitness