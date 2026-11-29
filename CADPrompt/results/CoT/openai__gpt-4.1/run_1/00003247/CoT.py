import cadquery as cq

# Step 1: Define the dimensions
length = 0.3  # along X
width = 0.7   # along Y
height = 0.3  # along Z

# Step 2: Create the rectangular prism (box)
result = cq.Workplane("XY").box(length, width, height)

# Step 3: Export the result as an STL file
result.val().exportStl("CoT.stl")