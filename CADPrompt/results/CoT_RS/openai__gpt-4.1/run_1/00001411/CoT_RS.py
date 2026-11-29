import cadquery as cq

# Step 1: Define parameters
height = 1.5
radius = 0.014425

# Step 2: Create the cylinder
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Step 3: Export the model as STL
cylinder.val().exportStl("CoT_RS.stl")