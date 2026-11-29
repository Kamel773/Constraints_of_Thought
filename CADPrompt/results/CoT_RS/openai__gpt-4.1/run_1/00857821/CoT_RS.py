import cadquery as cq

diameter = 0.374906
height = 0.1875

# Define the circle parameters
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2

# Define the polygon points
polygon_pts = [
    (0, 0),
    (0, diameter),
    ((diameter * 0.7) + 0.01883 - 0.0001, diameter)
]

# Create the polygon face
poly_wire = cq.Workplane("XY").polyline(polygon_pts).close().wire()
poly_face = cq.Workplane("XY").add(poly_wire).close().faces().val()

# Create the circle face
circ_face = cq.Workplane("XY").center(*circle_center).circle(circle_radius).faces().val()

# Combine the two faces into a single Workplane
combined_wp = cq.Workplane("XY").add(poly_face).add(circ_face)
combined = combined_wp.combine()

# Extrude the combined faces
heart = combined.extrude(height)

# Center the object vertically
heart = heart.translate((0, 0, -height/2))

# Export as STL
heart.val().exportStl("CoT_RS.stl")
