import cadquery as cq
length = 0.337772
width = 0.75
height = 0.021792
margin = 0.01816
extrude_amt = 0.015
base = cq.Workplane("XY").box(length, width, height)
inner_length = length - 2 * margin
inner_width = width - margin
pocket_center_y = (margin - (width - inner_width)/2)
pocket = cq.Workplane("XY").center(0, pocket_center_y).rect(inner_length, inner_width).extrude(height + 0.001)
u_shape = base.cut(pocket)
z_faces = u_shape.faces("+Z").faces()
# Get list of faces and sort by area, then select the largest
faces_list = z_faces.all()
planar_top_face = max(faces_list, key=lambda f: f.Area())
result = cq.Workplane(obj=planar_top_face).extrude(extrude_amt)
result.val().exportStl("MCTS_with_Const.stl")