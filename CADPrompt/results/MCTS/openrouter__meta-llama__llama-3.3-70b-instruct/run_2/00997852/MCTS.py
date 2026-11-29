from cadquery import Assembly, Color
from cadquery import Workplane as cq

# Step 1: Create the base rectangle
base_rect = cq("XY").rect(1.5, 0.153061).extrude(0.918367)

# Step 2: Create the smaller rectangle centered on top of the base rectangle
smaller_rect = (
    cq("XY")
   .rect(1.43878, 0.841837)
   .extrude(0.229592)
   .translate((0, 0, 0.918367))  # Move to the top of the base rectangle
)

# Step 3: Combine the base and smaller rectangles to form the tiered appearance
result = base_rect.union(smaller_rect)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")