import cadquery as cq
block_length = 0.448905
block_width = 0.75
block_height = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_corner_radius = min(hole_length, hole_width) * 0.18
hole_spacing = 0.104015
holes_center_y = 0
holes_center_x_offset = (hole_spacing + hole_length) / 2
wp = cq.Workplane('XY').rect(block_length, block_width).extrude(block_height)
hole_positions = [(-holes_center_x_offset, holes_center_y), (holes_center_x_offset, holes_center_y)]
holes = (
    cq.Workplane('XY')
    .pushPoints(hole_positions)
    .rect(hole_length, hole_width)
    .extrude(-block_height)
    .edges('|Z')
    .fillet(hole_corner_radius)
)
wp = wp.cut(holes)
wp.val().exportStl('MCTS_with_CoT.stl')