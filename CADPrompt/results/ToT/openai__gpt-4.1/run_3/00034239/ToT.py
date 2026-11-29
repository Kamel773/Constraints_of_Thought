import cadquery as cq

# Dimensions
length = 1.5
width = 1.2
height = 0.15
large_hole_diam = 0.675
small_hole_diam = 0.1968
edge_offset = 0.033

# Base rectangular prism
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Large central hole (centered)
result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .hole(large_hole_diam)
)

# Small hole positions (left and right along X)
x_offset = (length / 2) - edge_offset - (small_hole_diam / 2)

# Left small hole
result = (
    result.faces(">Z").workplane(centerOption="CenterOfMass")
    .pushPoints([(-x_offset, 0), (x_offset, 0)])
    .hole(small_hole_diam)
)

# Export as STL
result.val().exportStl("ToT.stl")