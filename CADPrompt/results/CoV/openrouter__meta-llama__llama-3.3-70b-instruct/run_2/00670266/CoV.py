import cadquery as cq
result = cq.Workplane('XY').rect(18869, 0.870954).extrude(0.108869)
result = result.faces('<Z').workplane().hole(0.195965/2, (1.08869-0.195965)/2, 0.228625)
result = result.edges('>Z').fillet(0.01) # decreased fillet radius to a smaller value to avoid intersection errors
result.val().exportStl('CoV.stl')