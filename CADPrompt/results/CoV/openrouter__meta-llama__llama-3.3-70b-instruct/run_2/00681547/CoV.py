import cadquery as cq
result = cq.Workplane("XY").rect(0.043025, 0.985934).vertices">Z and >Y").lineTo(043025/2, 0.985934-0.2110025).lineTo(-043025/2, 0.985934-0.2110025).lineTo(-043025/2, 0.985934).lineTo(043025/2, 0.985934).close().extrude(1.39258)
result.val().exportStl("CoV.stl")