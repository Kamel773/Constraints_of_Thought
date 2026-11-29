import cadquery as cq

# Parameters
t_length = 0.75      # Length of the block (X)
t_width = 0.1875     # Width of the block (Y)
t_height = 0.00391   # Height of the block (Z)
hole_dia = 0.12512   # Diameter of the central hole

# 1. Sketch and extrude the rectangular base
result = (
    cq.Workplane("XY")
    .rect(t_length, t_width)
    .extrude(t_height)
)

# 2. Add the central hole (on the top face)
# The hole passes through the block, so we cut throughAll
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_dia)
)

# 3. Export to STL
result.val().exportStl("MCTS.stl")