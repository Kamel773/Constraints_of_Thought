import cadquery as cq

result = cq.Workplane('XY').rect(1.1056, 1.22951).extrude(0.122951)
result2 = result.union(cq.Workplane('XY').rect(1.76342, 0.368852).translate((-0.5*1.1056-0.5*1.76342, -0.5*1.22951,0)).extrude(0.122951))
final_result = result2.union(cq.Workplane('XY').rect(1.76342, 0.368852).translate((0.5*1.1056+0.5*1.76342, -0.5*1.22951, 0)).extrude(0.122951))
final_result.val().exportStl('CoV.stl')