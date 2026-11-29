import cadquery as cq

result = cq.Workplane('XY').rect(0.440093, 0.143395).extrude(0.143395)
result = result.faces('top').rect(0.440093, 0.143395).cutBlind(0.131228)
result = result.edges('>Z').fillet(0.017381)
result = result.translate((0.2200465, 0.0716975, 0.0716975))
result.val().exportStl('CoV.stl')