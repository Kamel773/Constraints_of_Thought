from cadquery import cq

# Create a square with a length and width of 0.830095 units and extrude it to a height of 0.1703531 units
result = cq.Workplane("XY").rect(0.830095, 0.830095).extrude(0.1703531)

# Hollow out the inside of the shape by cutting a smaller square from it, with dimensions 0.676879 units by 0.676879 units and a depth of 0.105467 units
result = result.faces("<Z").rect(0.676879, 0.676879).cutThruAll()

# Centered at the bottom of the square, create a small circle with a diameter of 0.327945 units that is extruded to a height slightly less than the square, specifically 0.105467 units
circle = cq.Workplane("XY").circle(0.327945 / 2).extrude(0.105467)
result = result.union(circle)

# Create four smaller circles each with a diameter of 0.25606 units and a height of 0.094448 units
small_circle = cq.Workplane("XY").circle(0.25606 / 2).extrude(0.094448)
result = result.union(small_circle.translate([0.275, 0.275, 0.1703531]))
result = result.union(small_circle.translate([-0.275, 0.275, 0.1703531]))
result = result.union(small_circle.translate([0.275, -0.275, 0.1703531]))
result = result.union(small_circle.translate([-0.275, -0.275, 0.1703531]))

# Save the output with .val().exportStl("CoT.stl")
result.val().exportStl("CoT.stl")