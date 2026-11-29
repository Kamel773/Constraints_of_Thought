import cadquery as cq

# Step 1: Create the base square and extrude
base = (
    cq.Workplane("XY")
      .rect(0.75, 0.75)
      .extrude(0.25)
)

# Step 2: Sketch the small square at the top-right corner
# The small square is 0.15 x 0.15 units
# Its bottom-left corner should align with the top-right corner of the base
# The base's top-right corner in the XY plane is at (0.75/2, 0.75/2) = (0.375, 0.375)
# The small square's center is at (0.375 - 0.15/2, 0.375 - 0.15/2) = (0.3, 0.3)
small_square_center_x = 0.375 - 0.15/2
small_square_center_y = 0.375 - 0.15/2

cutout = (
    cq.Workplane("XY")
      .workplane(offset=0.25)  # move to the top face
      .center(small_square_center_x, small_square_center_y)
      .rect(0.15, 0.15)
      .extrude(-0.5)  # negative extrusion (cut)
)

# Step 3: Subtract the small cutout from the base
result = base.cut(cutout)

# Export to STL
result.val().exportStl("CoT_RS.stl")
