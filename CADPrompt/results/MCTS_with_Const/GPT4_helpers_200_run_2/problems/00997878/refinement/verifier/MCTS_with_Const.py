import cadquery as cq

block_length = 0.448905
block_width = 0.75
block_height = 0.136861

hole_length = 0.328467
hole_width = 0.229927
hole_corner_radius = min(hole_length, hole_width) * 0.18
hole_spacing = 0.104015

hole_centers_x = [-(hole_spacing + hole_length)/2, (hole_spacing + hole_length)/2]

result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

for cx in hole_centers_x:
    # Create the hole shape with rounded corners via 2D fillet on rectangle corners
    hole_wire = (
        cq.Workplane("XY")
        .rect(hole_length, hole_width)
        .vertices().fillet(hole_corner_radius)
    )
    hole_profile = hole_wire.close().toPending()
    result = (
        result.faces(">Z").workplane(centerOption="CenterOfBoundBox").center(cx, 0)
        .placeSketch(hole_wire)
        .cutBlind(-block_height)
    )

result.val().exportStl("MCTS_with_Const.stl")