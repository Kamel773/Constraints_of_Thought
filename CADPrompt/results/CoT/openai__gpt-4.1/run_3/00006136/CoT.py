import cadquery as cq

# Define the points of the right triangle
base = 1.04094
height = 0.465517
points = [
    (0, 0),                # First corner (origin)
    (base, 0),             # Second corner (base length)
    (0, height),           # Third corner (height)
]

# Create the triangle, close the loop, and extrude
result = (
    cq.Workplane("XY")
    .polyline(points + [points[0]])  # Close the triangle
    .close()
    .extrude(0.75)
)

# Export to STL
result.val().exportStl("CoT.stl")
