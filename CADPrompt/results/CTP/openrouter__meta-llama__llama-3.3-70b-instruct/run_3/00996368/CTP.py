import cadquery as cq

result = (cq.Workplane('XY').rect(0.399631, 0.091591).extrude(0.133054).edges('|X').fillet(0.05).edges('>X').fillet(0.05)).val()
result.exportStl('CTP.stl')