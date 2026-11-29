import cadquery as cq
base = 0.037173
height = 0.759401
thickness = 0.015931
outer_pts = [(0,0), (base,0), (0,height), (0,0)]
wp = cq.Workplane('XY')
outer_wire = wp.polyline(outer_pts).close()
rack_width = min(0.015, base*0.2)
outer_wire_obj = outer_wire.wires().val()
try:
    inner_wire_obj = outer_wire_obj.offset2D(-rack_width, 'arc')[0]
except TypeError:
    inner_wire_obj = outer_wire_obj.offset2D(-rack_width)[0]
outer_face = cq.Face.makeFromWires(outer_wire_obj)
inner_face = cq.Face.makeFromWires(inner_wire_obj)
face_with_hole = outer_face.cut(inner_face)
shape_2d = cq.Workplane('XY').add(face_with_hole)
result = shape_2d.extrude(thickness)
result.val().exportStl("MCTS_with_Const.stl")