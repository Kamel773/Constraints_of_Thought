import cadquery as cq
length = 1.5
width = 1.37143
height = 0.078171
slot_length = 0.085714
slot_height = height
slot_offset_from_left = 0.685714
result = cq.Workplane("XY").box(length, width, height)
slot_center_x = -length/2 + slot_offset_from_left + slot_length/2
slot_center_y = 0
slot_center_z = 0
result = (
    result.faces("<Y")
    .workplane(centerOption="CenterOfMass")
    .center(slot_center_x, slot_center_z)
    .rect(slot_length, slot_height)
    .cutThruAll()
)
result.val().exportStl("MCTS_with_Const.stl")
