import cadquery as cq
length = 1.5
width = 1.37143
height = 0.078171
slot_length = 0.085714
slot_height = height
slot_left_offset = 0.685714
plate = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))
front_face_z = height
slot_center_x = -length/2 + slot_left_offset + slot_length/2
slot_center_y = 0
slot_center_z = front_face_z - height/2
slot = (
    plate.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(slot_center_x, slot_center_y)
    .rect(slot_length, slot_height)
    .cutBlind(-width)
)
result = slot
result.val().exportStl("MCTS_with_Const.stl")