import cadquery as cq

# Dimensions
d1 = 0.192096  # First cylinder diameter
h1 = 0.248985  # First cylinder height
d2 = 0.13302   # Second cylinder diameter
h2 = 0.220645  # Second cylinder height
d3 = 0.250707  # Third cylinder diameter
h3 = 0.070261  # Third cylinder height
d_cut = 0.098666  # Cut-out diameter
h_cut = h1 + h2 + h3  # Total height for the cut-out

# Step 1: Create the first cylinder (base)
part = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Step 2: Create the second cylinder on top of the first
part = part.union(
    cq.Workplane("XY")
      .circle(d2/2).extrude(h2)
      .translate((0, 0, h1))
)

# Step 3: Create the third cylinder on top of the second
part = part.union(
    cq.Workplane("XY")
      .circle(d3/2).extrude(h3)
      .translate((0, 0, h1 + h2))
)

# Step 4: Create the through cut-out
part = part.cut(
    cq.Workplane("XY")
      .circle(d_cut/2).extrude(h_cut)
)

# Export to STL
part.val().exportStl("CoT_RS.stl")
