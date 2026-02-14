# DAY-4-Challenge-Cyber-Activity-Risk-Analyzer-
This problem is based on the analysis of the scores of login activity of a student. Each login session generates some values representing the intensity of the activity. These values have to be classified in risk categories. A personal security filter based on the last digit of the register number will be applied. A program should be developed to generate a complete report of the results.
First, an integer array of activity scores is given. Each score is checked in a for loop and checks the following conditions :
If a negative score, it is discarded as invalid data
If 0-30, it is entered into the low_risk list
If 31-60, it is entered into the medium_risk
If 61-100, it is entered into the high_risk
If > 100 it is entered into critical_risk
Since my register digit D = 1 (odd), I used the ODD rule
After segregation, I threw away everything that was Critical Risk
Only Low, Medium and High Risk are maintained

