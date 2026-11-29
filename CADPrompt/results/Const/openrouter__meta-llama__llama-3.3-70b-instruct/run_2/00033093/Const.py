from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.16102
width = 0.0729
height = 1.5
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Position the first hole, which is the left hole, with specified offset from the left edge and top of the rectangle.
hole1_x = 0.252909
hole1_y = 0.595655
hole1_diameter = 0.072899
hole1 = cq.Workplane("XY").circle(hole1_diameter / 2).extrude(height)
hole1 = hole1.translate((hole1_x, width / 2, hole1_y))

# Step 3: Position the second hole, which is the right hole, with specified offset from the right edge and top of the rectangle, maintaining symmetry with the left hole.
hole2_x = length - 0.127776
hole2_y = hole1_y
hole2_diameter = hole1_diameter
hole2 = cq.Workplane("XY").circle(hole2_diameter / 2).extrude(height)
hole2 = hole2.translate((hole2_x, width / 2, hole2_y))

# Step 4: Cut out the left hole from the rectangular base plate.
result = rectangle.cut(hole1)

# Step 5: Cut out the right hole from the rectangular base plate, ensuring it is parallel to the left hole.
result = result.cut(hole2)

# Export the result as an STL file
result.val().exportStl("Const.stl")