import cadquery as cq
square = cq.Workplane('XY').rect(1.3125, 1.3125).extrude(0.0625)
cylinder = cq.Workplane('XY').circle(0.5).extrude(0.6875)
hollow_cylinder = cylinder.cut(cq.Workplane('XY').circle(0.46875).extrude(0.6875))
holes = square.faces('top').fillet(0.05)
result = square.union(hollow_cylinder)
result = result.translate((0, 0, 0.03125))
result.val().exportStl('CoV.stl')