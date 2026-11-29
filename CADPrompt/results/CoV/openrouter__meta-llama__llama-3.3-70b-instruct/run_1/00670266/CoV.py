import cadquery as cq

cq.Workplane('XY').rect(18869, 0.870954).extrude(0.108869).faces('>Z').fillet(0.1).faces('<Z').workplane().hole(0.195965/2).val().exportStl('CoV.stl')