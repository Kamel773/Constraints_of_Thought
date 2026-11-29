import cadquery as cq
plate_length = 0.03547
plate_width = 1.27689
plate_height = 0.14188
hole_length = 0.03547
hole_width = 0.5677508
hole_depth = 0.094585
hole_padding = 0.047292
holes_center_to_center = hole_width + hole_padding
hole_y_offset = holes_center_to_center / 2
edge_clearance = (plate_width - (2*hole_width + hole_padding))/2
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)
hole_positions = [hole_y_offset, -hole_y_offset]
for y in hole_positions:
    # Select only one face for workplane (ensure coplanarity)
    wp = result.faces("<Z").workplane(centerOption="CenterOfMass")
    result = (
        wp.center(0, y)
        .rect(hole_length, hole_width)
        .cutBlind(hole_depth)
    )
offset_y = 0.111555
center_z = -plate_height/2
result = result.translate((0, offset_y, center_z))
result.val().exportStl("MCTS_with_Const.stl")