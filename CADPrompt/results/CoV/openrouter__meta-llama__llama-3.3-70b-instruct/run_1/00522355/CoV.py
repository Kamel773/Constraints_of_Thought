import cadquery as cq
result = cq.Workplane("XY").circle(0.266827).circle(0.249519).extrude(0.75)
result = result.faces("<Z").circle(0.266827).extrude(-0.001)
result = result.faces("<Z").circle(45072).extrude(-0.034616)
result.val().exportStl("CoV.stl")