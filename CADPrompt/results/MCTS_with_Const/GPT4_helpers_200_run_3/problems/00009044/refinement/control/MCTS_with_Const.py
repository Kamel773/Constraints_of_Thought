import cadquery as cq
# The original code made a through hole. The request only asks for a 'small circular cutout at the center', so we make a shallow pocket instead of a through hole.
# We will make the cutout 0.237219 diameter (matching request), and set its depth to be shallow (e.g. 0.05 units).

cyl_diam = 1.5
cyl_height = 0.375
cutout_diam = 0.237219
cutout_depth = 0.05  # Shallow cutout, does not go through

result = (
    cq.Workplane("XY")
    .circle(cyl_diam / 2)
    .extrude(cyl_height)
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .circle(cutout_diam / 2)
    .cutBlind(-cutout_depth)
)

result.val().exportStl("MCTS_with_Const.stl")
