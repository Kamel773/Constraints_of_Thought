from cadquery import cq

# Create a rectangle with dimensions 1.40217 units in length, 0.062517 units in width, and 0.75 units in height, and extrude it
rect1 = (cq.Workplane("XY").rect(1.40217, 0.062517).extrude(0.75))

# Create another rectangle on top of the first one with dimensions 1.27174 units in length, 0.103421 units in width, and 0.75 units in height
rect2 = (cq.Workplane("XY").rect(1.27174, 0.103421).extrude(0.75))

# Create a vertically opposite isosceles trapezoid on top of the second rectangle
trap = (cq.Workplane("XY").moveTo(0, 0.05171).lineTo(1.33696/2, 0.03336).lineTo(1.33696/2, 0.75).lineTo(-1.33696/2, 0.75).lineTo(-1.33696/2, 0.03336).lineTo(0, 0.05171).close().extrude(0.75))

# Combine all parts into one object
result = rect1.union(rect2.translate((0, 0, 0.75))).union(trap.translate((0, -0.0253, 1.5)))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")