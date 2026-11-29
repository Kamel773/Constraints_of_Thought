import cadquery as cq

base = 0.037173
height = 0.759401
thickness = 0.015931
rack_wall = 0.008

p0 = (0, 0)
p1 = (base, 0)
p2 = (0, height)

outer = cq.Workplane("XY").polyline([p0, p1, p2, p0]).close()
outer_wire = outer.wires().val()

# Offset the wire via a temporary face workaround since Vector has no offset2D
outer_face = cq.Workplane("XY").polyline([p0, p1, p2, p0]).close().toPending().faces().val()
inner_wire_list = outer_face.wires()
# The first wire is the outer, the next (if present) is the inner
# Perform the offset via CQ's offset2D method for faces
inner_wire = outer_face.offset2D(-rack_wall)[0]

# Make face from wires
tri_face = cq.Workplane("XY").add(outer_wire).add(inner_wire).consolidateWires().toPending().faces().val()

result = cq.Workplane("XY").add(tri_face).extrude(thickness)

result.val().exportStl("MCTS_with_CoT.stl")