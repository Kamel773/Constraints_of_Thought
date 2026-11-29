from cadquery import cq

diameter = 0.955953
width = 0.295686
base_length = 0.163062
offset = 0.698688
height = diameter - offset

# Step 1: Sketch a circle with a diameter of 0.955953 units
result = cq.Workplane("XY").circle(diameter/2).extrude(height)

# Step 2: Cut out a small isosceles trapezium from the top of the circle
trapezium = (
    cq.Workplane("XY")
   .rect(base_length, width, centered=True)
   .extrude(height)
)
result = result.cut(trapezium)

# Translate the cylinder by (0, width/2, -0.272116)
result = result.translate((0, width/2, -0.272116))

# Export to STL file
result.val().exportStl("MCTS.stl")