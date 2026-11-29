import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
wall = base * 0.18
p1 = (0, 0)
p2 = (base, 0)
p3 = (0, height)
outer = [p1, p2, p3, p1]
inner_offset = wall
inner_p1 = (inner_offset, inner_offset)
inner_p2 = (base - inner_offset, inner_offset)
inner_p3 = (inner_offset, height - inner_offset)
inner = [inner_p1, inner_p2, inner_p3, inner_p1]
result = (
    cq.Workplane("XY")
    .polyline(outer).close()
    .extrude(thickness)
    .faces("<Z").workplane()
    .polyline(inner).close()
    .cutBlind(-thickness)
)
result.val().exportStl("MCTS_with_Const.stl")