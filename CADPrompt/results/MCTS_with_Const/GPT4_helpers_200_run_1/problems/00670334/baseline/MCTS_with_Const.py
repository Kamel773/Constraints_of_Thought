import cadquery as cq

# Create a rectangle sketch with given dimensions on the XY plane
length = 0.75
width = 0.4
height = 0.2375
hole_dia = 0.11875

result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_dia)
)

result.val().exportStl("MCTS_with_Const.stl")