from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').rect(1.5, 1.2).extrude(0.15)

# Create a large circular hole in the center
result = result.faces('>Z').hole(0.675 / 2)

# Create two smaller circular holes on the left and right sides
small_hole_left = cq.Workplane('XY').circle(0.1968 / 2).extrude(0.15)
small_hole_right = cq.Workplane('XY').circle(0.1968 / 2).extrude(0.15)

small_hole_left = small_hole_left.move((0.675/2 + 0.033, 0, 0))
small_hole_right = small_hole_right.move((-0.675/2 - 0.033, 0, 0))

result = result.cut(small_hole_left)
result = result.cut(small_hole_right)

# Save the output as an STL file
result.val().exportStl("CoT.stl")