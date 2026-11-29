import cadquery as cq

block_length = 0.448905  # X
block_width = 0.75       # Y
block_height = 0.136861  # Z
hole_length = 0.328467   # X
hole_width = 0.229927    # Y
hole_spacing = 0.104015  # X, gap between holes
hole_corner_radius = min(hole_length, hole_width) * 0.13

result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

hole_centers_x = [
    - (hole_length/2 + hole_spacing/2),
    (hole_length/2 + hole_spacing/2)
]

for cx in hole_centers_x:
    slot = (
        cq.Workplane("XY")
        .center(cx, 0)
        .rect(hole_length, hole_width, forConstruction=False)
        .extrude(block_height + 0.01)
        .edges("|Z")
        .fillet(hole_corner_radius)
    )
    result = result.cut(slot)

result.val().exportStl("MCTS_with_Const.stl")
