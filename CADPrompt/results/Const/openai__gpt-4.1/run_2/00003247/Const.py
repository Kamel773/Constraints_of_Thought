import cadquery as cq

# Step 1: Define the dimensions of the rectangular prism
length = 0.3  # X-axis
width = 0.7   # Y-axis
height = 0.3  # Z-axis

# Step 2: Create a 3D rectangular solid (prism) with the specified dimensions
prism = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Export the solid to an STL file
prism.val().exportStl("Const.stl")