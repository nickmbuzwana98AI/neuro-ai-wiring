# a bar chart of how many neurons four animals have.

import matplotlib.pyplot as plt

animal = ["Worm\n(C. elegans)", "Fruit Fly\n(adult)", "Mouse", "Human\n(adult male)"]  
Neurons = [302, 139255, 7.1e7,86.1e9]

# sources:
# Worm: White et al. 1986, Phil. Trans. R. Soc. Lond. B 314:1–340
# Fly: Dorkenwald et al. 2024, Nature 634:124–138 (FlyWire)
# Mouse: Herculano-Houzel, Mota & Lent 2006, PNAS 103:12138–12143
# Human: Azevedo et al. 2009, J. Comp. Neurol. 513:532–541

#plot bar
plt.bar(animal, Neurons)

# create log axis
plt.yscale('log')

# create title and axis
plt.title("Animals and their Neuron Count")
plt.xlabel("Animal")
plt.ylabel("Neuron Count")

# save the figure
plt.savefig("figures/brain_1.png", bbox_inches="tight")

plt.show()
