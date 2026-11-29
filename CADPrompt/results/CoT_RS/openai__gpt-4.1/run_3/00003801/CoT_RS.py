import cadquery as cq

# Parameters
total_height = 0.09494
outer_diameter = 1.5
hole_diameter = 0.93038

# Step 1: Create the solid cylinder
cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(total_height)

# Step 2: Cut the central hole through the cylinder
cylinder_with_hole = cylinder.faces("<Z").workplane().hole(hole_diameter, total_height)

# Step 3: Export the result as STL
cylinder_with_hole.val().exportStl("CoT_RS.stl")