import cadquery as cq

diameter = 0.374906
height = 0.1875
circle_center_x = diameter / 2
circle_center_y = diameter * 2 - 0.187124
circle_radius = diameter / 2
poly_pts = [(0, 0), (0, diameter), (diameter * 0.7 + 0.01883 - 0.0001, diameter)]

# Fix: extrude each 2D object before unioning (union needs solids, not wires)
poly_solid = cq.Workplane('XY').polyline(poly_pts).close().extrude(height)
circ_solid = cq.Workplane('XY').center(circle_center_x, circle_center_y).circle(circle_radius).extrude(height)

result = poly_solid.union(circ_solid).translate((0, 0, -height / 2))
result.val().exportStl('CTP.stl')