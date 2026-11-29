import cadquery as cq
# The original code used .hole() immediately after .extrude(), which in CadQuery drills the hole from the current workplane, which is the bottom face, not the top. To ensure the hole is present on the top face and goes through the entire cylinder, we must move to the top face before creating the hole.
result = (
    cq.Workplane("XY")
    .circle(1.5/2).extrude(0.113636)
    .faces(">Z").workplane(centerOption="CenterOfBoundBox")
    .hole(0.738636)
)
result.val().exportStl("MCTS_with_Const.stl")
