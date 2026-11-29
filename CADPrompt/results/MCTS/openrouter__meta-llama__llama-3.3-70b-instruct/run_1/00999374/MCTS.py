from cadquery import cq

# Step 1: Create a sketch of an irregular rhombus
points = [(-0.215997, -0.071707), (0.283196/2 - 0.086266, -0.571139/2 + 0.128415), (0.283196/2 + 0.154673, 0.571139/2 - 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]
irregular_rhombus = cq.Sketch()
for i, point in enumerate(points):
    if i == 0:
        irregular_rhombus = irregular_rhombus.vertex(*point)
    else:
        irregular_rhombus = irregular_rhombus.lineTo(*point)
irregular_rhombus = irregular_rhombus.close()

# Step 2: Extrude the irregular rhombus sketch by a height of 0.493701
main_body = irregular_rhombus.extrude(0.493701)

# Step 3: Create a rectangular prism with dimensions 0.1323 by 0.78659 by 0.203642 and apply the specified rotation and translation
rectangular_prism = cq.Workplane().rect(0.1323, 0.78659).extrude(0.203642)
rectangular_prism = rectangular_prism.rotate((0, 0, 1), -41.7).translate((0.223543, -0.361526, 0.301748))

# Combine the main body and the rectangular prism
excavator = main_body.union(rectangular_prism)

# Save the output as an STL file
excavator.val().exportStl("MCTS.stl")