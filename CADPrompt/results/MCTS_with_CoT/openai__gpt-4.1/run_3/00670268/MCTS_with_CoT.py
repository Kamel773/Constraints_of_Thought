import cadquery as cq

# Main cylinder parameters
main_diam = 0.470339
main_height = 0.75

# Second cylinder parameters
second_diam = 0.152542
second_height = 0.082627

# Third cylinder parameters
third_diam = 0.075981
third_height = 0.190678

# Padding from edge
padding = 0.247881

# Compute offset for second cylinder (from main cylinder center)
offset_x = (main_diam / 2) - (second_diam / 2) - padding

# Create main cylinder at origin (centered)
result = cq.Workplane("XY").circle(main_diam / 2).extrude(main_height)

# Add the second cylinder on the top face, offset along x
result = result.union(
    cq.Workplane("XY")
    .center(offset_x, 0)
    .workplane(offset=main_height/2)
    .circle(second_diam/2)
    .extrude(second_height)
)

# Add the third cylinder, concentric with the second, starting at its top face
result = result.union(
    cq.Workplane("XY")
    .center(offset_x, 0)
    .workplane(offset=main_height/2 + second_height)
    .circle(third_diam/2)
    .extrude(third_height)
)

# Rotate the assembly by -90 deg around the Y axis
result = result.rotate((0,0,0), (0,1,0), -90)

result.val().exportStl("MCTS_with_CoT.stl")