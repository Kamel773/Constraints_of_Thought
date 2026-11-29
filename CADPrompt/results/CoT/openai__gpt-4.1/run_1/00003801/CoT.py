import cadquery as cq

# Parameters
outer_diameter = 1.5
height = 0.09494
hole_diameter = 0.93038

# Step 1: Create the outer cylinder
cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Cut the central hole
result = cylinder.faces("<Z").workplane().hole(hole_diameter, height)

# Step 3: Export as STL
result.val().exportStl("CoT.stl")