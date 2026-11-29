import cadquery as cq
length = 0.75
width = 0.1875
height = 0.00391
hole_diameter = 0.12512
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)
result.val().exportStl("MCTS_with_CoT.stl")