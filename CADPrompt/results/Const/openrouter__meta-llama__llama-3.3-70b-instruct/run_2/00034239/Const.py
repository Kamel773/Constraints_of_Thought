from cadquery import cq

# Step 1: Create a rectangular prism base with specified dimensions.
rectangular_prism = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.15)

# Step 2: Extrude a large circular hole in the center of the rectangle.
large_hole = cq.Workplane("XY").circle(0.675 /2).extrude(0.15)

# Step 3: Position two smaller circular holes on the left and right sides of the large hole.
smaller_hole_left = cq.Workplane("XY").moveTo(-0.675 / 2 - 0.033 -0.1968 / 2, 0).circle(0.1968 /2).extrude(0.15)
smaller_hole_right = cq.Workplane("XY").moveTo(0.675 / 2 + 0.033 +0.1968 / 2, 0).circle(0.1968 /2).extrude(0.15)

# Step 4: Ensure the smaller holes are symmetrically positioned around the central hole.
# This is already achieved in the previous step.

# Step 5: Combine all geometric elements using Boolean operations to form the final object.
result = rectangular_prism - large_hole - smaller_hole_left - smaller_hole_right
result.val().exportStl("Const.stl")