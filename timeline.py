import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle
import numpy as np

# Define your activity data
# Each activity has: name, start time (seconds), and duration (seconds)
activities = [
    {'activity': 'Reading', 'start': 0, 'duration': 4},
    {'activity': 'Writing', 'start': 4, 'duration': 10},
    {'activity': 'Reading', 'start': 14, 'duration': 4},
    {'activity': 'Testing', 'start': 18, 'duration': 25},
    {'activity': 'Writing', 'start': 43, 'duration': 8},
    {'activity': 'Reading', 'start': 51, 'duration': 6},
    {'activity': 'Testing', 'start': 57, 'duration': 15},
    {'activity': 'Writing', 'start': 72, 'duration': 12},
    {'activity': 'Reading', 'start': 84, 'duration': 3},
    {'activity': 'Testing', 'start': 87, 'duration': 18}
]

# Define activity types and colors
activity_types = ['Reading', 'Writing', 'Testing']
colors = {
    'Reading': '#4e79a7',
    'Writing': '#f28e2c',
    'Testing': '#e15759'
}

# Create figure and axis
fig, ax = plt.subplots(figsize=(12, 4))

# Map activity types to y-positions
y_pos = {activity: i for i, activity in enumerate(activity_types)}

# Plot each activity as a horizontal bar
for act in activities:
    y = y_pos[act['activity']]
    ax.barh(y, act['duration'], left=act['start'], height=0.6,
            color=colors[act['activity']], edgecolor='white', linewidth=1)

# Customize the plot
ax.set_yticks(range(len(activity_types)))
ax.set_yticklabels(activity_types)
ax.set_xlabel('Time (seconds)', fontsize=12)
ax.set_ylabel('Activity', fontsize=12)
ax.set_title('User Activity Timeline', fontsize=14, fontweight='bold', pad=20)

# Add grid for better readability
ax.grid(axis='x', alpha=0.3, linestyle='--')
ax.set_axisbelow(True)

# Set x-axis limits with some padding
max_time = max(act['start'] + act['duration'] for act in activities)
ax.set_xlim(0, max_time + 5)

# Create legend
legend_elements = [mpatches.Patch(facecolor=colors[act], label=act)
                   for act in activity_types]
ax.legend(handles=legend_elements, loc='upper right', frameon=True,
          fancybox=True, shadow=True)

# Improve layout
plt.tight_layout()

# Save the figure in multiple formats for your paper
plt.savefig('gantt_chart.png', dpi=300, bbox_inches='tight')
plt.savefig('gantt_chart.pdf', bbox_inches='tight')
plt.savefig('gantt_chart.svg', bbox_inches='tight')

plt.show()

print("Gantt chart saved as gantt_chart.png, .pdf, and .svg")
