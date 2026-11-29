from cadquery import cq

# Step 1: Create a rectangular prism base with specified dimensions.
length = 1.5
width = 1.02857
height = 0.17143
base = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the positions of the four holes relative to the corners of the rectangular prism.
hole1_position = (0.263507, 0.219429, 0.17143)
hole2_position = (1.5 - 0.263507, 0.219429, 0.17143)
hole3_position = (0.263507, 1.02857 - 0.219429, 0.17143)
hole4_position = (1.5 - 0.263507, 1.02857 - 0.219429, 0.17143)

# Step 3: Create four cylindrical holes with specified diameter at the defined positions.
hole_diameter = 0.095635
hole1 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(height)
hole2 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(height)
hole3 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(height)
hole4 = cq.Workplane("XY").circle(hole_diameter / 2).extrude(height)

# Translate holes to their respective positions
hole1 = hole1.translate((hole1_position[0], hole1_position[1], 0))
hole2 = hole2.translate((hole2_position[0], hole2_position[1], 0))
hole3 = hole3.translate((hole3_position[0], hole3_position[1], 0))
hole4 = hole4.translate((hole4_position[0], hole4_position[1], 0))

# Step 4: Perform Boolean subtraction to remove the holes from the rectangular prism.
result = base.cut(hole1).cut(hole2).cut(hole3).cut(hole4)

# Export the result as an STL file
result.val().exportStl("Const.stl")