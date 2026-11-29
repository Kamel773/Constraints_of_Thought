from cadquery import cq

cq = cq
# Create a workplane at Z=0
result = (cq.Workplane("XY")
           # Create a rectangle with dimensions 1.5 by 1.5 units
           .rect(1.5, 1.5)
           # Extrude the rectangle to a height of 0.09375 units
           .extrude(0.09375)
           # Create a workplane at the bottom of the solid
           .faces("<Z")
           # Create a right triangle with one side along the bottom edge of the square measuring 1.125 units
           # and the other side along the right edge measuring 1.3125 units
           .workplane(offset=0)
           .moveTo(1.5 - 1.3125, 0)
           .lineTo(1.5, 0)
           .lineTo(1.5, 1.125)
           .close()
           # Cut out the triangle from the solid
           .cutThruAll())

# Save the result to an STL file
result.val().exportStl("ToT.stl")