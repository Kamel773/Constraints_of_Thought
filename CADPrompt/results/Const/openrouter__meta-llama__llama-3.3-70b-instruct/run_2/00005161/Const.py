from cadquery import cq

cylinder1_diameter = 0.38527
radius1 = cylinder1_diameter / 2
cylinder1_height = 0.256849
cylinder1 = cq.Workplane("XY").circle(radius1).extrude(cylinder1_height)

cylinder2_diameter = 0.256849
radius2 = cylinder2_diameter / 2
cylinder2_height = 0.493151
cylinder2 = (cq.Workplane("XY").circle(radius2).extrude(cylinder2_height)).translate((0, 0, cylinder1_height))

object = cylinder1.union(cylinder2)
result = object.val()
result.exportStl("Const.stl")