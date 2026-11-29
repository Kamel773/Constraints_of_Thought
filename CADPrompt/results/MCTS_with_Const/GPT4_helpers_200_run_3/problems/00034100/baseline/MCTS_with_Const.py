import cadquery as cq

length = 0.47368
width = 0.31579
height = 0.75
hole_dia = 0.196206
hole_top_offset = 0.146132
slit_width = 0.007895
slit_depth = 0.196132

result = cq.Workplane("XY").box(length, width, height)

block_top_z = height / 2
block_bot_z = -height / 2
hole_center_z = block_top_z - hole_top_offset - (hole_dia / 2)

result = result.faces(">Z").workplane(centerOption="CenterOfMass").center(0,0).transformed(offset=(0,0, -hole_top_offset)).hole(hole_dia, height)

slit_length = (width / 2) - (hole_dia / 2)
slit_rect_center_y = slit_length / 2

slit_profile = (
    cq.Workplane("XY")
    .center(0, slit_rect_center_y)
    .rect(slit_width, slit_length)
)

result = result.faces(">Z").workplane(centerOption="CenterOfMass").center(0,0).cut(slit_profile.extrude(-slit_depth))

result.val().exportStl("MCTS_with_Const.stl")