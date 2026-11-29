import cadquery as cq

# Dimensions
prism_length = 1.0
prism_width = 0.1
prism_height = 1.25
extrude_amount = 0.05  # slight extrusion

hole_length = 0.5
hole_width = 0.1  # matches prism width
hole_height = 0.075
hole_bottom_offset = 0.25  # from base of prism

# Create base prism
result = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height, centered=(True, True, False))
    # Extrude slightly to increase height from top face
    .faces("+Z").workplane()
    .rect(prism_length, prism_width)
    .extrude(extrude_amount)
)

# Cut hole: position workplane on front (+Y) face, offset up to locate the hole
hole_z_center = hole_bottom_offset + hole_height / 2  # from base
hole_x_center = 0  # centered horizontally

result = (
    result.faces("<Z").workplane(offset=hole_z_center)
    .center(hole_x_center, 0)
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Translate the whole model slightly for better visualization
result = result.translate((0.5, 0, 0))

result.val().exportStl("MCTS_with_Const.stl")
