from cadquery import cq

triangle = cq.Workplane("XY").polygon(3, 0.20312)
result = triangle.extrude(0.75)
rotated_result = result.rotate((0, 1, 0), (0, 0, 0), -90)
rotated_result.val().exportStl("Const.stl")