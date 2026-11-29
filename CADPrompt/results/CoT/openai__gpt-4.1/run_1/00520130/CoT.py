import cadquery as cq

# Main rectangle base parameters
main_length = 1.05
main_width = 0.375
main_height = 0.9

groove_length = 0.6
groove_width = 0.15
groove_height = 0.9

# Create main rectangle, extrude up (Z+)
main = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Positions for the grooves (left and right sides)
# X positions are at +/- (main_length/2), Y is centered
left_x = -main_length/2
right_x = main_length/2

groove_offset_x = (main_length/2) + (groove_length/2)

groove1 = (
    cq.Workplane("XY")
    .center(-groove_offset_x, 0)
    .rect(groove_length, groove_width)
    .workplane(offset=0)
    .extrude(-groove_height)  # Extrude in the negative Z direction (outward)
)

groove2 = (
    cq.Workplane("XY")
    .center(groove_offset_x, 0)
    .rect(groove_length, groove_width)
    .workplane(offset=0)
    .extrude(-groove_height)
)

# Combine all parts together
result = main.union(groove1).union(groove2)

# Export to STL
result.val().exportStl("CoT.stl")
