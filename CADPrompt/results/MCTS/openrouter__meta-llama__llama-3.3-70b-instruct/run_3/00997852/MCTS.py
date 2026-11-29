from cadquery import cq

# Step 1: Sketch the base rectangle with dimensions 1.5 units in length, 0.153061 units in width, and 0.918367 units in height.
base_rect = cq.Workplane("XY").rect(1.5, 0.153061).extrude(0.918367)

# Step 2: Sketch the smaller rectangle with dimensions 1.43878 units in length and 0.841837 units in height, centered on top of the base rectangle.
smaller_rect = cq.Workplane("XY").rect(1.43878, 0.841837).extrude(0.229592)

# Step 3 & 4: Combine the base and smaller rectangles to form the tiered appearance.
tiered_rect = base_rect.union(smaller_rect.translate((0, 0, 0.918367)))

tiered_rect.val().exportStl("MCTS.stl")