import cadquery as cq

# Dimensions
outer_diam = 0.533654
wall_thickness = 0.017308
inner_diam = outer_diam - 2 * wall_thickness  # 0.499038
cyl_height = 0.75
base_thickness = 0.017308  # Use wall thickness for closed base thickness
small_hole_diam = 0.090144
small_hole_depth = 0.034616

# 1. Create hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diam / 2)
    .circle(inner_diam / 2)
    .extrude(cyl_height)
)

# 2. Close off the bottom with a disk (full circle, so it covers the entire bottom)
result = (
    result.faces("<Z").workplane()
    .circle(outer_diam / 2)
    .extrude(base_thickness)
    .union(result)  # Ensure base is fused with cylinder
)

# 3. Cut tiny hollow circle (hole) in the middle of the bottom circle, to specified depth
result = (
    result.faces("<Z").workplane()
    .circle(small_hole_diam / 2)
    .cutBlind(-small_hole_depth)
)

# Export as STL
result.val().exportStl("MCTS.stl")