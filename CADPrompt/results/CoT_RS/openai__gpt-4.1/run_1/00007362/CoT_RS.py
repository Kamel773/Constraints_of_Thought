import cadquery as cq

# Define the dimensions
length = 0.75
width = 0.06429
height = 0.03929

# Create a rectangular prism centered at the origin
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export as STL
result.val().exportStl("CoT_RS.stl")