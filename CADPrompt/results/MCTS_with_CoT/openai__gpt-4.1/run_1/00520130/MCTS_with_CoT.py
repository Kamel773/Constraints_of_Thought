import cadquery as cq

base_length = 1.05
base_width = 0.375
base_height = 0.9
main_body = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)

groove_length = 0.6
groove_width = 0.15

def add_groove(body, side):
    offset_x = (base_length / 2) - (groove_length / 2)
    if side == 'left':
        x_pos = -offset_x
        face_selector = "<X"
        extrusion_dir = -1
    else:
        x_pos = offset_x
        face_selector = ">X"
        extrusion_dir = 1
    # The correct value for centerOption is 'CenterOfMass', not 'CenterOfFace'.
    return body.faces(face_selector).workplane(centerOption="CenterOfMass").center(0, 0).rect(groove_length, groove_width).extrude(base_height * extrusion_dir)

with_left_groove = add_groove(main_body, 'left')
final = add_groove(with_left_groove, 'right')

final.val().exportStl("MCTS_with_CoT.stl")