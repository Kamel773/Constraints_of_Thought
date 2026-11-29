import cadquery as cq

# Define the right triangle points
base = 1.04094
height = 0.465517
triangle_pts = [
    (0, 0),
    (base, 0),
    (0, height)
]

# Create the triangle and extrude
result = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(0.75)
)

# Export as STL
result.val().exportStl("ToT.stl")