from cadquery import cq

# Step 1: Create a square base with specified dimensions
square_base = cq.Workplane("XY").rect(0.830095, 0.83095)

# Step 2: Extrude the square base to the specified height
extruded_square = square_base.extrude(0.1703531)

# Step 3: Hollow out the inside by cutting a smaller square
hollowed_square = extruded_square.faces("<Z").workplane().rect(0.676879,0.676879).cutBlind(-0.105467)

# Step 4: Center a small circle at the bottom of the square
circle = cq.Workplane("XY").circle(0.327945 / 2).extrude(0.105467)
hollowed_square = hollowed_square.union(circle.translate((0, 0, 0)))

# Step 5: Create four smaller circles near the corners of the square
small_circle = cq.Workplane("XY").circle(0.25606 / 2).extrude(0.094448)
small_circles = [
    small_circle.translate((0.415, 0.415, 0.1703531)),
    small_circle.translate((-0.415, 0.415, 0.1703531)),
    small_circle.translate((0.415,-0.415, 0.1703531)),
    small_circle.translate((-0.415,-0.415,0.1703531))
]

# Step 6: Position the smaller circles on top of the square
result = hollowed_square
for c in small_circles:
    result = result.union(c)
result.val().exportStl("Const.stl")