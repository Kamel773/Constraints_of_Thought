import cadquery as cq

diameter = 0.374906
height = 0.1875

# Circle parameters
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2

# Polygon parameters
poly_pts = [
    (0, 0),
    (0, diameter),
    ((diameter*0.7) + 0.01883 - 0.0001, diameter)
]

# Start with an empty workplane
result = (
    cq.Workplane("XY")
    # Add the circle
    .moveTo(circle_center[0], circle_center[1])
    .circle(circle_radius)
    # Move to polygon start and add polygon
    .moveTo(poly_pts[0][0], poly_pts[0][1])
    .polyline(poly_pts[1:])
    .close()
    # Combine shapes
    .consolidateWires() # Sometimes needed to ensure a single face
    .extrude(height)
    # Center vertically along Z
    .translate((0, 0, -height/2))
)

result.val().exportStl("ToT.stl")