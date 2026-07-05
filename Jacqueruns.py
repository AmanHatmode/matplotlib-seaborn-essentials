import matplotlib.pyplot as plt
years=[1996,1998,2000,2003,2005,2007,2010]
Runs=[758,1262,1550,2350,1527,1807,1830]

plt.xlabel("Year")
plt.plot(years,Runs)
plt.ylabel("Runs Scored")
plt.title("Jacques Kallis International Runs by year")
plt.show()