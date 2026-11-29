import cadquery as cq

# Define the triangle points
base = 1.04094
height = 0.465517
triangle_pts = [
    (0, 0),           # Origin
    (base, 0),        # Base endpoint
    (0, height)       # Height endpoint
]

# Create the 2D triangle and extrude it
result = (
    cq.Workplane("XY")
      .polyline(triangle_pts)
      .close()
      .extrude(0.75)
)

# Export as STL
result.val().exportStl("CoT.stl")