# CHPC Summer School 2026
# Probability & Statistics: Categorical Data & Probability
# On your own (exercise): Titanic

#%%
# Import packages and functions

import numpy as np
from scipy.stats import chi2_contingency

#%%
# Give the contingency table with observed counts			

ctTitanic = np.array([[122, 203], [167, 118], [528, 178], [673, 212]])

#%%
# Do the test for independence

chi2_statistic, p_value, degrees_of_freedom, expected_frequencies = chi2_contingency(ctTitanic)

#%%
# Print the results

print("Pearson's chi-square test for independence")
print(f"Observed frequencies: \n{ctTitanic}")
print(f"Expected frequencies: \n{expected_frequencies}")
print(f"Chi-square statistic: {chi2_statistic:.4f}") 
print(f"p-value:              {p_value}")
print(f"Degrees of freedom:   {degrees_of_freedom}")