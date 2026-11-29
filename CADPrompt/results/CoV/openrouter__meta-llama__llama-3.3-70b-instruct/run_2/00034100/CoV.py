import cadquery as cq
result = cq.Workplane("XY").box(0.47368,0.31579,0.75)
result = result.faces(">Z").workplane(-0.146132).circle(98103).extrude(-0.75, combine=True)
result = result.faces(">Z").workplane(-0.604132).center(0.236895, 0).rect(0.007895, 0.196206).extrude(-0.558, combine=True)
result.val().exportStl("CoV.stl")