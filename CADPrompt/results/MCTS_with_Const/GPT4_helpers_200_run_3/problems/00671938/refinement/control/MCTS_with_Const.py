import cadquery as cq
height = 0.75
diameter = 0.419231
radius = diameter / 2
circle1_center = (-0.09259, -0.022198)
circle2_center = (0.082574, 0.01872)
# Create the two circles as separate solids, then union them
cyl1 = cq.Workplane('XY').center(circle1_center[0], circle1_center[1]).circle(radius).extrude(height)
cyl2 = cq.Workplane('XY').center(circle2_center[0], circle2_center[1]).circle(radius).extrude(height)
result = cyl1.union(cyl2)
result.val().exportStl("MCTS_with_Const.stl")
