import cadquery as cq

# Parameters
outer_diameter = 0.533654
height = 0.75
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness
base_thickness = 0.01  # Minimal, thin base
hole_diameter = 0.090144
hole_depth = 0.034616

# Step 1: Create the large outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Hollow out - subtract inner cylinder
inner_cyl = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(height)
)
hollow_cyl = outer_cyl.cut(inner_cyl)

# Step 3: Create and fuse the bottom base (disk) at Z=0
base = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(base_thickness)
)
# Fuse the base to the hollow cylinder
body_with_base = hollow_cyl.union(base)

# Step 4: Cut tiny hole in the center of the bottom base (from Z=0, upward)
hole = (
    cq.Workplane("XY")
    .circle(hole_diameter / 2)
    .extrude(hole_depth)
)
final_obj = body_with_base.cut(hole)

# Export
final_obj.val().exportStl("Const.stl")