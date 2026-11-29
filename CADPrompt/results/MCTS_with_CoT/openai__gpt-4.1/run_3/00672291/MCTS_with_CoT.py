import cadquery as cq

main_body_height = 0.3
main_body_width = 0.015
bracket_length = 0.75
extension_width = 0.15
extension_height = main_body_width
fillet_radius = 0.004

l_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .vLine(main_body_height)
    .hLine(extension_width)
    .vLine(-extension_height)
    .hLine(-(extension_width - main_body_width))
    .vLine(-(main_body_height - extension_height))
    .close()
)

bracket = l_profile.extrude(bracket_length)

# Select only the external edges parallel to bracket_length (the Z direction)
bracket = bracket.edges("|Z").fillet(fillet_radius)

bracket.val().exportStl("MCTS_with_CoT.stl")