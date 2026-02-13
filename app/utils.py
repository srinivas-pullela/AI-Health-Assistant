import numpy as np

def encode_inputs(fever,cough,fatigue,breathing,age,gender,bp,chol):

    fever = 1 if fever=="Yes" else 0
    cough = 1 if cough=="Yes" else 0
    fatigue = 1 if fatigue=="Yes" else 0
    breathing = 1 if breathing=="Yes" else 0

    gender = 1 if gender=="Male" else 0

    bp_map = {"Low":0,"Normal":1,"High":2}
    chol_map = {"Low":0,"Normal":1,"High":2}

    bp = bp_map[bp]
    chol = chol_map[chol]

    return np.array([[fever,cough,fatigue,breathing,
                      age,gender,bp,chol]])
