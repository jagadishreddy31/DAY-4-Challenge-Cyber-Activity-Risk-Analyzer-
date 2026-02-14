
D = 1
print("Register Digit (D):", D)

N = int(input("Enter number of scores: "))

scores = [0]* N
for i in range(N):
    scores[i] = int(input(f"Enter the score [{i+1}] :"))


low_risk = []
medium_risk = []
high_risk = []
critical_risk = []


valid_count = 0
ignored_count = 0
removed_due_to_personalization = 0


for score in scores:

    if score < 0:
        ignored_count = ignored_count + 1

    else:
        valid_count = valid_count + 1

        if score >= 0 and score <= 30:
            low_risk = low_risk + [score]

        elif score >= 31 and score <= 60:
            medium_risk = medium_risk + [score]

        elif score >= 61 and score <= 100:
            high_risk = high_risk + [score]

        else:
            critical_risk = critical_risk + [score]

print("\nBefore Personalized Filtering:")
print("Low Risk:", low_risk)
print("Medium Risk:", medium_risk)
print("High Risk:", high_risk)
print("Critical Risk:", critical_risk)


if D % 2 != 0:


    for value in critical_risk:
        removed_due_to_personalization = removed_due_to_personalization + 1

    critical_risk = []

print("\nAfter Personalized Filtering:")
print("Low Risk:", low_risk)
print("Medium Risk:", medium_risk)
print("High Risk:", high_risk)
print("Critical Risk:", critical_risk)

print("\nTotal Valid Entries:", valid_count)
print("Ignored Entries:", ignored_count)
print("Removed Due to Personalization:", removed_due_to_personalization)
