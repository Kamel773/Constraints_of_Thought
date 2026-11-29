from cadquery import cq

# Create a square base plate with specified dimensions
base_plate = cq.Workplane("XY").rect(0.830095, 0.830095).extrude(0.1703531)

# Hollow out the inside by cutting a smaller square
hollowed_plate = base_plate.faces("+Z").workplane(-0.105467).rect(0.676879, 0.676879).cutThruAll()

# Create a small circle at the bottom of the square
circle = cq.Workplane("XY").circle(0.327945 / 2).extrude(0.105467)

# Create four smaller circles near the corners of the square
circle1 = cq.Workplane("XY").moveTo(-0.4150475, -0.4150475).circle(0.25606 / 2).extrude(0.094448)
circle2 = cq.Workplane("XY").moveTo(0.4150475, -0.4150475).circle(0.25606 / 2).extrude(0.094448)
circle3 = cq.Workplane("XY").moveTo(-0.4150475, 0.4150475).circle(0.25606 / 2).extrude(0.094448)
circle4 = cq.Workplane("XY").moveTo(0.4150475, 0.4150475).circle(0.25606 / 2).extrude(0.094448)

# Combine all the shapes
cq_model = hollowed_plate.union(circle).union(circle1).union(circle2).union(circle3).union(circle4)

cq_model.val().exportStl("Const.stl")