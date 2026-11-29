import cadquery as cq

# Main rectangle parameters
main_length = 1.05
main_width = 0.375
main_height = 0.9

groove_length = 0.6
groove_width = 0.15
groove_height = 0.9  # same as main height

# Create the main rectangle, centered at origin and extruded up
main = (
    cq.Workplane('XY')
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Calculate the X positions for the left and right grooves
x_offset = (main_length / 2) - (groove_length / 2)

groove_y = 0  # Centered in Y

groove_z = 0  # We'll attach at the base

# Left groove (attach to -X face, extrude in -X direction)
left_groove = (
    cq.Workplane('XY')
    .workplane(offset=0)
    .center(-x_offset, 0)
    .rect(groove_length, groove_width)
    .extrude(-groove_height)
)

# Right groove (attach to +X face, extrude in +X direction)
right_groove = (
    cq.Workplane('XY')
    .workplane(offset=0)
    .center(x_offset, 0)
    .rect(groove_length, groove_width)
    .extrude(groove_height)
)

# Combine all parts
result = main.union(left_groove).union(right_groove)

# Export as STL
result.val().exportStl("CoT.stl")
