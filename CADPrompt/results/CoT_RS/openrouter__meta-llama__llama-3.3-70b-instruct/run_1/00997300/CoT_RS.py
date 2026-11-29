from cadquery import cq

# Create a new CadQuery assembly
result = None

# Create a large cylinder with a height of 0.375 units and a diameter of 1.5 units
main_cylinder = cq.Workplane('XY').circle(0.75).extrude(0.375)

# Create a central hole through the cylinder with a diameter of0.1875units
central_hole = cq.Workplane('XY').circle(0.09375).extrude(0.375)

# Create three smaller holes, each with a diameter of0.1125units
small_hole1 = cq.Workplane('XY').circle(0.05625).extrude(0.375)
small_hole2 = cq.Workplane('XY').circle(0.05625).extrude(0.375)
small_hole3 = cq.Workplane('XY').circle(0.05625).extrude(0.375)

# Arrange the smaller holes in a triangular formation around the central hole
small_hole1 = small_hole1.translate((0.2125,0, 0))
small_hole2 = small_hole2.translate((-0.10625, 0.18475, 0))
small_hole3 = small_hole3.translate((-0.10625, -0.18475, 0))

# Subtract the central hole and smaller holes from the main cylinder
result = main_cylinder - central_hole - small_hole1 - small_hole2 - small_hole3

# Save the result as an STL file
result.val().exportStl('CoT_RS.stl')