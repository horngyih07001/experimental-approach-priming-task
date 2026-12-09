# experimental-approach-priming-task
## Welcome to our morphological priming experiment:

To run the experiment, launch *priming experiment.py* from the terminal. Make sure to have *pandas* and *expyriment* packages already downloaded.
To run properly, *priming experiment.py* reads *config.py*, *stimuli_training.csv*, *stimuli_pseudowords.csv* and *stimuli_realwords.csv*, so before running the program, make sure that all these files are in the same folder.


**FILES :**

*priming experiment.py* : core program

*config.py* : the parameters of the program (e.g. texts, colors, duration...)

*stimuli_pseudowords.csv* : 15 stimuli used in the training phase.

*stimuli_pseuwords.csv* : 90 stimuli (pseudoword prime + pseudo target).
	
*stimuli_realwords.csv* : 90 target words, each associated with a related and an unrelated prime. (90 + 90 = 180 stimuli)

*data* : data from running the program on us.

*Priming.pptx* : PowerPoint presentation


Work inspired by Andrews and Lo, 2013

Andrews, S., & Lo, S. (2013). Is morphological priming stronger for transparent than opaque words ? It depends on individual differences in spelling and vocabulary. Journal Of Memory And Language, 68(3), 279‑296. https://doi.org/10.1016/j.jml.2012.12.001


**Compatible versions :**

python : 3.13.15

pandas : 3.0.6

expyriment : 1.0.1


Project by Hongyi Zhang, María Fernanda Baca Martínez and Théo Cathesson.
