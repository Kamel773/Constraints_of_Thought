import cadquery as cq
# Step 1: Create the base cylinder
base_cyl = cq.Workplane("XY").circle(0.249945 / 2).extrude(0.75)
# Step 2: Create the second, translated cylinder
translated_cyl = cq.Workplane("XY").circle(0.249945 / 2).extrude(0.75).translate((0, 0, 0.125404))
# Step 3: Subtract the second cylinder from the first to form the crescent
crescent = base_cyl.cut(translated_cyl)
# Center the crescent by translating by -0.75/2 = -0.375 along Y
crescent_centered = crescent.translate((0, -0.375, 0))
crescent_centered.val().exportStl("MCTS_with_CoT.stl")