# neuro-ai-wiring

A learning project building toward software that simulates nervous systems from their wiring maps, and builds AI from what those circuits do.

It has two sides that grow together:

- **Brain side:** turn a real wiring map (which neuron connects to which) into a running simulation.
- **AI side:** find things real brain circuits can do that today's AI can't, measure them, and build them into AI. This side builds toward AGI (artificial general intelligence).

This repo is the early groundwork for NeuroDynamix, a company I plan to found to build AGI and whole brain emulation side by side. I'm learning scientific computing from scratch, and the commit history is the record of that.

## The plan

The project is at **stage 1 of 5**. Stages 2 to 5 are plans, not results.

| Stage | Brain side | AI side |
|---|---|---|
| 1. Neuron models | one model neuron, using real numbers from a published fly-brain model | the artificial neuron, taught a simple rule |
| 2. Small circuits | a few model neurons wired together | a small network learns one task, then a second; measure how much of the first it forgets |
| 3. Worm | the worm's 302-neuron wiring map, simulated | the worm circuit steering a simulated body |
| 4. Fly | the whole fly brain driving a simulated body | learning without forgetting, compared with standard AI |
| 5. Toolkit | load any wiring map, run it, check it against real recordings | brain-derived AI methods and brain-vs-AI tests |

The wiring maps come from the labs that made them. This project simulates them; it doesn't map brains.

## Figures

### How many neurons four animals have

![Bar chart on a log axis: worm 302 neurons, fruit fly 139,255, mouse about 71 million, human about 86.1 billion](figures/brain_1.png)

The y-axis is a log axis: each step up is ten times bigger. Without it, the worm's bar would be invisible next to the human's.

| Animal | Neurons | Source |
|---|---|---|
| Worm (*C. elegans*, hermaphrodite) | 302 | White et al. 1986, *Phil. Trans. R. Soc. Lond. B* 314:1–340 |
| Fruit fly (adult) | 139,255 | Dorkenwald et al. 2024, *Nature* 634:124–138 (FlyWire) |
| Mouse | about 71 million | Herculano-Houzel, Mota & Lent 2006, *PNAS* 103:12138–12143 |
| Human (adult male) | about 86.1 billion (± 8.1 billion) | Azevedo et al. 2009, *J. Comp. Neurol.* 513:532–541 |

### Brains vs AI models, by size

![Bar chart on a log axis: fruit fly 50 million synapses, GPT-3 175 billion parameters, DeepSeek-V3 671 billion parameters, human brain more than 100 trillion synapses](figures/ai_1.png)

- **syn** = synapses: the connections between neurons in a real brain.
- **par** = parameters: the adjustable numbers inside an AI model, set during training.

A synapse and a parameter are not the same thing, so this chart compares size, not ability.

| Bar | Count | Source |
|---|---|---|
| Fruit fly brain | 50 million chemical synapses (5 × 10⁷) | Dorkenwald et al. 2024, *Nature* 634:124–138 (FlyWire) |
| GPT-3 | 175 billion parameters (1.75 × 10¹¹) | Brown et al. 2020, NeurIPS 33 (arXiv:2005.14165) |
| DeepSeek-V3 | 671 billion parameters in total (6.71 × 10¹¹); 37 billion are used for each word piece | DeepSeek-AI 2024, DeepSeek-V3 Technical Report (arXiv:2412.19437) |
| Human brain | more than 100 trillion synapses (10¹⁴), an estimate; the chart draws it at 10¹⁴ | Google Research, "Mouse brain research is helping us better understand human minds", 8 Jul 2024 |

## Make the figures yourself

You need Python 3 and matplotlib:

```
pip install matplotlib
```

Then, from the top folder of this repo, each figure takes one command:

| Figure | Command |
|---|---|
| `figures/brain_1.png` | `python scripts/brain_1.py` |
| `figures/ai_1.png` | `python scripts/ai_1.py` |

Each script saves the figure, then opens it in a window; close the window to finish. Tested with Python 3.15.2 and matplotlib 3.11.2 on Windows 10.

## What's in the repo

```
scripts/   one script per figure, named after its ticket (brain_1.py makes brain_1.png)
figures/   the saved figures
```
