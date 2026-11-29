import cadquery as cq

# Parameters
base_diameter = 1.5
base_height = 0.06
inner_diameter = 0.75
inner_height = 0.375
rect_length = 0.21
rect_width = 0.45
rect_padding = 0.12

# Step 1: Create the base cylinder
result = cq.Workplane("XY").circle(base_diameter/2).extrude(base_height)

# Step 2: Create the inner cylinder on top of the base, centered
result = result.union(
    cq.Workplane("XY")
      .circle(inner_diameter/2)
      .extrude(inner_height)
)

# Step 3: Cut the rectangle
# Calculate the X position for the rectangle:
# The outer edge is at +base_diameter/2
# We want a padding of rect_padding from the edge, so the rectangle's outermost face is at (base_diameter/2 - rect_padding)
# The rectangle's center is at (base_diameter/2 - rect_padding) - rect_length/2
rect_x = (base_diameter/2 - rect_padding) - rect_length/2
rect_y = 0  # centered in Y

# The rectangle should cut through the entire object, so extrude in Z beyond the tallest feature
cut_height = base_height + inner_height + 0.1

rect = (
    cq.Workplane("XY")
      .center(rect_x, rect_y)
      .rect(rect_length, rect_width)
      .extrude(cut_height)
)

result = result.cut(rect)

# Export
result.val().exportStl("CoT.stl")
