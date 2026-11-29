from cadquery import cq

# Step 1: Create a sketch of a long rectangle for the wrench body
length = 0.848067
width = 0.197368
rect = cq.Workplane("XY").rect(length, width)

# Step 2: Replace the ends of the rectangle with two circles
radius1 = 0.157782
radius2 = 0.196626
assert radius1 > width / 2, "Circle 1 radius should be larger than half the width"
assert radius2 > width / 2, "Circle 2 radius should be larger than half the width"
circle1 = cq.Workplane("XY").circle(radius1).translate((0, 0))
circle2 = cq.Workplane("XY").circle(radius2).translate((length, 0))

# Step 3: Extrude the sketch to form the basic shape of the wrench
extrude_height = 1.0
wrench_body = cq.Workplane("XY").moveTo(0, width/2).lineTo(length, width/2).lineTo(length, -width/2).lineTo(0, -width/2).close().extrude(extrude_height)

# Step 4: Create a circular hole within the smaller circular end
hole1_radius = 0.094737 / 2
hole1 = cq.Workplane("XY").circle(hole1_radius).translate((0, 0)).extrude(extrude_height)

# Step 5: Create a circular hole within the larger circular end
hole2_radius = 0.094737 / 2
hole2 = cq.Workplane("XY").circle(hole2_radius).translate((length, 0)).extrude(extrude_height)

# Combine all the shapes
cq.Workplane("XY").add(wrench_body).cut(hole1).cut(hole2).val().exportStl("Const.stl")