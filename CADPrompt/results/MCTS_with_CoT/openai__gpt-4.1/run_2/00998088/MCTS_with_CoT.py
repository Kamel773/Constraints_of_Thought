import cadquery as cq

length = 1.5
width = 0.413793
height = 0.031034

cutout_length = (length - 1.28276) / 2
cutout_width = width - 0.31034
fillet_radius = 0.025

plate = cq.Workplane('XY').rect(length, width).extrude(height)

x_offset = (length / 2) - (cutout_length / 2)

cutout1_profile = (
    cq.Workplane('XY')
    .center(x_offset, 0)
    .rect(cutout_length, cutout_width, centered=False)
    .extrude(height + 1e-3)
    .edges('|Z').fillet(fillet_radius)
)

cutout2_profile = (
    cq.Workplane('XY')
    .center(-x_offset, 0)
    .rect(cutout_length, cutout_width, centered=False)
    .extrude(height + 1e-3)
    .edges('|Z').fillet(fillet_radius)
)

cutouts = cutout1_profile.union(cutout2_profile)

result = plate.cut(cutouts)

result.val().exportStl("MCTS_with_CoT.stl")