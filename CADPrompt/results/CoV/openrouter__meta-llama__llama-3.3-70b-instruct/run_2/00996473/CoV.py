import cadquery as cq
result = cq.Workplane('XY').box(1.5, 0.40625, 0.023438)
hole = cq.Workplane('XY').circle(0.046875/2).extrude(-0.023438)
result = result.cut(hole.translate((48699, 0.40625-39062-0.046875/2)))
result = result.cut(hole.translate((0.242188+48699,0.039062)))
result = result.cut(hole.translate(((0.242188+48699)*2, 0)))
result = result.translate((0,0, 0.023438/2))
result.val().exportStl('CoV.stl')