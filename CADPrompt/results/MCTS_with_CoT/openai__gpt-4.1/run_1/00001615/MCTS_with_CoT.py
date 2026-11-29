import cadquery as cq

# Dimensions
cyl_diameter = 0.6
cyl_height = 1.5
cut_length = 0.235  # along X
cut_width = 0.6     # along Y (matches cylinder diameter)
cut_height = 0.292  # along Z (extends down from top)

# Step 1: Create the main cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Step 2: Create and position the rectangular prism for the cut
# The prism's top face is flush with the top of the cylinder and is centered left-right (X) and front-back (Y)
# The prism extends downward from the top center
# Center of the prism in Z: top face at cyl_height, bottom face at cyl_height - cut_height
# So, center Z = cyl_height - cut_height/2
cut_prism = (
    cq.Workplane("XY")
    .box(cut_length, cut_width, cut_height, centered=(True, True, False))
    .translate((0, 0, cyl_height - cut_height))
)

# Step 3: Subtract the prism from the cylinder
result = cylinder.cut(cut_prism)

# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")