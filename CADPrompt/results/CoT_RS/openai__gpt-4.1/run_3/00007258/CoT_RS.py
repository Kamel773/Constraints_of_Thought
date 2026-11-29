import cadquery as cq

# Define dimensions
length = 0.19091
width = 0.01705
height = 0.75

# Create a rectangular prism centered at the origin
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export as STL
result.val().exportStl("CoT_RS.stl")