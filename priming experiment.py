import pandas as p
import expyriment as xpy

from config import *


#initializing the experiment
PrimingEXP = xpy.design.Experiment(name="Morphological priming", background_colour=BACKGROUND_COLOR, text_font=TEXT_FONT, text_size=TEXT_SIZE)
PrimingEXP.data_variable_names = [
                                "condition",
                                "response",
                                "response",
                                "rt_ms"]

xpy.control.initialize(PrimingEXP)



#Setting up the text screens: introductory instruction, instructions for the training phase, and instructions for the experimental phase
screen_INTRO = xpy.stimuli.TextScreen(heading=INTRO_HEADING, heading_size=TEXT_SIZE+12, text=INTRO_TEXT, position=(0,-180), text_colour=TEXT_COLOR)

screen_TRAINPHASE = xpy.stimuli.TextScreen(heading=TRAIN_HEADING, heading_size=TEXT_SIZE+12, text=TRAIN_TEXT, position=(0,-180), text_colour=TEXT_COLOR)

screen_EXPPHASE = xpy.stimuli.TextScreen(heading=EXP_HEADING, heading_size=TEXT_SIZE+12, text=EXP_TEXT, position=(0,-180), text_colour=TEXT_COLOR)

screen_END = xpy.stimuli.TextLine(END_TEXT, text_size=30)



#Setting up the blank screen, the fixation cross, the '########' mask and a gentle key reminder that will be superposed onto the stimuli screens:
screen_BLANK = xpy.stimuli.BlankScreen()

screen_FIXCROSS = xpy.stimuli.Canvas(size=(600, 300), colour=BACKGROUND_COLOR)      #We have to build Canvas if we want to add the kind reminder after
xpy.stimuli.FixCross(size=(20, 20), line_width=4).plot(screen_FIXCROSS)

screen_MASK = xpy.stimuli.Canvas(size=(600, 300), colour=BACKGROUND_COLOR)
xpy.stimuli.TextLine(text = "########").plot(screen_MASK)

screen_REMINDER = xpy.stimuli.TextLine(text = "LEFT = real word   |  RIGHT = fake word", position=(0, 100), text_size=16, text_colour=(150, 150, 150))
screen_REMINDER.plot(screen_FIXCROSS)
screen_REMINDER.plot(screen_MASK)



###############################################################################################################
#TRAINING STIMULI ZONE  (for BLOCK_TRAIN)
BLOCK_TRAIN= xpy.design.Block()
#For each trial we build:
    #trial.stimuli[0] = fixation cross
    #trial.stimuli[1] = mask
    #trial.stimuli[2] = prime
    #trial.stimuli[3] = target

train_stimuli_df = p.read_csv("stimuli_training.csv")
for index, row in train_stimuli_df.iterrows():                    #iterates over each row of the data frame
    #Each prime-target pair will become a trial of BLOCk_TRAIN
    trial_TRAIN = None
    trial_TRAIN = xpy.design.Trial()

    trial_TRAIN.add_stimulus(screen_FIXCROSS)                        #trial.stimuli[0] = fixcross
    trial_TRAIN.add_stimulus(screen_MASK)                            #trial.stimuli[1] = mask

    prime = xpy.stimuli.Canvas(size=(600, 300), colour=BACKGROUND_COLOR)
    xpy.stimuli.TextLine(text=row['Prime']).plot(prime)
    screen_REMINDER.plot(prime)
    trial_TRAIN.add_stimulus(prime)                          #trial.stimuli[2] = prime

    target = xpy.stimuli.Canvas(size=(600, 300), colour=BACKGROUND_COLOR)
    xpy.stimuli.TextLine(text=row['Target']).plot(target)
    screen_REMINDER.plot(target)
    trial_TRAIN.add_stimulus(target)                                 #trial.stimuli[3] = target

    BLOCK_TRAIN.add_trial(trial_TRAIN)



###############################################################################################################
#STIMULI ZONE
#For each trial we build:
    #trial.stimuli[0] = fixation cross
    #trial.stimuli[1] = mask
    #trial.stimuli[2] = prime (related or not)
    #trial.stimuli[3] = target
BLOCK_EXP= xpy.design.Block()

#1) REAL WORDS:
real_words_df = p.read_csv("stimuli_realwords.csv")
for index, row in real_words_df.iterrows():                    #iterates over each row of the data frame

    #RELATED PRIME TRIALS (real words)                         (for BLOCK_EXP)
    trial = None
    trial = xpy.design.Trial()
    trial.set_factor("Condition", row['Condition'])            #sets the factor related to this trial (condition, prime and target)
    trial.set_factor("Prime", row['Prime'])
    trial.set_factor("Target", row['Target'])

    trial.add_stimulus(screen_FIXCROSS)                        #trial.stimuli[0] = fixcross
    trial.add_stimulus(screen_MASK)                            #trial.stimuli[1] = mask

    related_prime = xpy.stimuli.Canvas(size=(600, 300), colour=BACKGROUND_COLOR)
    xpy.stimuli.TextLine(text=row['Prime']).plot(related_prime)
    screen_REMINDER.plot(related_prime)
    trial.add_stimulus(related_prime)                          #trial.stimuli[2] = related prime

    target = xpy.stimuli.Canvas(size=(600, 300), colour=BACKGROUND_COLOR)
    xpy.stimuli.TextLine(text=row['Target']).plot(target)
    screen_REMINDER.plot(target)
    trial.add_stimulus(target)                                 #trial.stimuli[3] = target

    BLOCK_EXP.add_trial(trial)


    #UNRELATED PRIME TRIALS (real words)                       (for BLOCK_EXP)
    trial = None
    trial = xpy.design.Trial()
    trial.set_factor("Condition", 'Unrelated')                 #sets the factor related to this trial (condition, prime and target)
    trial.set_factor("Prime", row['Prime'])
    trial.set_factor("Target", row['Target'])

    trial.add_stimulus(screen_FIXCROSS)                        #trial.stimuli[0] = fixcross
    trial.add_stimulus(screen_MASK)                            #trial.stimuli[1] = mask

    unrelated_prime = xpy.stimuli.Canvas(size=(600, 300), colour=BACKGROUND_COLOR)
    xpy.stimuli.TextLine(text=row['Unrelated']).plot(unrelated_prime)
    screen_REMINDER.plot(unrelated_prime)
    trial.add_stimulus(related_prime)                          #trial.stimuli[2] = UNrelated prime

    target = xpy.stimuli.Canvas(size=(600, 300), colour=BACKGROUND_COLOR)
    xpy.stimuli.TextLine(text=row['Target']).plot(target)
    screen_REMINDER.plot(target)
    trial.add_stimulus(target)                                 #trial.stimuli[3] = target

    BLOCK_EXP.add_trial(trial)


