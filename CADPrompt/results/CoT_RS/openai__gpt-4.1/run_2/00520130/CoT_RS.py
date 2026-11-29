import cadquery as cq

# Main rectangle parameters
main_length = 1.05
main_width = 0.375
main_height = 0.9

# Groove rectangle parameters
small_length = 0.6
small_width = 0.15
small_height = 0.9

down = -1  # For negative extrusion direction

# Create main rectangle block
main = (
    cq.Workplane('XY')
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Calculate positions for the two groove rectangles
x_offset = (main_length/2) - (small_length/2)
y_pos = 0  # Centered in Y

# Left side groove (negative X)
groove_left = (
    cq.Workplane('XY')
    .center(-x_offset, y_pos)
    .rect(small_length, small_width)
    .workplane(offset=0)  # at Z=0
    .extrude(down * small_height)
)

# Right side groove (positive X)
groove_right = (
    cq.Workplane('XY')
    .center(x_offset, y_pos)
    .rect(small_length, small_width)
    .workplane(offset=0)
    .extrude(down * small_height)
)

# Combine all parts
result = main.union(groove_left).union(groove_right)

# Export to STL
result.val().exportStl("CoT_RS.stl")
