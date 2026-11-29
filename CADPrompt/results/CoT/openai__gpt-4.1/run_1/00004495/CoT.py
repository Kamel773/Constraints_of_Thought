import cadquery as cq

# Parameters
total_height = 0.75
outer_diameter = 0.85714
inner_diameter = 0.535714

# Step 1: Create the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(total_height)

# Step 2: Hollow out the cylinder by cutting the inner hole
hollow_cylinder = outer_cylinder.faces('>Z').workplane().hole(inner_diameter)

# Step 3: Export the result as STL
hollow_cylinder.val().exportStl("CoT.stl")