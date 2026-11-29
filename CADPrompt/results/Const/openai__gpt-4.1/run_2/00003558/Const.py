import cadquery as cq

# Step 1: Define dimensions
length = 0.59437
width = 0.44577
height = 0.37148

# Step 2: Create the rectangular prism (box) with the specified dimensions
result = cq.Workplane('XY').box(length, width, height)

# Export the solid to an STL file
result.val().exportStl("Const.stl")