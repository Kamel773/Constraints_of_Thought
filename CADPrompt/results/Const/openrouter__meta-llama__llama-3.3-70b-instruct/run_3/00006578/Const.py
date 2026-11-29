from cadquery import cq

# Step 1: Create a rectangular prism with specified dimensions.
length = 1.5
width = 1.02857
height = 0.17143
prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the positions of the four holes relative to the corners of the prism.
hole1_x = 0.263507
hole1_y = 0.219429
hole2_x = length - 0.263507
hole2_y = 0.219429
hole3_x = 0.263507
hole3_y = width - 0.219429
hole4_x = length - 0.263507
hole4_y = width - 0.219429

# Step 3: Specify the diameter of the holes.
hole_diameter = 0.095635

# Step 4: Create the holes on the top face of the prism.
hole1 = cq.Workplane("XY").circle(hole_diameter/2).extrude(height)
hole1 = hole1.translate((hole1_x, hole1_y, 0))
hole2 = cq.Workplane("XY").circle(hole_diameter/2).extrude(height)
hole2 = hole2.translate((hole2_x, hole2_y, 0))
hole3 = cq.Workplane("XY").circle(hole_diameter/2).extrude(height)
hole3 = hole3.translate((hole3_x, hole3_y, 0))
hole4 = cq.Workplane("XY").circle(hole_diameter/2).extrude(height)
hole4 = hole4.translate((hole4_x, hole4_y, 0))

# Step 5: Combine the prism and holes using Boolean operations.
result = prism - hole1 - hole2 - hole3 - hole4
result = result.val()
result.exportStl("Const.stl")