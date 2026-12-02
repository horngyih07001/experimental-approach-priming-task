import pandas as p
import expyriment as xpy



PrimingEXP = xpy.design.Experiment(name="Morphological priming")
PrimingEXP.data_variable_names = ["condition", "response", "response", "rt_ms"]
xpy.control.defaults.initialize_delay = 0
xpy.control.initialize(PrimingEXP)



#stimuli dataframe, change the name according to th name of the file
stimuli_df = p.read_csv(stimuli.csv)

