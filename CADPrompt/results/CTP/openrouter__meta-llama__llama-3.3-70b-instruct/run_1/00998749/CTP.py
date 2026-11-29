import cadquery as cq
result = cq.Workplane().rect(0.440093, 0.143395).extrude(0.143395)
result = result.faces('+Z').workplane().rect(0.440093, 0.143395, forConstruction=True).rect(0.382387, 0.721321).fillet(017381).extrude(0.131228)
result = result.translate((0.440093/2 - 0.030417, 0.143395/2 - 0.030417 + 0.001564, 0.143395/2))
result.val().exportStl('CTP.stl')