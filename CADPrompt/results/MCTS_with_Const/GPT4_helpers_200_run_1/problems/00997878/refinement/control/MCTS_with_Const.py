import cadquery as cq
block_length = 0.448905
block_width = 0.75
block_height = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_spacing = 0.104015
hole_corner_radius = min(hole_length, hole_width) * 0.13
block = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)
hole_offset_x = (hole_length + hole_spacing) / 2.0
hole_centers = [(-hole_offset_x, 0), (hole_offset_x, 0)]
result = block
for cx, cy in hole_centers:
    # Create a 2D filleted rectangle profile for the hole
    hole_profile = (
        cq.Workplane("XY")
        .rect(hole_length, hole_width)
        .fillet(hole_corner_radius)
    )
    # Solidify the profile into a cutting tool
    cutter = hole_profile.extrude(block_height * 1.1)
    # Position the cutter at the correct location above the block
    cutter = cutter.translate((cx, cy, block_height * 0.5))
    # Cut the hole
    result = result.cut(cutter)
result.val().exportStl("MCTS_with_Const.stl")