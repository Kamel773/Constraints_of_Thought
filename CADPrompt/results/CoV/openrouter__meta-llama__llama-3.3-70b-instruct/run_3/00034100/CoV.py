import cadquery as cq
result = cq.Workplane('XY').box(0.47368,0.31579, 0.75)
cylinder = cq.Workplane('XY').moveTo(0.47368/2, 0.31579/2).circle(98103).extrude(0.75)
result = result.cut(cylinder)
slit = cq.Workplane('XZ').moveTo(0.47368/2,0.75-0.146132).rect(0.007895, 0.196132).extrude(-0.31579)
result = result.cut(slit)
result.val().exportStl('CoV.stl')