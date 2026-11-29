import cadquery as cq

# Step 1: Define the required dimensions for the rectangular prism
length = 0.59437
width = 0.44577
height = 0.37148

# Step 2: Create a rectangular prism using the specified dimensions
result = cq.Workplane("XY").box(length, width, height)

# Export the result as an STL file
result.val().exportStl("Const.stl")