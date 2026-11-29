import cadquery as cq

# Dimensions
diam1 = 0.192096  # First cylinder diameter
height1 = 0.248985  # First cylinder height
diam2 = 0.13302   # Second cylinder diameter
height2 = 0.220645  # Second cylinder height
diam3 = 0.250707  # Third cylinder diameter
height3 = 0.070261  # Third cylinder height
cutout_diam = 0.098666  # Cut-out diameter
cutout_height = height1 + height2 + height3  # Total assembly height

# Step 1: Create the first cylinder
part = cq.Workplane("XY").circle(diam1/2).extrude(height1)

# Step 2: Add the second, smaller cylinder to the base of the first
# It connects to the center of the first cylinder's base (i.e., placed at Z=0)
part = part.union(
    cq.Workplane("XY")
      .circle(diam2/2)
      .extrude(height2)
)

# Step 3: Add the third, larger cylinder to the other base of the second cylinder
# It should be placed at Z = height2 (stacked on top of the second cylinder)
part = part.union(
    cq.Workplane("XY")
      .workplane(offset=height2)
      .circle(diam3/2)
      .extrude(height3)
)

# Step 4: Cut a central hole through all three cylinders
part = part.cut(
    cq.Workplane("XY")
      .circle(cutout_diam/2)
      .extrude(cutout_height)
)

# Export as STL
part.val().exportStl("CoT.stl")
