import cadquery as cq

# Dimensions
base = 1.04094
height = 0.465517
extrude_depth = 0.75

# Create the right triangle in the XY plane, with one corner at (0, 0)
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
    .extrude(extrude_depth)
)

# Export as STL
triangle.val().exportStl("CoT_RS.stl")
