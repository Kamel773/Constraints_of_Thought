import cadquery as cq
result = cq.Workplane('XY').rect(0.46077, 0.75).extrude(0.048077)
result2 = cq.Workplane('XY').rect(0.46077, 0.75).extrude(0.048077).rotateAboutCenter((0,0,1), 120)
final_result = result.union(result2)
final_result.val().exportStl('CoV.stl')