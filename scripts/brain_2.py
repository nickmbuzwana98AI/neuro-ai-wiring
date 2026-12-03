# Time scales in the fly-brain model
# What: a bar chart of the five time scales from the published whole-fly-brain model, in seconds, on a log axis.

import matplotlib.pyplot as plt

# Why: these are the numbers my first model neuron (BRAIN-3) will run on. 
# This chart is the first time the project uses settings from a real brain model rather than counts.

# The data:
#  these are the values in the authors' own code (default_params in model.py, github.com/philshiu/Drosophila_brain_model, MIT licence). 
# The paper is Shiu et al. 2024, Nature 634:210–219.

Quantity = ["Synaptic\ndelay", "Refractory\nperiod", "Synaptic\ntime\nconstant", "Membrane\ntime\nconstant", "One\nsimulated\ntrial"]
time_ms = [1.8, 2.2, 5, 20, 1000] # these are all still in milliseconds here 

# convert them into seconds
time_s = [1.8e-3, 2.2e-3, 5e-3, 20e-3, 1000e-3]

# draw the bars in seconds on a log y-axis, with a title, a y-axis label that includes the unit, and names that don't overlap
plt.bar(Quantity, time_s)
plt.yscale('log')
plt.title("Time scales in the fly-brain model")
plt.ylabel("time(s)")

# save to figures/brain_2.png with nothing cut off
plt.savefig("figures/brain_2.png", bbox_inches="tight")
plt.show()
