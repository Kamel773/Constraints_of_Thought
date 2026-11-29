import cadquery as cq

length = 0.47368
width = 0.31579
height = 0.75

diam = 0.196206
radius = diam / 2.0
top_offset = 0.146132

slit_width = 0.007895
slit_depth = 0.196132

block = cq.Workplane("XY").box(length, width, height)

hole_depth = height - top_offset + 0.01
block = (
    block
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, 0, -top_offset))
    .hole(diam, depth=hole_depth)
)

slit_length = (width / 2) - radius + 0.001
slit_center_y = radius + slit_length / 2
slit_top_z = height / 2

slit = (
    cq.Workplane("XY")
    .center(0, slit_center_y)
    .rect(slit_width, slit_length)
    .workplane(offset=slit_top_z)
    .extrude(-slit_depth)
)

result = block.cut(slit)

result.val().exportStl("MCTS_with_Const.stl")
