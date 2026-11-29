import cadquery as cq

# Step 1: Define the dimensions
length = 0.59437
width = 0.44577
height = 0.37148

# Step 2: Create a rectangular prism (box) with the given dimensions
result = cq.Workplane('XY').box(length, width, height)

# Step 3: Export the solid as an STL file
result.val().exportStl("CoT.stl")
