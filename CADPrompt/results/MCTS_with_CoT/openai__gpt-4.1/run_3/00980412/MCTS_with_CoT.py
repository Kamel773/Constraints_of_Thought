import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
frame_width = min(base, height) * 0.12
p0 = (0, 0)
p1 = (base, 0)
p2 = (0, height)
triangle_points = [p0, p1, p2]
wp = cq.Workplane('XY').polyline(triangle_points).close()
outer = wp
outer_wire = outer.ctx.pendingWires[-1]
inner_wire = outer_wire.offset2D(-frame_width, 'arc')[0]
face = cq.Face.makeFromWires(outer_wire, [inner_wire])
profile = cq.Workplane('XY').newObject([face])
solid = profile.extrude(thickness)
solid.val().exportStl("MCTS_with_CoT.stl")