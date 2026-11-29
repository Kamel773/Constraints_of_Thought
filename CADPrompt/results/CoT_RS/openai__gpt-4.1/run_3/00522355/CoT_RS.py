import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.533654
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

# Step 1: Create the large hollow cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(total_height)
)

# Step 2: Close the bottom with a disk (ring), matching the wall thickness
bottom_disk = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(wall_thickness)
)

# Step 3: Union the bottom disk to the cylinder
cylinder_with_bottom = cylinder.union(bottom_disk)

# Step 4: Cut a tiny hollow circle (hole) at the center of the bottom
cylinder_with_hole = (
    cylinder_with_bottom.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(bottom_hole_diameter, bottom_hole_depth)
)

# Export as STL
cylinder_with_hole.val().exportStl("CoT_RS.stl")
