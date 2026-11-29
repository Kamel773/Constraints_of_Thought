import cadquery as cq

# Define the parameters
base_length = 1.04094
height = 0.465517
extrude_depth = 0.75

# Create a right triangle in the XY plane, with the right angle at the origin
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (base_length, 0), (0, height), (0, 0)])
    .close()
    .extrude(extrude_depth)
)

# Export as STL
triangle.val().exportStl("ToT.stl")