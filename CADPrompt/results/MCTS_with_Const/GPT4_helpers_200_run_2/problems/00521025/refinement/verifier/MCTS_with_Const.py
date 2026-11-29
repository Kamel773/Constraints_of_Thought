import cadquery as cq
# The previous code made the prism too tall (1.25 + extrude_amount). The request is for a prism of 1 x 0.1 x 1.25, then a slight extrusion (but since it's already a prism, that means the height is 1.25). So we do NOT add the extrusion amount to the height: the 'extrusion' is the box itself of 1.25 height.
# UNVERIFIED checks are correct as written, but the FAIL was because height was too big. Fix that.

base_length = 1.0
base_width = 0.1
base_height = 1.25  # as requested, do not add extrusion amount

# Create the base prism
wp = cq.Workplane('XY')
prism = wp.box(base_length, base_width, base_height)

# Parameters for the hole
hole_length = 0.5
hole_width = base_width  # match the width
hole_height = 0.075
hole_bottom_padding = 0.25

# Position for the hole: centered in X and Y, Z is base_bottom + padding + hole_height/2
# In CadQuery, box is centered at (0,0,0), so bottom face is at z=-base_height/2
hole_center_z = -base_height/2 + hole_bottom_padding + hole_height/2
prism = prism.faces('>Y').workplane(origin=(0,0,hole_center_z)).rect(hole_length, hole_width).cutBlind(-hole_height)

# Translate for better visualization: move so min corner is at (0,0,0)
# Since the box was centered, min corner is at (-base_length/2, -base_width/2, -base_height/2)
translate_vec = (base_length/2, base_width/2, base_height/2)
result = prism.translate(translate_vec)

result.val().exportStl("MCTS_with_Const.stl")
