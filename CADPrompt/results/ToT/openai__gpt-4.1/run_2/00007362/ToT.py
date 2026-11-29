import cadquery as cq

# Dimensions
length = 0.75
width = 0.06429
height = 0.03929

# Create the centered rectangular prism
result = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(True, True, True))
)

# Export to STL
result.val().exportStl('ToT.stl')