#2) PSEUDOWORDS:                                               (for BLOCK_EXP)
pseudowords_df = p.read_csv("stimuli_pseudowords.csv")
for index, row in pseudowords_df.iterrows():                    #iterates over each row of the data frame

    trial = None
    trial = xpy.design.Trial()
    trial.set_factor("Condition", 'Pseudoword')                 #sets the factor related to this trial (condition, prime and target)
    trial.set_factor("Prime", row['Prime'])
    trial.set_factor("Target", row['Target'])

    trial.add_stimulus(screen_FIXCROSS)                         #trial.stimuli[0] = fixcross
    trial.add_stimulus(screen_MASK)                             #trial.stimuli[1] = mask

    prime = xpy.stimuli.Canvas(size=(600, 300), colour=BACKGROUND_COLOR)
    xpy.stimuli.TextLine(text=row['Prime']).plot(prime)
    screen_REMINDER.plot(prime)
    trial.add_stimulus(prime)                                   #trial.stimuli[2] = related prime

    target = xpy.stimuli.Canvas(size=(600, 300), colour=BACKGROUND_COLOR)
    xpy.stimuli.TextLine(text=row['Target']).plot(target)
    screen_REMINDER.plot(target)
    trial.add_stimulus(target)                                 #trial.stimuli[3] = target

    BLOCK_EXP.add_trial(trial)


BLOCK_TRAIN.shuffle_trials()            #shuffles all the training trials (one trial = prime+target)
PrimingEXP.add_block(BLOCK_TRAIN)       #the block of shuffled training trials is added to the experiment

BLOCK_EXP.shuffle_trials()            #shuffles all the experimental trials (one trial = prime+target)
PrimingEXP.add_block(BLOCK_EXP)       #the block of shuffled experimental trials is added to the experiment


#PRELOAD ZONE
screen_INTRO.preload()
screen_TRAINPHASE.preload()
screen_EXPPHASE.preload()
screen_FIXCROSS.preload()
screen_MASK.preload()
screen_BLANK.preload()
screen_END.preload()



###############################################################################################################
#EXPERIMENT ZONE
xpy.control.start()

screen_INTRO.present()
PrimingEXP.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])

#TRAINING PHASE
screen_TRAINPHASE.present()
PrimingEXP.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])

for trial in PrimingEXP.blocks[0].trials:              #iterates over each training trial
    trial.stimuli[0].present()                         #Fixation cross
    PrimingEXP.clock.wait(DURATION_FIXCROSS)
    trial.stimuli[1].present()                         #Mask (########)
    PrimingEXP.clock.wait(DURATION_MASK)
    trial.stimuli[2].present()                         #Prime
    PrimingEXP.clock.wait(DURATION_PRIME) 
    trial.stimuli[3].present()                         #Target
    key, response_time_ms = PrimingEXP.keyboard.wait(keys=[xpy.misc.constants.K_LEFT, xpy.misc.constants.K_RIGHT])



#EXPERIMENTAL PHASE
screen_EXPPHASE.present()
PrimingEXP.keyboard.wait(keys=[xpy.misc.constants.K_SPACE])

for trial in PrimingEXP.blocks[1].trials:              #iterates over each experimental trial

    trial.stimuli[0].present()                         #Fixation cross
    PrimingEXP.clock.wait(DURATION_FIXCROSS)
    trial.stimuli[1].present()                         #Mask (########)
    PrimingEXP.clock.wait(DURATION_MASK)
    trial.stimuli[2].present()                         #Prime
    PrimingEXP.clock.wait(DURATION_PRIME)
    trial.stimuli[3].present()                         #Target
    key, response_time_ms = PrimingEXP.keyboard.wait(keys=[xpy.misc.constants.K_LEFT, xpy.misc.constants.K_RIGHT])

    correctness = 0
    if trial.get_factor("Condition") == "Pseudoword":  #If the condition is pseudoword and the participant hit left, correctness = 1 (True)
        if key == xpy.misc.constants.K_RIGHT :
            correctness = 1
    if trial.get_factor("Condition") != "Pseudoword":  #If the condition is not pseudoword (thus a real word) and the participant hit right, correctness = 1 (True)
        if key == xpy.misc.constants.K_LEFT :
            correctness = 1

    #saves : participant ID, condition, response time in ms, left/right, correctness, prime, target
    PrimingEXP.data.add([trial.id, trial.get_factor("Condition"), response_time_ms, key, correctness, trial.get_factor("Prime"), trial.get_factor("Target")])
    PrimingEXP.data.save()

#Ending screen
screen_BLANK.present()
PrimingEXP.clock.wait(1500)
screen_END.present()
PrimingEXP.keyboard.wait()


xpy.control.end()