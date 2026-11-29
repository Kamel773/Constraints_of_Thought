import cadquery as cq
# Main prism dimensions
prism_length = 1.0
prism_width = 0.1
prism_height = 1.25
# Slight extra extrusion to ensure valid manifold solid
extra_height = 0.02
# Hole dimensions
hole_length = 0.5
hole_width = 0.1  # matches prism width
hole_height = 0.075
# Hole position
hole_bottom_padding = 0.25
# Build the main prism
result = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height + extra_height, centered=(True, True, False))
)
# Cut the hole
hole_center_z = hole_bottom_padding + hole_height / 2
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .transformed(offset=(0, 0, hole_center_z))
    .rect(hole_length, hole_width, centered=True)
    .cutBlind(-hole_height)
)
# Translate for better visualization
result = result.translate((0, 0, 0.1))
result.val().exportStl("MCTS_with_Const.stl")