from graphviz import Digraph

# Create a new directed graph using neato engine for fixed positioning
dot = Digraph(comment='State Transitions', engine='sfdp')

# Configure graph appearance for publication quality
dot.attr('graph', overlap='false', splines='curved', sep='+1')
dot.attr('node', shape='circle', style='filled', fillcolor='lightblue',
         fontname='Helvetica', fontsize='12')
dot.attr('edge', fontname='Helvetica', fontsize='10')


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


# Add nodes with fixed horizontal positions
# Spacing of 3 inches between nodes horizontally
horizontal_spacing = 3.0
vertical_position = 0.0

for idx, state in enumerate(node_order):
    time = state_times[state]
    node_size = scale_node_size(time)
    x_pos = idx * horizontal_spacing

    # Add time as label (optional - can remove if you prefer just state names)
    label = f"{state}\n({time}s)"

    # Use pos attribute to fix position (format: "x,y!")
    # The ! at the end means "pin this position"
    dot.node(state, label=label,
             width=str(node_size),
             height=str(node_size),
             fixedsize='true',
             pos=f'{x_pos},{vertical_position}!')

# Find min and max weights for edge scaling
weights = [t[2] for t in transitions]
min_weight = min(weights)
max_weight = max(weights)

# Add edges with varying thickness based on weight
# Track which direction edges go to add curvature
edge_counts = {}
for source, target, weight in transitions:
    # Create a key for this edge direction
    edge_key = (source, target)

    # Count edges between same nodes
    if edge_key not in edge_counts:
        edge_counts[edge_key] = 0
    edge_counts[edge_key] += 1

    # Scale line width between 0.5 and 5.0
    penwidth = 0.5 + (weight - min_weight) / (max_weight - min_weight) * 4.5

    # Check if there's a reverse edge to add curvature
    reverse_key = (target, source)
    has_reverse = any(t[0] == target and t[1] == source for t in transitions)

    # Handle self-loops differently
    if source == target:
        dot.edge(source, target, label=str(weight), penwidth=str(penwidth),
                 headport='ne', tailport='nw')
    elif has_reverse:
        # Add curvature for bidirectional edges to prevent overlap
        # Use dir parameter to control which edge curves which way
        source_idx = node_order.index(source)
        target_idx = node_order.index(target)

        if source_idx < target_idx:
            # Forward edge (left to right) - curve upward
            dot.edge(source, target, label=str(weight), penwidth=str(penwidth),
                     constraint='false', dir='forward')
        else:
            # Backward edge (right to left) - curve downward
            dot.edge(source, target, label=str(weight), penwidth=str(penwidth),
                     constraint='false', dir='forward')
    else:
        # Regular edge
        dot.edge(source, target, label=str(weight), penwidth=str(penwidth),
                 constraint='false')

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
print(f"\nNode order (left to right): {' → '.join(node_order)}")
