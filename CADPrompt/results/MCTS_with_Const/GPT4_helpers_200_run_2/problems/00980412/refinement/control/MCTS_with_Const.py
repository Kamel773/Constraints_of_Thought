import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
wall = base * 0.18
# Points for the outer right triangle
p1 = (0, 0)
p2 = (base, 0)
p3 = (0, height)
# Offset for inner (hollow part)
io = wall
# Inner triangle points, offset inwards from each side
inner_p1 = (io, io)
inner_p2 = (base - io, io)
inner_p3 = (io, height - io)
# Build the outer face
wp = cq.Workplane("XY")
outer_wire = wp.polyline([p1, p2, p3, p1]).close()
# Cut inner face
solid = outer_wire.extrude(thickness)
inner_wire = cq.Workplane("XY").polyline([inner_p1, inner_p2, inner_p3, inner_p1]).close()
cut_profile = inner_wire.extrude(thickness + 1e-5)
result = solid.cut(cut_profile)
result.val().exportStl("MCTS_with_Const.stl")
