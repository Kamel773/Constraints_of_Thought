import cadquery as cq
# Base rectangle dimensions
base_length = 0.75
base_width = 0.75
base_height = 0.00195
# Second rectangle dimensions
rect2_length = 0.281257
rect2_width = 0.0625
# Create base plate
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
# Calculate position for the second rectangle
# The base plate is centered at (0,0), so its right edge is at x = base_length/2
# The second rectangle's left edge should be flush with this, and its bottom edge centered halfway up the base plate
rect2_x = base_length/2 + rect2_length/2
rect2_y = 0  # Centered vertically
# Add second rectangle as a protrusion
result = result.union(
    cq.Workplane('XY')
    .center(rect2_x, rect2_y)
    .rect(rect2_length, rect2_width)
    .extrude(base_height)
)
result.val().exportStl("MCTS_with_CoT.stl")