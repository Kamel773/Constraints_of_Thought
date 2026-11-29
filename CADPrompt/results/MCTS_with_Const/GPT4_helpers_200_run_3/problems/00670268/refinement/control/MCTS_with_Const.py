import cadquery as cq

# Dimensions
main_diam = 0.470339
main_height = 0.75
small_diam = 0.152542
small_height = 0.082627
third_diam = 0.075981
third_height = 0.190678
padding = 0.247881

# Main cylinder (centered at origin)
main_cyl = cq.Workplane("XY").circle(main_diam / 2).extrude(main_height)

# Calculate offset of second cylinder from center along X so its edge is padding from the main cylinder's edge
# offset = (main_diam/2) - padding - (small_diam/2)
offset_x = (main_diam / 2) - padding - (small_diam / 2)

# Second cylinder: on bottom face (z=0), at (offset_x, 0, 0), protruding BELOW z=0
second_cyl = (
    cq.Workplane("XY")
    .center(offset_x, 0)
    .circle(small_diam / 2)
    .extrude(-small_height)
)

# Third cylinder: concentric with second, start at base of second (z=-small_height), protrude further BELOW
third_cyl = (
    cq.Workplane("XY")
    .center(offset_x, 0)
    .workplane(offset=-small_height)
    .circle(third_diam / 2)
    .extrude(-third_height)
)

# Union all solids
assembly = main_cyl.union(second_cyl).union(third_cyl)

# Rotate entire assembly by -90 deg about Y axis
result = assembly.rotate((0,0,0), (0,1,0), -90)

result.val().exportStl("MCTS_with_Const.stl")
