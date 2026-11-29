import cadquery as cq

# Step 1: Define the cylinder parameters
height = 1.5
radius = 0.014425

# Step 2: Create the cylinder
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Step 3: Export the cylinder as an STL file
cylinder.val().exportStl("CoT_RS.stl")