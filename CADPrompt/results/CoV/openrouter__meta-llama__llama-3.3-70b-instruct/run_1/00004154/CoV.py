import cadquery as cq
result = cq.Workplane('XY').box(0.70588, 0.40809, 0.22059).fillet(0.08)
result = result.translate(((-0.70588/2), (0.40809/2), 0))
result.val().exportStl('CoV.stl')