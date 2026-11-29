from cadquery import cq

diameter = 0.419231
height = 0.75
radius = diameter / 2

cylinder1 = (cq.Workplane("XY")
              .circle(radius).extrude(height)
              .translate((-0.09259, -0.022198, height/2)))

cylinder2 = (cq.Workplane("XY")
              .circle(radius).extrude(height)
              .translate((0.082574, 0.01872, height/2)))

result = cylinder1.union(cylinder2)
result.val().exportStl("Const.stl")