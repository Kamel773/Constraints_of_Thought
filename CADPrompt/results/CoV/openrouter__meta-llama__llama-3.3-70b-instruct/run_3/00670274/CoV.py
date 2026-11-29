import cadquery as cq
result = cq.Workplane('XY').box(0.333015, 0.908225, 0.6055)
cutout = cq.Workplane('XY').box(0.090822, 0.090822, 0.006055)
result = result.cut(cutout.translate((0.333015-0.090822, 0.908225-0.090822, 0)))
result = result.cut(cutout.translate((0.333015-0.090822, -0.908225+0.090822, 0)))
result = result.cut(cutout.translate((-0.333015+0.090822, 0.908225-0.090822, 0)))
result = result.cut(cutout.translate((-0.333015+0.090822, -0.908225+0.090822, 0)))
result.val().exportStl('CoV.stl')