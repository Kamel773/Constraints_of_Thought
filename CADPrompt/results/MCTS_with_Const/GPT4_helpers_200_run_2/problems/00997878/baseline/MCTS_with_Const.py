import cadquery as cq

block_length = 0.448905
block_width = 0.75
block_height = 0.136861

hole_length = 0.328467
hole_width = 0.229927
hole_corner_radius = min(hole_length, hole_width) * 0.18
hole_spacing = 0.104015

holes_total_length = 2 * hole_length + hole_spacing
x_offset = (block_length - holes_total_length) / 2 + hole_length / 2

hole1_center = (-(hole_spacing + hole_length) / 2, 0)
hole2_center = ((hole_spacing + hole_length) / 2, 0)

result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

for x, y in [hole1_center, hole2_center]:
    hole = (
        cq.Workplane("XY")
        .center(x, y)
        .rect(hole_length, hole_width)
        .extrude(block_height * 2)
        .faces("<Z").wires().toPending().fillet(hole_corner_radius)
    )
    result = result.cut(hole)

result.val().exportStl("MCTS_with_Const.stl")