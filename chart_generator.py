import csv
import numpy as np
import matplotlib.pyplot as plt
import collections

def plot_pie(dictionary, title=""): 
    # Data to plot
    labels = []
    sizes = []
    
    for x, y in dictionary.items():
        labels.append(x)
        sizes.append(y)
    
    # Plot
    plt.pie(sizes, autopct='%1.0f%%', shadow=False)
    plt.legend(labels)
    plt.title(title)
    
    plt.axis('equal')
    plt.show()
    

with open('madness2025_1.csv', newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    names = list()
    teams = list()
    seeds = list()
    for row in reader:
        names.append(row[reader.fieldnames[1]])
        team_choice = row[reader.fieldnames[2]]
        teams.append(team_choice.split("over")[0])
        seeds.append(team_choice.split(")")[0][1:])
        print(team_choice.split("over")[0])
        
        
print("\n\n")
team_selections = dict(collections.Counter(teams))
team_selections = dict(sorted(team_selections.items()))
plot_pie(team_selections, "Team Selections")

print(team_selections)

print("\n\n")
seed_selections = dict(collections.Counter(seeds))
seed_selections = dict(sorted(seed_selections.items()))
plot_pie(seed_selections, "Seed Selections")

print(seed_selections)
