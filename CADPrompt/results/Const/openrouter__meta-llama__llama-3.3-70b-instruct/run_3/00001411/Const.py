from cadquery import cq

cq_wp = cq.Workplane("XY")

cylinder = cq_wp.cylinder(1.5, 0.014425)

cylinder = cylinder.val()

cylinder.exportStl("Const.stl")