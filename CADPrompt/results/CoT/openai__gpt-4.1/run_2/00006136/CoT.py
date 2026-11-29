import cadquery as cq

# Define the base and height
base_length = 1.04094
height = 0.465517
extrude_depth = 0.75

# Create a right triangle in the XY plane with one vertex at the origin
triangle_points = [
    (0, 0),
    (base_length, 0),
    (0, height)
]

result = (
    cq.Workplane("XY")
    .polyline(triangle_points)
    .close()
    .extrude(extrude_depth)
)

# Export as STL
result.val().exportStl("CoT.stl")