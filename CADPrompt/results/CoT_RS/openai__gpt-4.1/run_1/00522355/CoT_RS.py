import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.533654
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness
bottom_thickness = wall_thickness  # Use same as wall thickness for bottom
small_hole_diameter = 0.090144
small_hole_depth = 0.034616

# 1. Create the hollow cylinder (tube)
result = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(total_height)
)

# 2. Create the bottom cap (disk) at base
bottom_cap = (
    cq.Workplane("XY")
    .circle(inner_diameter/2)
    .extrude(bottom_thickness)
)

# 3. Union the bottom cap with the tube
result = result.union(bottom_cap)

# 4. Cut the tiny hollow circle (hole) in the center of the bottom cap
hole = (
    cq.Workplane("XY")
    .circle(small_hole_diameter/2)
    .extrude(small_hole_depth)
)

result = result.cut(hole)

# Export
result.val().exportStl("CoT_RS.stl")
