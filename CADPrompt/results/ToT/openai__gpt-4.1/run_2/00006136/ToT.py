import cadquery as cq

# Define the points of the right triangle
base = 1.04094
height = 0.465517
triangle_pts = [
    (0, 0),           # First corner
    (base, 0),        # Second corner (along x-axis)
    (0, height),      # Third corner (along y-axis)
]

# Create the triangle and extrude
result = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(0.75)
)

# Export the result as STL
result.val().exportStl("ToT.stl")