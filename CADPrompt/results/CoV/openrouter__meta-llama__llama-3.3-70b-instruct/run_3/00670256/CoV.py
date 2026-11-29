import cadquery as cq
outer_rect = cq.Workplane('XY').rect(0.1875, 0.1875).extrude(0.75)
inner_rect = cq.Workplane('XY').rect(0.1875 - 2 * 0.014063, 0.1875 - 2 * 0.014063).extrude(0.75)
result = outer_rect.cut(inner_rect)
result = result.rotate(cq.Vector(1,0,0), (0,0,1), 90)
result.val().exportStl('CoV.stl')