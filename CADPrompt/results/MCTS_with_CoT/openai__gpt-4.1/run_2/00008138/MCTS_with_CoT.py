import cadquery as cq
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75
z_translate = height / 2
# Step 1: Create the outer solid cylinder
outer_cyl = cq.Workplane('XY').circle(outer_diameter/2).extrude(height)
# Step 2: Hollow out with inner concentric cylinder
hollow_cyl = outer_cyl.cut(
    cq.Workplane('XY').circle(inner_diameter/2).extrude(height)
)
# Step 3: Translate to center vertically
result = hollow_cyl.translate((0, 0, z_translate))
result.val().exportStl("MCTS_with_CoT.stl")