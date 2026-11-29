# Import the cadquery library
from cadquery import cq

# Create a sketch of a minor sector of a circle with a radius of 0.18 units on the XZ plane
result = (cq.Workplane('XZ').moveTo(0, 0.18).threePointArc((0,0), (-0.18, 0), (-0.18, -0.18))
                       .extrude(0.75)
                       )

# Create a sketch of another sector, centered at the same point, but with a marginally smaller radius of 0.18 units
result = (result.faces('>Z').workplane().moveTo(0, 0.179).threePointArc((0, 0), (-0.179, 0), (-0.179, -0.179))
                       .cutThruAll())

# Adjust the final object's position by translating it to (0.180047, -0.375015, 0) and rotating it 180 degrees around the Z-axis
result = result.translate((0.180047, -0.37515, 0)).rotate((0,0, 1), 180)

# Save the output as an STL file
result.val().exportStl('CoT_RS.stl')