import cadquery as cq

# Create a rectangular prism (box) with specified dimensions
# Length (X): 0.75 units
# Width (Y): 0.0075 units
# Height (Z): 0.075 units
# The box is centered at the origin by default in CadQuery
prism = (
    cq.Workplane("XY")
    .box(0.75, 0.0075, 0.075, centered=(True, True, True))
)

# Export the result as an STL file
prism.val().exportStl("CoT_RS.stl")
