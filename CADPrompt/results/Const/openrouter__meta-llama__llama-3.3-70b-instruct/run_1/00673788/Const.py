from cadquery import cq

# Step 1: Create a square base plate with dimensions 1.5 by 1.5 units
square_base = cq.Workplane('XY').rect(1.5, 1.5)

# Step 2: Extrude the square base plate to a height of 0.09375 units
extruded_square = square_base.extrude(0.09375)

# Step 3: Define the dimensions of the large right triangle to be cut out
triangle_base = 1.125
triangle_height = 1.3125

# Step 4: Position the right triangle at the bottom-right corner of the square for cutting
triangle = (cq.Workplane('XY')
                 .moveTo(1.5 - triangle_base, 0)
                 .lineTo(1.5, 0)
                 .lineTo(1.5, triangle_height)
                 .lineTo(1.5 - triangle_base, 0)
                 .close())

# Step 5: Cut out the large right triangle from the extruded square
result = extruded_square.cut(triangle.extrude(0.09375))

# Save the result
result.val().exportStl('Const.stl')