import cadquery as cq

main_length = 1.5
main_width = 0.413793
main_height = 0.031034
cutout_length = (main_length - 1.28276) / 2
cutout_width = main_width - 0.31034
fillet_radius = 0.025
center_to_edge_x = (main_length / 2) - (cutout_length / 2)
center_y = 0
center_z = main_height / 2

result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Left cutout
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(-center_to_edge_x, center_y)
    .rect(cutout_length, cutout_width)
    .cutBlind(-main_height)
)

# Right cutout
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(center_to_edge_x, center_y)
    .rect(cutout_length, cutout_width)
    .cutBlind(-main_height)
)

# Apply fillets to all bottom face edges
result = (
    result.faces("<Z").edges().fillet(fillet_radius)
)

result.val().exportStl("MCTS_with_CoT.stl")