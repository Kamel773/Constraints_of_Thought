import cadquery as cq

cq.Workplane = cq.Workplane
u_shape = cq.Workplane('XY').rect(0.75, 0.199115).extrude(0.165929)
subtracted_shape = u_shape.cut(cq.Workplane('XY').rect(0.75, 0.049115).extrude(0.165929))
result = subtracted_shape
square1 = cq.Workplane('XY').move(0, -0.199115/2+ 0.225664/2).rect(0.126106, 0.225664).extrude(0.165929)
square2 = cq.Workplane('XY').move(0.75 - 0.225664, -0.199115/2+ 0.225664/2).rect(0.126106, 0.225664).extrude(0.165929)
result = result.union(square1).union(square2)
result.val().exportStl('CoV.stl')