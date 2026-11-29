import cadquery as cq
result = (cq.Workplane('XY').moveTo(0, 0.20312).lineTo(0.20312, 0.20312).lineTo(0.20312, 0).close().extrude(0.75))
result = result.rotate(cq.Vector(0,1,0), -90)
result.val().exportStl('CoV.stl')