import cadquery as cq

# Step 1: Define the dimensions
length = 0.3  # X axis
width = 0.7   # Y axis
height = 0.3  # Z axis

# Step 2: Create the rectangular prism (box)
result = cq.Workplane("XY").box(length, width, height)

# Step 3: Export the solid as STL
result.val().exportStl("CoT_RS.stl")