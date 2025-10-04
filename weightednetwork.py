from graphviz import Digraph

# Create a new directed graph
dot = Digraph(comment='State Transitions')


# Configure graph appearance for publication quality
dot.attr(rankdir='LR')  # Left to right layout
dot.attr('graph', splines='true')  # Allow curved edges
dot.attr('node', shape='circle', style='filled', fillcolor='lightblue',
         fontname='Helvetica', fontsize='12')
dot.attr('edge', fontname='Helvetica', fontsize='10')
dot.attr(ranksep='1.5')  # Space between ranks (horizontal spacing)


# Define states and time spent in each (in seconds)
state_times = {
    'ACT': 1047.00,
    'LB': 13.00,
    'MP': 66.00,
    'UN': 632.00,
}


# Define the order you want nodes to appear (left to right)
node_order = ['UN', 'MP', 'ACT', 'LB']

# Define transitions with weights (frequency counts)
transitions = [
    ('ACT', 'LB', 1),
    ('ACT', 'MP', 4),
    ('ACT', 'UN', 10),
    ('MP', 'ACT', 4),
    ('MP', 'UN', 3),
    ('UN', 'ACT', 11),
    ('UN', 'MP', 3),
]


# Calculate node sizes based on time spent
# Scale between 0.5 and 2.5 inches
min_time = min(state_times.values())
max_time = max(state_times.values())


def scale_node_size(time):
    """Scale node size between 0.5 and 2.5 based on time spent"""
    if max_time == min_time:
        return 1.5
    return 0.5 + (time - min_time) / (max_time - min_time) * 2.0


# Add nodes with varying sizes
for state, time in state_times.items():
    node_size = scale_node_size(time)
    # Add time as label (optional - can remove if you prefer just state names)
    label = f"{state}\n({time}s)"
    dot.node(state, label=label, width=str(node_size), height=str(node_size),
             fixedsize='true')

# Create invisible edges to force ordering from left to right
for i in range(len(node_order) - 1):
    dot.edge(node_order[i], node_order[i + 1], style='invis')

# Find min and max weights for edge scaling
weights = [t[2] for t in transitions]
min_weight = min(weights)
max_weight = max(weights)

# Add edges with varying thickness based on weight
for source, target, weight in transitions:
    # Scale line width between 0.5 and 5.0
    penwidth = 0.5 + (weight - min_weight) / (max_weight - min_weight) * 4.5

    # Add label showing the transition count
    dot.edge(source, target, label=str(weight), penwidth=str(penwidth))

# Render the graph
# This will create both a PDF and PNG file
dot.render('state_transitions', format='pdf', cleanup=True)
dot.render('state_transitions', format='png', cleanup=True)

# You can also save as SVG (vector format, great for papers)
dot.render('state_transitions', format='svg', cleanup=True)

# Display the graph (if running in Jupyter)
# dot

print("Graph saved as state_transitions.pdf, .png, and .svg")
print("\nNode sizes based on time spent:")
for state, time in sorted(state_times.items(), key=lambda x: x[1], reverse=True):
    print(f"  {state}: {time}s (size: {scale_node_size(time):.2f} inches)")
