import cadquery as cq

# Dimensions in meters
length = 0.61135
width = 0.36026
height = 0.33843

# Create a centered rectangular prism (box)
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")