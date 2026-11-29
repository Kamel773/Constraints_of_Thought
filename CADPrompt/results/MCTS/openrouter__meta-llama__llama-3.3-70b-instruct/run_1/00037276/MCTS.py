from cadquery import cq

cq = cq
# Step 1: Sketch two circles
r1 = 0.485133 / 2
r2 = 0.157385 / 2
total_length = 0.993343
distance_between_circles = total_length - r1 - r2

# Create a new CadQuery object
obj = cq.Workplane("XY").moveTo(0, 0).circle(r1).moveTo(distance_between_circles, 0).circle(r2)

# Step 2: Connect the two circles with two lines that are tangent to both circles to form a closed shape
obj = obj.add(cq.Workplane("XY").moveTo(0, r1).lineTo(distance_between_circles, r2).lineTo(distance_between_circles, -r2).lineTo(0, -r1).close())

# Step 3: Extrude the closed shape formed by the connected circles by a width of 0.243343 units to create the 3D object
result = obj.extrude(0.243343)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")