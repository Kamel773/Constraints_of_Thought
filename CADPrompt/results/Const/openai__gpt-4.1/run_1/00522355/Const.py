import cadquery as cq

# Parameters
outer_diameter = 0.533654
height = 0.75
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness
bottom_thickness = wall_thickness  # Give the bottom a thickness equal to the wall

tiny_hole_diameter = 0.090144
tiny_hole_depth = 0.034616

# Step 1: Create the outer cylinder
cylinder_outer = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Create the inner cylinder (to hollow out the shell)
cylinder_inner = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Step 3: Subtract the inner cylinder to make a hollow shell
hollow_cylinder = cylinder_outer.cut(cylinder_inner)

# Step 4: Create the bottom disk (as a very thin solid)
bottom_disk = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(bottom_thickness)
)

# Step 5: Combine hollow cylinder and bottom disk
closed_cylinder = hollow_cylinder.union(bottom_disk)

# Step 6: Create the tiny hole at the bottom center
# The bottom is at Z=0, so start the hole at Z=0 and extrude up
tiny_hole = (
    cq.Workplane("XY")
    .circle(tiny_hole_diameter / 2)
    .extrude(tiny_hole_depth)
)

# Step 7: Subtract the tiny hole
final_object = closed_cylinder.cut(tiny_hole)

# Export
final_object.val().exportStl("Const.stl")