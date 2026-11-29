import cadquery as cq

# Parameters
cyl_diameter = 0.6
cyl_height = 1.5
cut_length = 0.235   # approx 1/4th diameter
cut_width = cyl_diameter
cut_height = 0.292   # approx 1/5th height

# Step 1: Create the cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Step 2: Create the rectangular prism for the cut
# The prism should be centered in X and Y, and its top flush with the top of the cylinder (Z = cyl_height)
# Box in CadQuery is centered; so we translate it so that its top is at Z = cyl_height
prism = (
    cq.Workplane("XY")
    .box(cut_length, cut_width, cut_height, centered=(True, True, False))
    .translate((0, 0, cyl_height - cut_height))
)

# Step 3: Subtract the prism from the cylinder
result = cylinder.cut(prism)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")