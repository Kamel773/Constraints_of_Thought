import cadquery as cq

# Step 1: Define parameters
radius = 0.27226
height = 1.23718

# Step 2: Create the cylinder
result = cq.Workplane("XY").circle(radius).extrude(height)

# Export the result as STL
result.val().exportStl("Const.stl")