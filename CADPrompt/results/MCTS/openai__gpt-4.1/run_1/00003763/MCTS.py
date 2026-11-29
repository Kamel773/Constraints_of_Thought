import cadquery as cq

# Dimensions
h1 = 0.248985     # Height of first (main) cylinder
h2 = 0.220645     # Height of second (middle) cylinder
h3 = 0.070261     # Height of third (top) cylinder
d1 = 0.192096     # Diameter of first cylinder
d2 = 0.13302      # Diameter of second cylinder
d3 = 0.250707     # Diameter of third cylinder
d_hole = 0.098666 # Diameter of central cut-out
htotal = h1 + h2 + h3

# Step 1: Create base cylinder
part = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Step 2: Add second cylinder to base of first, aligned concentrically
part = part.union(
    cq.Workplane("XY")
      .circle(d2/2)
      .extrude(h2)
      .translate((0, 0, -h2))
)

# Step 3: Add third (larger) cylinder to top of second, aligned concentrically
# The top of the second cylinder is at z = -h2 + h1
z_top_second = -h2 + h1
part = part.union(
    cq.Workplane("XY")
      .circle(d3/2)
      .extrude(h3)
      .translate((0, 0, z_top_second + h2))  # which is h1
)

# Step 4: Cut a central hole through the entire assembly
part = part.cut(
    cq.Workplane("XY")
      .circle(d_hole/2)
      .extrude(htotal, both=True)
      .translate((0, 0, (h1 - h2)/2)) # Center the hole along the full stack
)

# Export the model as STL
part.val().exportStl("MCTS.stl")