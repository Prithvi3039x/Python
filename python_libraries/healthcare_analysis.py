import numpy as np
#columns: patient1, patient2, patient3
#row : three illustrative timings readings of heart rate

heart_rate = np.array([
    [72,80,85],
    [76,72,84],
    [82,85,90]
])

print(heart_rate.mean(axis=0))
print(heart_rate.max(axis=0))
print(heart_rate>80)

