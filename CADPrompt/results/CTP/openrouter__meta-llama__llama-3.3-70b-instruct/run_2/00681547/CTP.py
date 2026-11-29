import cadquery as cq

cq.Workplane('XY').rect(0.043025, 0.985934).extrude(1.39258).faces('<Z').fillet(0.01).faces('>Z').fillet(0.01).val().exportStl('CTP.stl')