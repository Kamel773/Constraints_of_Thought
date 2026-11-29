import cadquery as cq

# Parameters
cyl_diameter = 1.27949
cyl_height = 1.0  # Arbitrary height, not specified, so choose 1.0 unit
rect_length = 0.787604
rect_width = 0.506095
rect_height = cyl_height + 2  # Make sure the rectangle fully cuts through the cylinder

# Step 1: Create the cylinder main body
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Step 2: Create the rectangular prism (box) at the center
rect_box = (
    cq.Workplane("XY")
    .rect(rect_length, rect_width)
    .extrude(rect_height, both=True)
)

# Step 3: Ensure both are centered (default for both)
# Step 4: Subtract rectangle from cylinder
result = cylinder.cut(rect_box)

# Export the result as STL
result.val().exportStl("Const.stl")