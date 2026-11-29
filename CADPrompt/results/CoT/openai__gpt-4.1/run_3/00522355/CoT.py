import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.533654
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness

# 1. Create the large hollow cylinder (tube)
cyl = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(total_height)
)

# 2. Close the bottom of the cylinder with a solid disk
bottom_disk = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(wall_thickness)
)

# Union the bottom disk to the tube
cyl_with_bottom = cyl.union(bottom_disk)

# 3. Create the tiny hollow circle (hole) at the center of the bottom disk
hole_diameter = 0.090144
hole_depth = 0.034616

cyl_with_hole = (
    cyl_with_bottom.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter, depth=hole_depth)
)

# Export to STL
cyl_with_hole.val().exportStl("CoT.stl")
