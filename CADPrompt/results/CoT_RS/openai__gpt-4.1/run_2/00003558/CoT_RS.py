import cadquery as cq

# Step 1: Define the dimensions
length = 0.59437  # X direction
width = 0.44577   # Y direction
height = 0.37148  # Z direction

# Step 2: Create a rectangular prism (box) with the given dimensions
result = cq.Workplane("XY").box(length, width, height)

# Step 3: Export the result as an STL file
result.val().exportStl("CoT_RS.stl")