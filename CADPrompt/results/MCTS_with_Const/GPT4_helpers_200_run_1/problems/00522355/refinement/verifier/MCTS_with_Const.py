import cadquery as cq

# Parameters
outer_dia = 0.533654
wall_thickness = 0.017308
height = 0.75
bottom_hole_dia = 0.090144
bottom_hole_depth = 0.034616

inner_dia = outer_dia - 2 * wall_thickness

# Create hollow cylinder (open at both ends)
result = (
    cq.Workplane('XY')
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(height)
)

# Create bottom cap (disk), flush with bottom (z=0)
bottom_cap = (
    cq.Workplane('XY')
    .circle(inner_dia / 2)
    .extrude(wall_thickness)
)

# Fuse bottom cap
result = result.union(bottom_cap)

# Cut tiny hollow circle (hole) in center of bottom (through bottom cap only)
result = (
    result.faces("<Z").workplane(centerOption="CenterOfBoundBox")
    .hole(bottom_hole_dia, bottom_hole_depth)
)

result.val().exportStl("MCTS_with_Const.stl")
