from cadquery import cq

# Create a sketch of an irregular rhombus
irregular_rhombus = cq.Sketch()
irregular_rhombus.add(cq.Spline([(-0.215997, -0.071707), (0.283196/2 - 0.086266, -0.571139/2 + 0.128415), (0.283196/2 + 0.154673, 0.571139/2 - 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]))
irregular_rhombus = irregular_rhombus.close()

# Extrude the sketch to form the main body of the excavator
main_body = irregular_rhombus.extrude(0.493701)

# Create a rectangular prism
rectangular_prism = cq.Workplane('XY').rect(0.1323, 0.78659).extrude(0.203642)

# Rotate the rectangular prism around the Z-axis
rectangular_prism = rectangular_prism.rotate((0, 0, 1), -41.7)

# Translate the rectangular prism to the specified position
rectangular_prism = rectangular_prism.translate((0.223543, -0.361526, 0.301748))

# Attach the rectangular prism to the center of one of the extruded edges on the rhombus
result = main_body.union(rectangular_prism)

# Export the result as an STL file
result.val().exportStl('Const.stl')