import cadquery as cq

# Dimensions
diam1 = 0.192096  # First cylinder diameter
height1 = 0.248985  # First cylinder height
diam2 = 0.13302   # Second cylinder diameter
height2 = 0.220645  # Second cylinder height
diam3 = 0.250707  # Third cylinder diameter
height3 = 0.070261  # Third cylinder height
diam_cut = 0.098666  # Cut-out diameter
height_total = height1 + height2 + height3  # Total height for cut-out

# Start with the first (bottom) cylinder
result = cq.Workplane("XY").circle(diam1/2).extrude(height1)

# Add the second (middle) cylinder on top of the first
result = result.union(
    cq.Workplane("XY")
      .circle(diam2/2)
      .extrude(height2)
      .translate((0, 0, height1))
)

# Add the third (top) cylinder on top of the second
result = result.union(
    cq.Workplane("XY")
      .circle(diam3/2)
      .extrude(height3)
      .translate((0, 0, height1 + height2))
)

# Create the through-hole cut-out
result = result.cut(
    cq.Workplane("XY")
      .circle(diam_cut/2)
      .extrude(height_total + 0.01)  # Slightly longer to ensure through cut
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
