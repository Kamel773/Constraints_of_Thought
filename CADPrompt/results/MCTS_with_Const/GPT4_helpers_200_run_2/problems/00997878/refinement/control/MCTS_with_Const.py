import cadquery as cq

block_length = 0.448905
block_width = 0.75
block_height = 0.136861

hole_length = 0.328467
hole_width = 0.229927
hole_corner_radius = min(hole_length, hole_width) * 0.18
hole_spacing = 0.104015

result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

hole_centers_x = [
    - (hole_spacing + hole_length) / 2,
    + (hole_spacing + hole_length) / 2
]

for x in hole_centers_x:
    hole = (
        cq.Workplane("XY")
        .center(x, 0)
        .rect(hole_length, hole_width)
        .extrude(block_height * 2)
        .faces(">Z").edges().fillet(hole_corner_radius)
    )
    result = result.cut(hole)

result.val().exportStl("MCTS_with_Const.stl")