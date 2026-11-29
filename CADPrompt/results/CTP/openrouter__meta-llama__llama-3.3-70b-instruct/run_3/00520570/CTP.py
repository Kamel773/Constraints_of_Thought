import cadquery as cq

dim1 =0.767871

dim2= 0.012814

path1 = cq.Workplane('XY').rect(dim1, dim2).extrude(0.1)
path2 = cq.Workplane('XY').rect(dim1, dim2).extrude(0.1).translate((0, 0,0.1))
result = cq.Workplane().add(path1).add(path2).loft(combine=True)
result = result.rotate((0, 0, 0), (0, 0, 1),90).translate((0, 0, -0.576632 / 2))
result.val().exportStl('CTP.stl')