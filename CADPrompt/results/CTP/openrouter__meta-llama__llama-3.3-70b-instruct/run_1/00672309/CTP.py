import cadquery as cq
result = cq.Workplane('XY').cylinder(0.6, 0.749023).faces('<Z').hole(0.374063).workplane().moveTo(0.749023/2 +0.142454, 0).rect(0.188827, 0.749023/2).extrude(0.6)
result.val().exportStl('CTP.stl')