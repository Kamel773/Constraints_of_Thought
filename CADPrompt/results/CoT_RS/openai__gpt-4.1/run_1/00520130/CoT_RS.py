import cadquery as cq

# Main rectangle parameters
main_length = 1.05
main_width = 0.375
main_height = 0.9

# Groove rectangle parameters
side_length = 0.6
side_width = 0.15
side_height = 0.9

# Create the main rectangle
main = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Left groove position (centered vertically, flush with left side)
left_x = - (main_length / 2 + side_length / 2)
left_y = 0
left_groove = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .center(left_x, left_y)
    .rect(side_length, side_width)
    .extrude(-side_height)  # Extrude in negative Z direction (opposite)
)

# Right groove position (centered vertically, flush with right side)
right_x = main_length / 2 + side_length / 2
right_y = 0
right_groove = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .center(right_x, right_y)
    .rect(side_length, side_width)
    .extrude(-side_height)  # Extrude in negative Z direction (opposite)
)

# Combine all parts
assembly = main.union(left_groove).union(right_groove)

# Export as STL
assembly.val().exportStl("CoT_RS.stl")
