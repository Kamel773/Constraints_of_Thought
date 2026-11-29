import cadquery as cq

dd = (0.875 -2* (-0.639071)) / 2
result = cq.Workplane("XY").rect(0.875, 0.15).extrude(1.5)
result = result.faces("<Z").workplane().center(dd + (-0.639071), 0).hole(0.3/ 2)
result = result.faces("<Z").workplane().center(dd + (-0.639071) + dd, 0).hole(0.3/ 2)
result = result.faces("<Z").fillet(0.01)
result.val().exportStl("CoV.stl")