import cadquery as cq

result = cq.Workplane('XY').box(0.990099, 0.415842, 0.990099)
result = result.faces('>Z').workplane().hole(0.471867/2)
result = result.faces('>Z').workplane().hole(0.471867/2)
result = result.faces('>Z').workplane().rect(0.517113/2, 0.517113/2).extrude(0.334158)
result = result.translate((0,0.207921, 0.025308))
result.val().exportStl('CoV.stl')