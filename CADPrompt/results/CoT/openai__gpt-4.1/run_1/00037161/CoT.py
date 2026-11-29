import cadquery as cq

# Step 1: Create the main square solid
square = cq.Workplane("XY").box(1.5, 1.5, 0.0255, centered=[True, True, False])

# Step 2: Cut the inner rectangle (hole) from the center
result = square.cut(
    cq.Workplane("XY")
      .rect(0.12, 0.24, centered=[True, True])
      .extrude(0.0255)
)

# Step 3: Export the result as STL
result.val().exportStl("CoT.stl")