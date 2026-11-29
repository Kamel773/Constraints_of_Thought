from cadquery import cq

diameter = 0.419231
height = 0.75
radius = diameter / 2

circle1_center = (-0.09259, -0.022198)
circle2_center = (0.082574, 0.01872)

cylinder1 = (cq.Workplane("XY")
               .circle(radius).extrude(height)
               .translate((circle1_center[0], circle1_center[1], height/2)))

cylinder2 = (cq.Workplane("XY")
               .circle(radius).extrude(height)
               .translate((circle2_center[0], circle2_center[1], height/2)))

result = cylinder1.union(cylinder2)
result.val().exportStl("Const.stl")