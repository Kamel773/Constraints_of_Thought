import cadquery as cq

prism_length = 1.0
prism_width = 0.1
prism_height = 1.25
extrude_amount = 0.05

hole_length = 0.5
hole_width = 0.1
hole_height = 0.075
hole_bottom_offset = 0.25

# Create base prism, not centered in Z (base at Z=0)
result = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height, centered=(True, True, False))
    .faces("+Z").workplane()
    .rect(prism_length, prism_width)
    .extrude(extrude_amount)
)

# The prism now has total height = prism_height + extrude_amount, base at Z=0
# Hole is cut from the bottom face upward
hole_z_center = hole_bottom_offset + hole_height / 2
result = (
    result.faces("<Z").workplane(offset=hole_z_center)
    .rect(hole_length, hole_width)
    .cutBlind(hole_height)
)

result = result.translate((0.5, 0, 0))
result.val().exportStl("MCTS_with_Const.stl")
