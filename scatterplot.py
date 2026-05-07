import matplotlib.pyplot as plt

# ARAT scores
arat_scores = [33, 38, 57, 32]
patients = ['P1', 'P2', 'P3', 'P4']

# Asymmetry data per segment
forearm_asym = [41.1, 22.4, 18.8, 7.0]
shoulder_asym = [4.3, 8.4, 3.4, 0.1]
upper_arm_asym = [19.3, 20.0, 17.2, 9.2]
hand_asym = [38.0, 42.3, 37.7, 10.3]

# Plot settings
fig, axs = plt.subplots(2, 2, figsize=(12, 10))
segments = ['Forearm', 'Shoulder', 'Upper Arm', 'Hand']
asym_data = [forearm_asym, shoulder_asym, upper_arm_asym, hand_asym]
axes = axs.ravel()

# Create one scatter plot per segment
for i, ax in enumerate(axes):
    ax.scatter(asym_data[i], arat_scores, color='cornflowerblue', s=70)
    for j, label in enumerate(patients):
        ax.annotate(label, (asym_data[i][j] + 0.5, arat_scores[j] - 1), fontsize=9)
    ax.set_title(f'{segments[i]} Asymmetry vs ARAT', fontsize=12)
    ax.set_xlabel(f'{segments[i]} Asymmetry (%)')
    ax.set_ylabel('ARAT Score')
    ax.set_xlim(0, max(asym_data[i]) + 10)
    ax.set_ylim(25, 60)
    ax.grid(True)

plt.tight_layout()
plt.show()
