import cadquery as cq

diameter = 0.374906
height = 0.1875
circle_x = diameter / 2
circle_y = diameter * 2 - 0.187124
circle_r = diameter / 2
poly_pts = [(0, 0), (0, diameter), ((diameter * 0.7) + 0.01883 - 0.0001, diameter)]

# Create the polygon wire
poly_wire = cq.Workplane('XY').polyline(poly_pts).close().wire()
# Create the circle wire
circle_wire = cq.Workplane('XY').center(circle_x, circle_y).circle(circle_r).wire()

# Add wires and consolidate, then create a face
combined_face = (
    cq.Workplane('XY')
    .add(poly_wire)
    .add(circle_wire)
    .consolidateWires()
    .faces()
)

# Extrude the face
result = combined_face.extrude(height).translate((0, 0, -height / 2))

result.val().exportStl('CTP.stl')