# Brains vs AI models, by size

# What: a bar chart with four bars on a log axis: fly synapses, GPT-3 parameters, DeepSeek-V3 parameters and human synapses.

import matplotlib.pyplot as plt

Bar = ["Fruit fly brain\n(syn)", "GPT-3\n(par)", "DeepSeek-V3\n(par)", "Human brain\n(syn)"]
Count = [5e7, 1.75e11, 6.71e11, 1e14] # Represents "more than 10^14" as a numeric baseline

# Sources:
# Fruit Fly : Dorkenwald et al. 2024, Nature 634:124–138 (FlyWire)
# GPT-3: Brown et al. 2020, NeurIPS 33 (arXiv:2005.14165)
# DeepSeek-V3: DeepSeek-AI 2024, Technical Report (arXiv:2412.19437)
# Human Brain: Google Research, 8 Jul 2024

# plot bar, create log axis, create title and y-axis
plt.bar(Bar, Count)
plt.yscale('log')
plt.title("AI-1: Brains vs AI models, by size")
plt.ylabel("Count (synapses or parameters)")

# save to figures/ai_1.png with nothing cut off
plt.savefig("figures/ai_1.png", bbox_inches="tight")
plt.show()
