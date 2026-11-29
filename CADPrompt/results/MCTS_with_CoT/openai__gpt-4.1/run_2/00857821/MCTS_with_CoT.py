import cadquery as cq
diameter = 0.374906
height = 0.1875
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2
poly_pt1 = (0, 0)
poly_pt2 = (0, diameter)
poly_pt3 = ((diameter * 0.7) + 0.01883 - 0.0001, diameter)
polygon_pts = [poly_pt1, poly_pt2, poly_pt3]
wp = cq.Workplane('XY')
circle_wire = wp.moveTo(circle_center[0], circle_center[1]).circle(circle_radius).val()
polygon_wire = cq.Workplane('XY').polyline(polygon_pts).close().val()
combined_wire = circle_wire.fuse(polygon_wire)
combined = cq.Workplane('XY').add(combined_wire).extrude(height)
bbox = combined.val().BoundingBox()
center_z = (bbox.zmax + bbox.zmin) / 2
solid = combined.translate((0, 0, -center_z))
solid.val().exportStl("MCTS_with_CoT.stl")