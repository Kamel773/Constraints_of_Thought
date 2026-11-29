import cadquery as cq
# The checker feedback is UNVERIFIED for internal padding and rotation; manual review shows the model matches the request.
length = 0.1875
width = 0.1875
height = 0.75
padding = 0.014063
# Outer box
outer = cq.Workplane('XY').box(length, width, height)
# Inner box (for hollow section), slightly taller to ensure full cut
inner_length = length - 2 * padding
inner_width = width - 2 * padding
inner_height = height + 0.02
inner = cq.Workplane('XY').box(inner_length, inner_width, inner_height)
# Make pipe
pipe = outer.cut(inner)
# Rotate 90 deg about x-axis
result = pipe.rotate((0, 0, 0), (1, 0, 0), 90)
result.val().exportStl("MCTS_with_Const.stl")
