import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
wall = base * 0.18
p1 = (0, 0)
p2 = (base, 0)
p3 = (0, height)
outer_wire = cq.Workplane('XY').polyline([p1, p2, p3]).close().wire()
inner_wires = outer_wire.offset2D(-wall, kind='intersection')
if inner_wires:
    face = cq.Workplane('XY').workplane().add(outer_wire.val()).add(inner_wires[0]).close().toPending().face()
else:
    face = cq.Workplane('XY').add(outer_wire.val()).close().toPending().face()
tri_solid = face.extrude(thickness)
result = tri_solid
result.val().exportStl('MCTS_with_Const.stl')