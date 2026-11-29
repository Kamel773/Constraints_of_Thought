from cadquery import cq

# Step 1: Create a sketch of an irregular rhombus using the given points to form the base of the excavator.
points = [(-0.215997, -0.071707), (0.283196/2 - 0.086266, -0.571139/2 + 0.128415), (0.283196/2 + 0.154673, 0.571139/2 - 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]

# Step 2: Extrude the irregular rhombus sketch by a height of 0.493701 to form the main body of the excavator.
result = (cq.Workplane("XY")
          .polyline(points)
          .close()
          .extrude(0.493701)
           )

# Step 3: Create a rectangular prism with dimensions 0.1323 by 0.78659 by 0.203642 and rotate it by -41.7 degrees around the Z-axis before translating it to the specified position.
prism = (cq.Workplane("XY")
         .rect(0.1323, 0.78659)
         .extrude(0.203642)
         .rotateAboutCenter((0,0,1), -41.7)
         .translate((0.223543, -0.361526, 0.301748))
          )

# Combine the two parts
result = result.union(prism)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")