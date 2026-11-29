import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 0.340821).extrude(0.031444)
hole = cq.Workplane('XY').rect(0.75 - 2 * 0.047166, 0.340821 - 2 * 0.047166).extrude(0.031444)
result = result.cut(hole)
result.val().exportStl('CoV.stl')