from cadquery import cq

cylinder = cq.Workplane().cylinder(0.27226, 1.23718)
result = cylinder.val()
result.exportStl("Const.stl")