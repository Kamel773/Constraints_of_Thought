import cadquery as cq

diameter = 0.374906
height = 0.1875
circle_radius = diameter / 2
circle_center_x = diameter / 2
circle_center_y = diameter * 2 - 0.187124
poly_pt1 = (0, 0)
poly_pt2 = (0, diameter)
poly_pt3 = (diameter * 0.7 + 0.01883 - 0.0001, diameter)

# Start a workplane and draw the polygon
wp = cq.Workplane('XY')
polygon = wp.moveTo(*poly_pt1).lineTo(*poly_pt2).lineTo(*poly_pt3).close()
# Now add the circle sketch
combined_sketch = polygon.moveTo(circle_center_x, circle_center_y).circle(circle_radius)
# Extrude the combined wire
solid = combined_sketch.extrude(height)
# Center vertically (along Z) so the solid is centered at Z=0
result = solid.translate((0, 0, -height/2))
result.val().exportStl("MCTS_with_Const.stl")