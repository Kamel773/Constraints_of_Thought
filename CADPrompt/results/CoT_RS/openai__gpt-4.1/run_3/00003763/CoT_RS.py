import cadquery as cq

# Dimensions
diam1 = 0.192096  # diameter of first cylinder
height1 = 0.248985

diam2 = 0.13302   # diameter of second cylinder
height2 = 0.220645

diam3 = 0.250707  # diameter of third cylinder
height3 = 0.070261

diam_cut = 0.098666  # diameter of cutout
height_total = height1 + height2 + height3  # 0.539891

# Step 1: First cylinder
part = cq.Workplane("XY").circle(diam1/2).extrude(height1)

# Step 2: Second cylinder, positioned at base of first cylinder
part = part.union(
    cq.Workplane("XY")
      .circle(diam2/2)
      .extrude(height2)
      .translate((0, 0, -height2))
)

# Step 3: Third cylinder, positioned at the bottom of second cylinder
part = part.union(
    cq.Workplane("XY")
      .circle(diam3/2)
      .extrude(height3)
      .translate((0, 0, -height2 - height3))
)

# Step 4: Central cut-out through the whole assembly
part = part.cut(
    cq.Workplane("XY")
      .circle(diam_cut/2)
      .extrude(height_total)
      .translate((0, 0, -height2 - height3))
)

# Export
part.val().exportStl("CoT_RS.stl")
