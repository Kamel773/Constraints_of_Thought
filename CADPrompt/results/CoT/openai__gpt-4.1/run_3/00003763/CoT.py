import cadquery as cq

# Dimensions
d1 = 0.192096  # diameter of first cylinder
h1 = 0.248985  # height of first cylinder
d2 = 0.13302   # diameter of second cylinder
h2 = 0.220645  # height of second cylinder
d3 = 0.250707  # diameter of third cylinder
h3 = 0.070261  # height of third cylinder
cutout_d = 0.098666  # diameter of cut-out
cutout_h = h1 + h2 + h3  # total height = 0.539891

# Step 1: First cylinder
result = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Step 2: Second cylinder on base of first cylinder
result = result.union(
    cq.Workplane("XY")
      .circle(d2/2)
      .extrude(h2)
      .translate((0, 0, -h2))  # move it so it's attached to the base (downwards)
)

# Step 3: Third (larger) cylinder on other base of second cylinder
result = result.union(
    cq.Workplane("XY")
      .circle(d3/2)
      .extrude(h3)
      .translate((0, 0, -h2 - h3))  # move it so it's attached to the bottom of second cylinder
)

# Step 4: Cut-out through entire assembly (centered)
result = result.cut(
    cq.Workplane("XY")
      .circle(cutout_d/2)
      .extrude(cutout_h)
      .translate((0,0,-h2-h3))  # start at very bottom, through all
)

# Export to STL
result.val().exportStl("CoT.stl")