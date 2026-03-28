# Group 5 Final Project
# Members:
# - Aditya Ramjas
# 100919041 - Ajay Ramsaran
# - Muhammad Saad

# Uses a Genetic Algorithm to optimally schedule jobs to cloud servers

from ga import run_ga

#get the jobs and servers from the user
num_servers = int(input("Enter the number of servers: "))
num_jobs = int(input("Enter the number of jobs: "))

#server data
servers = []
for i in range(num_servers):
    cpu = int(input(f"Enter the CPU capacity for server {i+1}: "))
    ram = int(input(f"Enter the RAM capacity for server {i+1}: "))
    cost = int(input(f"Enter the cost for using server {i+1}: "))
    servers.append({"cpu": cpu, "ram": ram, "cost": cost})

#job data
jobs = []
for i in range(num_jobs):
    cpu = int(input(f"Enter the CPU requirement for job {i+1}: "))
    ram = int(input(f"Enter the RAM requirement for job {i+1}: "))
    jobs.append({"cpu": cpu, "ram": ram})

best_solution, best_fitness, generation = run_ga(jobs, servers)

print("Best solution:", [server + 1 for server in best_solution])
print("Best fitness:", best_fitness)
print("Generations:", generation)