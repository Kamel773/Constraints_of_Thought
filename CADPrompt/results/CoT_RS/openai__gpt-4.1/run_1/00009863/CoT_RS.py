import cadquery as cq

# Create a rectangular prism with the specified dimensions, centered on the origin in the XY plane
length = 1.5
width = 0.83721
height = 0.07849

result = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(True, True, False))
)

# Export the prism as an STL file
result.val().exportStl('CoT_RS.stl')