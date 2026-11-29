import cadquery as cq
result = (cq.Workplane('XY').rect(0.440093, 0.143395).extrude(0.143395))
result = result.edges().fillet(0.017381)
result = result.faces('>Z').extrude(0.131228)
result = result.translate((0.721321/2 - 0.030417, 0.440093/2 - 0.030417 + 0.001564, 0.143395/2))
result.val().exportStl('CTP.stl')