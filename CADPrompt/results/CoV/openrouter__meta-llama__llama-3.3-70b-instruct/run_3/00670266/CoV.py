import cadquery as cq

cq.Workplane('XY').rect(18869, 0.870954).extrude(0.108869).faces('<Z').workplane().hole(0.195965/2, 0.228625).fillet(0.217746).val().exportStl('CoV.stl')