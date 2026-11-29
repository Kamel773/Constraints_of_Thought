import cadquery as cq

# Parameters
g_height = 0.75
outer_diameter = 0.533654
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

# Step 1: Create hollow cylinder (tube)
hollow_cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(g_height)
)

# Step 2: Cap the bottom with a solid disk
bottom_cap = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(wall_thickness)
)

# Step 3: Combine the tube and the bottom cap
cylinder_with_bottom = hollow_cylinder.union(bottom_cap)

# Step 4: Cut tiny hollow circle (hole) in the center of the bottom
tiny_hole = (
    cq.Workplane("XY")
    .circle(bottom_hole_diameter / 2)
    .extrude(bottom_hole_depth)
)

final_part = cylinder_with_bottom.cut(tiny_hole)

# Export as STL
final_part.val().exportStl("CoT.stl")
