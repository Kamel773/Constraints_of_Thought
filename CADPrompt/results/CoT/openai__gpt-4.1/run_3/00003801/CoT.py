import cadquery as cq

# Parameters
outer_diameter = 1.5
height = 0.09494
hole_diameter = 0.93038

# Step 1: Create the main cylinder
cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Create the central hole
cylinder = cylinder.faces("<Z").workplane().hole(hole_diameter, height)

# Step 3: Export to STL
cylinder.val().exportStl("CoT.stl")