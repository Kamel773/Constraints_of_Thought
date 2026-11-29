import cadquery as cq
result = cq.Workplane("XY").rect(0.74999, 0.73843).extrude(0.11078).fillet(0.038)
result.val().exportStl("CoV.stl")