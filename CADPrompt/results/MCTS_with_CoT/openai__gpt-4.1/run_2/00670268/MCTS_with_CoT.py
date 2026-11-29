import cadquery as cq

# Dimensions
main_diam = 0.470339
main_height = 0.75
second_diam = 0.152542
second_height = 0.082627
third_diam = 0.075981
third_height = 0.190678
offset_from_edge = 0.247881

# Main cylinder
main = cq.Workplane('XY').circle(main_diam/2).extrude(main_height)

# Calculate offset from center for the second (and third) cylinder
main_radius = main_diam / 2
second_offset = main_radius - offset_from_edge

# Position for second and third cylinder: on top face of main cylinder, offset in X
base_z = main_height
center_x = second_offset
center_y = 0

# Second cylinder
second = (
    cq.Workplane('XY')
    .workplane(offset=base_z)
    .center(center_x, center_y)
    .circle(second_diam/2)
    .extrude(second_height)
)

# Third cylinder (concentric with second, on top of second)
third = (
    cq.Workplane('XY')
    .workplane(offset=base_z + second_height)
    .center(center_x, center_y)
    .circle(third_diam/2)
    .extrude(third_height)
)

# Combine all
result = main.union(second).union(third)

# Rotate the entire assembly by -90 degrees around Y
result = result.rotate((0,0,0), (0,1,0), -90)

result.val().exportStl("MCTS_with_CoT.stl")