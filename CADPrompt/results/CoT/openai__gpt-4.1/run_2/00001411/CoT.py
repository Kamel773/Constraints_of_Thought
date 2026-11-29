import cadquery as cq

# Step 1: Define the cylinder parameters
radius = 0.014425  # units
height = 1.5       # units

# Step 2: Create the cylinder
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Step 3: Export the model to STL
cylinder.val().exportStl("CoT.stl")