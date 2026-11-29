from cadquery import cq

# Create a cylinder with specified dimensions
cylinder = cq.Workplane('XY').circle(0.75).extrude(0.6)

# Shell the top face of the cylinder inward
shelled_cylinder = cylinder.faces('>Z').shell(-0.075)

# Translate the cylinder to the origin
translated_cylinder = shelled_cylinder.translate((0, 0, -0.3))

# Save the result as an STL file
result = translated_cylinder.val()
result.exportStl('Const.stl')