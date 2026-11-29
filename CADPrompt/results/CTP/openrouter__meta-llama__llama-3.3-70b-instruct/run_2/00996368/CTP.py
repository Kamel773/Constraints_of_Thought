import cadquery as cq

cq.Workplane('XY').rect(0.399631, 0.091591).extrude(0.1).faces('>X').fillet(0.188808).faces().workplane().moveTo(0, 0).lineTo(0.133054, 0).lineTo(0.133054, 0.091591).lineTo(0, 0.091591).close().extrude(0.133054, combine=True).val().exportStl('CTP.stl')