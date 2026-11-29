import cadquery as cq

# Create a rectangular prism (box) of the specified dimensions
# Length (X): 1.5 units
# Width (Y): 0.83721 units
# Height (Z): 0.07849 units
# The box will be centered on the origin.
result = (
    cq.Workplane("XY")
    .box(1.5, 0.83721, 0.07849, centered=(True, True, False))
)

# Export the resulting solid as an STL file
result.val().exportStl("CoT_RS.stl")