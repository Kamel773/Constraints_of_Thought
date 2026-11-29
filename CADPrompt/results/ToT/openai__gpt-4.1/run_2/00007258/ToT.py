import cadquery as cq

# Dimensions
length = 0.19091
width = 0.01705
height = 0.75

# Create the centered rectangular prism
prism = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export as STL
prism.val().exportStl("ToT.stl")