import cadquery as cq
result = cq.Workplane('XY').rect(0.668421, 0.334211).extrude(0.668421).faces('>Z').hole(0.2625/2)
result.val().exportStl('CoV.stl')