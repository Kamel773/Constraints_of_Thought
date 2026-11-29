import cadquery as cq

cq.Workplane('XY').circle(0.75).extrude(0.06).val().exportStl('first_cylinder.stl')
second_cylinder = cq.Workplane('XY').circle(0.375).extrude(0.375)
rectangle = cq.Workplane('XY').rect(0.21, 0.45).extrude(-0.06)
first_cylinder = cq.Workplane('XY').circle(0.75).extrude(0.06)
result = first_cylinder.cut(second_cylinder)
result = result.cut(rectangle)
result.val().exportStl('CoV.stl')