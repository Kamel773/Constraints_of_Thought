import cadquery as cq
result = cq.Workplane().rect(18869, 0.870954).extrude(0.108869).fillet(0.1).cut(cq.Workplane().circle(0.195965/2).extrude(0.108869).translate((0.228625, 0.870954/2 - 0.228625 - 0.1, 0)))
result.val().exportStl("CTP.stl")