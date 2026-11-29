import cadquery as cq
height = 0.75
diameter = 0.419231
radius = diameter / 2.0
circle1_center = (-0.09259, -0.022198)
circle2_center = (0.082574, 0.01872)
wp = cq.Workplane("XY")
wp = wp.moveTo(circle1_center[0], circle1_center[1]).circle(radius)
wp = wp.moveTo(circle2_center[0], circle2_center[1]).circle(radius)
result = wp.extrude(height)
result.val().exportStl("MCTS_with_Const.stl")