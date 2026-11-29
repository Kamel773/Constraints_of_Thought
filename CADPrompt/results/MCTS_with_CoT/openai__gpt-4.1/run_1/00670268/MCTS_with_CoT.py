import cadquery as cq

# Dimensions
base_diameter = 0.470339
base_height = 0.75
second_diameter = 0.152542
second_height = 0.082627
third_diameter = 0.075981
third_height = 0.190678
offset_from_center = 0.247881

# Create base cylinder centered at origin
base = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)

# The bottom face of the base cylinder is at z=0
# Place the second cylinder on the bottom face, offset from the center by offset_from_center along X
second_cyl_center = (offset_from_center, 0, 0)
second_cyl = (
    cq.Workplane('XY')
    .workplane(offset=0)
    .center(second_cyl_center[0], second_cyl_center[1])
    .circle(second_diameter / 2)
    .extrude(second_height)
)

# The third cylinder is concentric with the second, placed atop the second cylinder
third_cyl = (
    cq.Workplane('XY')
    .workplane(offset=second_height)
    .center(second_cyl_center[0], second_cyl_center[1])
    .circle(third_diameter / 2)
    .extrude(third_height)
)

# Combine all parts
assembly = base.union(second_cyl).union(third_cyl)

# Rotate the entire assembly by -90 degrees around Y-axis
assembly = assembly.rotate((0,0,0), (0,1,0), -90)

# Export
assembly.val().exportStl("MCTS_with_CoT.stl")