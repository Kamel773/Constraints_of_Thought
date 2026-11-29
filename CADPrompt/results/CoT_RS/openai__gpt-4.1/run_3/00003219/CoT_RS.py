import cadquery as cq

# Step 1: Define parameters
height = 1.23718
radius = 0.27226

# Step 2: Create the cylinder
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Step 3: Export as STL
cylinder.val().exportStl("CoT_RS.stl")