import cadquery as cq

# Parameters
diameter = 0.374906
height = 0.1875

# Circle parameters
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2

# Polygon points
poly_points = [
    (0, 0),
    (0, diameter),
    ((diameter*0.7) + 0.01883 - 0.0001, diameter)
]

# Create a new 2D workplane for sketching
result = (
    cq.Workplane("XY")
    # Draw the polygon
    .polyline(poly_points)
    .close()
    # Add the circle
    .moveTo(*circle_center)
    .circle(circle_radius)
    # Combine the shapes
    .consolidateWires()
    .extrude(height)
)

# Center the object vertically (along Z)
result = result.translate((0, 0, -height/2))

# Export as STL
result.val().exportStl("MCTS.stl")