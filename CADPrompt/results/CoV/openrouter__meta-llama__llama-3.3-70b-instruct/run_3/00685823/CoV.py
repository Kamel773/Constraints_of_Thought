import cadquery as cq
result = cq.Workplane('XY').rect(0.668421, 0.334211).vertices().filter(lambda v: v.Location.x > 0.334211/2 and v.Location.y > 0).hole(0.2625/2)
result = result.extrude(0.668421)
result.val().exportStl('CoV.stl')