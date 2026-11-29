import cadquery as cq
result = (cq.Workplane("XY").rect(1.11043, 0.55953).extrude(1.0011) + cq.Workplane("XY").rect(1.27908, 0.619642).extrude(0.201835).translate((1.11043/2 + 0.01,0, 0)).rotate((0, 0, 0), (0, 1, 0), 0))
result.val().exportStl("CoV.stl")