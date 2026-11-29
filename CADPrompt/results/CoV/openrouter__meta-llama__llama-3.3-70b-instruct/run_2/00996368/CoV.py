import cadquery as cq
result = cq.Workplane('XY').rect(0.399631, 0.091591).edges('>X').filter(lambda e: e.Length() > 0.188808)
result = result.extrude(0.133054)
result.val().exportStl('CoV.stl')