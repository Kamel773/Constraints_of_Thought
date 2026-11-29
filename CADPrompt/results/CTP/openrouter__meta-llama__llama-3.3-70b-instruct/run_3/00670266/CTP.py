import cadquery as cq

cq.Workplane().rect(1.08869, 0.870954).fillet(0.217746).extrude(0.108869).cut(cq.Workplane().circle(0.195965/2).extrude(0.108869, combine=False).translate((0.228625, 0.870954/2 - 0.195965/2, 0))).val().exportStl('CTP.stl')