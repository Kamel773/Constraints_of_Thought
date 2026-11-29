import cadquery as cq

diameter = 0.374906
height = 0.1875

# Circle parameters
circle_center = (diameter / 2, diameter * 2 - 0.187124)
circle_radius = diameter / 2

# Polygon points
dx = (diameter * 0.7) + 0.01883 - 0.0001
polygon_pts = [
    (0, 0),
    (0, diameter),
    (dx, diameter)
]

# Create the circle face
circle_face = (
    cq.Workplane("XY")
    .moveTo(*circle_center)
    .circle(circle_radius)
    .close()  # close does nothing for circles but is harmless here
    .consolidateWires()
)

# Create the polygon face
polygon_face = (
    cq.Workplane("XY")
    .polyline(polygon_pts)
    .close()
    .consolidateWires()
)

# Combine the wires into a single 2D face
union_face = circle_face.union(polygon_face)

# Extrude to 3D
heart_3d = union_face.extrude(height)

# Center vertically
heart_3d = heart_3d.translate((0, 0, -height / 2))

# Export as STL
heart_3d.val().exportStl("CoT.stl")
