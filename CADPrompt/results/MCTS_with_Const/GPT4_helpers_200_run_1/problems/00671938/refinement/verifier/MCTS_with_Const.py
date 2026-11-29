import cadquery as cq
height = 0.75
diameter = 0.419231
radius = diameter / 2.0
center1 = (-0.09259, -0.022198)
center2 = (0.082574, 0.01872)
cyl1 = cq.Workplane("XY").center(center1[0], center1[1]).circle(radius).extrude(height)
cyl2 = cq.Workplane("XY").center(center2[0], center2[1]).circle(radius).extrude(height)
result = cyl1.union(cyl2)
result.val().exportStl("MCTS_with_Const.stl")
