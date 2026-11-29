import cadquery as cq
result = cq.Workplane('XY').rect(0.333333, 0.833333).extrude(1)
to_union = cq.Workplane('XY').rect(0.083333, 0.666667).extrude(1).translate((0, 0.083333, 0))
result = result.union(to_union)
result.val().exportStl("CoV.stl")