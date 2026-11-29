import cadquery as cq

main_length = 0.75
main_height = 0.3
thickness = 0.015
extension_width = 0.15
extension_height = thickness
fillet_radius = 0.005
hole_diameter = 0.005

wp = cq.Workplane("XY")
profile = (
    wp.moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, main_height)
    .lineTo(main_length - extension_width, main_height)
    .lineTo(main_length - extension_width, main_height + extension_height)
    .lineTo(0, main_height + extension_height)
    .close()
)

solid = profile.extrude(thickness)

# Only fillet vertical side edges (|Z), not |X, since |X selects bottom/top edges which are too short or problematic
solid = solid.edges("|Z").fillet(fillet_radius)

hole_center_x = main_length - extension_width / 2
hole_center_y = main_height + extension_height / 2

# Move to face >Z, then center hole on the raised extension
solid = solid.faces(">Z").workplane(centerOption="CenterOfBoundBox").center(hole_center_x - main_length / 2, hole_center_y - (main_height + extension_height) / 2).hole(hole_diameter)

solid.val().exportStl("MCTS_with_CoT.stl")