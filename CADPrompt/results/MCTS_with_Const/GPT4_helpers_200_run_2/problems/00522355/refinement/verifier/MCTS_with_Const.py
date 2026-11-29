import cadquery as cq

# PARAMETERS
outer_diameter = 0.533654
wall_thickness = 0.017308
height = 0.75
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

outer_radius = outer_diameter / 2
inner_radius = (outer_diameter - 2 * wall_thickness) / 2

# 1. Create the main hollow cylinder (open at both ends)
result = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .circle(inner_radius)
    .extrude(height)
)

# 2. Create and fuse a bottom cap (disk) at Z=0, closing the bottom
bottom_cap = (
    cq.Workplane("XY")
    .circle(inner_radius)
    .extrude(wall_thickness)
)

result = result.union(bottom_cap)

# 3. Cut a tiny cylindrical through hole (hollow circle) in the middle of the bottom disk
# The hole starts at the bottom face (Z=0) and cuts upwards for bottom_hole_depth
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(bottom_hole_diameter, bottom_hole_depth)
)

result.val().exportStl("MCTS_with_Const.stl")
