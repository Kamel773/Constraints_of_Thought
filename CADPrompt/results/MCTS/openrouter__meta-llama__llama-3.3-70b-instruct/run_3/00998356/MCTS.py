from cadquery import cq

# Step 1: Sketch an isosceles triangle with a base length of approximately1.19143 units and a height from the base to the top vertex of approximately0.85714 units.
triangle = (cq.Sketch()
   .segment((0, 0), (0.595715, 0))
   .segment((0.595715,0), (0,0.85714))
   .segment((0, 0.85714), (0, 0))
)

# Step 2: Round the edges of the two bottom corners of the triangle using a radius of 0.094286 units for the inner circle and an outer diameter of 0.214604 units for the rounding, and sketch small circular holes near each corner with a diameter of 0.094286 units.
triangle = triangle.fillet(0.094286)
triangle = triangle.fillet(0.094286)

hole1 = triangle.circle((0, 0), 0.094286 / 2)
hole2 = triangle.circle((0.595715, 0), 0.094286 / 2)
hole3 = triangle.circle((0, 0.85714), 0.094286/ 2)

# Step 3: Extrude the modified sketch to a height of 085714 units to form the 3D object.
result = (cq.Workplane('XY')
   .add(triangle)
   .extrude(0.085714)
)

# Step 4: Cut a rectangular section from the top flat edge and a cylindrical hole near the base center, then rotate and translate the object to align and position it as required.
result = result.faces('>Z').fillet(0.01)
result = result.faces('<Z').hole(0.1, 0.2)
result = result.translate((0, 0,0.5))
result = result.rotate((0, 0, 0), (0, 1, 0), 45)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")