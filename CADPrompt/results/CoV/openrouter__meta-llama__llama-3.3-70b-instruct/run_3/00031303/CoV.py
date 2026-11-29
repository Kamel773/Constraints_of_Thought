import cadquery as cq
result = cq.Workplane('XY').rect(0.75, 0.75).extrude(0.16071)
result = result.faces('>Z').fillet(0.05) # decreased fillet radius to 0.05
result = result.faces('>Z').hole(0.09375)
result.val().exportStl('CoV.stl')