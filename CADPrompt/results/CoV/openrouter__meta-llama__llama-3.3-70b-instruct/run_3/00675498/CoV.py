import cadquery as cq

dd = cq.Workplane("XY").rect(0.75, 0.664347).extrude(0.1) # extruding the rectangle to create a solid
trap = cq.Workplane("XY").moveTo(0, 0).lineTo(0.280836, 0).lineTo(0.562673, 0.374227).lineTo(0, 0.374227).close().extrude(0.1) # extruding the trap to create a solid
trap = trap.translate((0.75 - 0.562673, 0, 0))
result = dd.union(trap)
result = result.extrude(0.664347)
result.val().exportStl("CoV.stl")