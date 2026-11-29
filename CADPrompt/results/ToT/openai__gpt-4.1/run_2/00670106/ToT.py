import cadquery as cq
result = cq.Workplane('XY').circle(1.5/2).extrude(0.440903).rotate((0,0,0), (0,1,0), 90)
result.val().exportStl('ToT.stl')