import cadquery as cq

diameter = 0.374906
height = 0.1875

# Define the circle parameters
circle_center = (diameter / 2, diameter * 2 - 0.187124)
circle_radius = diameter / 2

# Define the polygon points
polygon_pts = [
    (0, 0),
    (0, diameter),
    ((diameter * 0.7) + 0.01883 - 0.0001, diameter)
]

# Create the polygon (left side of the heart) as a face
def make_face_from_wire(wp):
    w = wp.close()  # Ensure closed wire
    return w.workplane().add(w.ctx.pendingWires[-1]).close().consolidateWires().face()

# Instead, use .polyline(), .close(), and then .consolidateWires().face() on one Workplane
poly_face = cq.Workplane('XY').polyline(polygon_pts).close().consolidateWires().face()

# Create the circle (right lobe of the heart) as a face
circ_face = cq.Workplane('XY').center(*circle_center).circle(circle_radius).consolidateWires().face()

# Combine the two faces into a single 2D face (use union)
combined = poly_face.union(circ_face)

# Extrude to height
solid = combined.extrude(height)

# Center vertically
solid = solid.translate((0, 0, -height / 2))

# Export to STL
solid.val().exportStl("CoT_RS.stl")
