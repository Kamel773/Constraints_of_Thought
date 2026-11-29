import cadquery as cq
# Step 1: Create the first (base) cylinder
d1 = 0.38527
h1 = 0.256849
base_cyl = cq.Workplane("XY").circle(d1/2).extrude(h1)
# Step 2: Create the second cylinder, base centered and coincident with the first cylinder's base
d2 = 0.256849
h2 = 0.493151
second_cyl = cq.Workplane("XY").circle(d2/2).extrude(h2)
# Step 3: Fuse the two cylinders
total = base_cyl.union(second_cyl)
total.val().exportStl("MCTS_with_CoT.stl")