from cadquery import cq

# Define the parameters
d = 0.955953 # diameter of the cylinder
w = 0.295686# width of the cylinder
base_length = 0.163062 # base length of the trapezium
offset = 0.698688  # offset to calculate the height of the trapezium
height = d - offset  # height of the trapezium
translation = (0, w/2, -0.272116)  # translation to center the cylinder

# Step 1: Sketch a circle with a diameter of 0.955953units to serve as the base of the cylindrical object.
result = cq.Workplane('XY').circle(d/2).extrude(0.01)  # create a circle and extrude it slightly to create a face for cutting

# Step 2: Cut out a small isosceles trapezium from the top of the circle with a base length of 0.163062 units and a height of 0.257265 units.
trapezium = cq.Workplane('XY').rect(base_length, base_length).extrude(height)  # create a rectangle to represent the trapezium and extrude it
result = result.cut(trapezium)  # cut out the trapezium from the circle

# Step 3: Extrude the sketch, which includes the circle with the cut-out trapezium, to a height of 0.295686 units to form the cylindrical object.
result = result.faces('>Z').extrude(w)  # extrude the sketch to the desired height

# Translate the cylinder to center it appropriately
result = result.translate(translation[0], translation[1], translation[2])

# Save the output as an STL file
result.val().exportStl('MCTS.stl')