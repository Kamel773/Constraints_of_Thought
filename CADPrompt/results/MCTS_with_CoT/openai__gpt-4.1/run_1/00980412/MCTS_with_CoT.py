import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
wall = 0.006
outer_pts = [(0, 0), (base, 0), (0, height)]
tri = cq.Workplane("XY").polyline(outer_pts).close()
inner_wire = cq.Workplane("XY").polyline(outer_pts).close().offset2D(-wall, kind="intersection")
if hasattr(inner_wire, "val"):
    inner_wire_obj = inner_wire.val()
else:
    inner_wire_obj = inner_wire.objects[0]
hollow_face = cq.Workplane("XY").polyline(outer_pts).close().add(inner_wire_obj)
solid = hollow_face.extrude(thickness)
solid.val().exportStl("MCTS_with_CoT.stl")