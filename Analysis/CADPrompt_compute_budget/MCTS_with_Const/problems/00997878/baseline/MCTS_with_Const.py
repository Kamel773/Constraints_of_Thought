import cadquery as cq

block_length = 0.448905
block_width = 0.75
block_height = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_corner_radius = 0.018
hole_gap = 0.104015

hole_y1 = -((hole_width / 2) + (hole_gap / 2))
hole_y2 = ((hole_width / 2) + (hole_gap / 2))

result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

for y_off in [hole_y1, hole_y2]:
    # Draw the rectangle with filleted corners as a wire and cut through all
    hole_profile = (
        cq.Workplane("XY")
        .rect(hole_length, hole_width)
        .vertices()
        .fillet(hole_corner_radius)
    )
    # Center the profile at (0, y_off), project to current workplane
    result = result.faces("+Z").workplane().center(0, y_off).workplane(offset=0).center(0, 0)
    result = result.cut(hole_profile)

result.val().exportStl("MCTS_with_Const.stl")