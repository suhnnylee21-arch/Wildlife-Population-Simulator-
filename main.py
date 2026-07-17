population = 1000
birthrate = 0.20
deathrate = 0.10
carrying_capacity = 1500
years = 10
print('Ecosystem Simulation Starting...')
print('Initial Population:', population)
for year in range(1, years +1): 
     if population > carrying_capacity: 
        current_deathrate = 0.25
        print(f'Year {year}: Population exceeded carrying capacity! Death rate increased.')
     else: 
        current_deathrate = deathrate 
     births = population * birthrate 
     deaths = population * current_deathrate 
     population = population + births - deaths 
     print('Year', year, '- Population:', round(population))
