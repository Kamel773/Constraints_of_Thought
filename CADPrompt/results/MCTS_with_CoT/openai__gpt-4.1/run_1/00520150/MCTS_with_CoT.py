import cadquery as cq

length = 0.75
width = 0.75
height = 0.1875
leg_width = 0.25

profile = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    .faces(">Z")
    .workplane()
    .rect(length - leg_width, width - leg_width)
    .cutBlind(-height)
)

profile.val().exportStl("MCTS_with_CoT.stl")