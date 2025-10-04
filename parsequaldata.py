import pandas as pd
from collections import defaultdict

# Load your spreadsheet
# For CSV files:
df = pd.read_csv('scratch.csv')

# For Excel files, use one of these instead:
# df = pd.read_excel('your_data.xlsx')
# df = pd.read_excel('your_data.xlsx', sheet_name='Sheet1')

# Specify your column names
STATE_COLUMN = 'polya'  # Name of column with state values
TIME_COLUMN = 'dur'  # Name of column with time/duration values

# Extract the relevant columns
states = df[STATE_COLUMN].tolist()
times = df[TIME_COLUMN].tolist()

# Calculate total time spent in each state
state_times = defaultdict(float)
for state, time in zip(states, times):
    state_times[state] += time

# Calculate state transitions
transitions = defaultdict(int)
for i in range(len(states) - 1):
    current_state = states[i]
    next_state = states[i + 1]

    # Only count if there's an actual transition
    if current_state != next_state:
        transition_key = (current_state, next_state)
        transitions[transition_key] += 1

# Print results
print("=" * 60)
print("STATE TIMES (for node sizes)")
print("=" * 60)
for state, total_time in sorted(state_times.items()):
    print(f"{state}: {total_time:.2f} seconds")

print("\n" + "=" * 60)
print("STATE TRANSITIONS (for edge weights)")
print("=" * 60)
for (source, target), count in sorted(transitions.items()):
    print(f"{source} → {target}: {count} transitions")

# Generate Python dictionaries for easy copy-paste into graphviz code
print("\n" + "=" * 60)
print("COPY-PASTE INTO GRAPHVIZ CODE:")
print("=" * 60)

print("\n# State times for node sizes")
print("state_times = {")
for state, total_time in sorted(state_times.items()):
    print(f"    '{state}': {total_time:.2f},")
print("}")

print("\n# Transitions for edge weights")
print("transitions = [")
for (source, target), count in sorted(transitions.items()):
    print(f"    ('{source}', '{target}', {count}),")
print("]")

# Optional: Save results to a file
with open('transition_analysis.txt', 'w') as f:
    f.write("STATE TIMES\n")
    f.write("=" * 60 + "\n")
    for state, total_time in sorted(state_times.items()):
        f.write(f"{state}: {total_time:.2f} seconds\n")

    f.write("\nSTATE TRANSITIONS\n")
    f.write("=" * 60 + "\n")
    for (source, target), count in sorted(transitions.items()):
        f.write(f"{source} → {target}: {count} transitions\n")

print("\n✓ Results also saved to 'transition_analysis.txt'")

# Optional: Create a summary DataFrame
summary_df = pd.DataFrame([
    {'Source': src, 'Target': tgt, 'Count': cnt}
    for (src, tgt), cnt in transitions.items()
])
summary_df.to_csv('transition_summary.csv', index=False)
print("✓ Transition summary saved to 'transition_summary.csv'")
