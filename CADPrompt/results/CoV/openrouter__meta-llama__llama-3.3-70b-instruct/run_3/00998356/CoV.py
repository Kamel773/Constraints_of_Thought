# Import the cadquery library
import cadquery as cq

# Create a new workplane in the XY plane
result = cq.Workplane('XY')

# Draw a shape using lines and arcs
result = (
    result
    .moveTo(0,0)
    .lineTo(0.595715, 0)
    .threePointArc((0.595715 + 0.214604/2, 094286), (0.595715 - 0.214604/2, 0.094286))
    .lineTo(1.19143,0)
    .threePointArc((1.19143 - 0.214604/2, 094286), (1.19143 + 0.214604/2, 0.094286))
    .lineTo(0.595715,0.85714)
    .lineTo(0, 0)
    .close()
)

# Extrude the shape into 3D
result = result.extrude(0.085714)

# Fillet the edges of the shape
result = result.edges().fillet(0.01)
result = result.faces('<Z').fillet(0.01)
result = result.faces('>Z').fillet(0.01)

# Cut holes in the shape
result = (
    result
    .faces('>Z')
    .workplane()
    .moveTo(0.2, -0.4)
    .lineTo(0.8, -0.4)
    .lineTo(0.8, 0.4)
    .lineTo(0.2, 0.4)
    .close()
    .cutThruAll()
)
result = (
    result
    .faces('<Z')
    .workplane()
    .circle(0.1)
    .cutThruAll()
)

# Cut a hole at the bottom
result = result.faces('<Z').workplane().hole(0.094286/2, (0, 0))
result = result.faces('<Z').workplane().hole(0.094286/2, (1.19143, 0))

# Export the shape to an STL file
result.val().exportStl('CoV.stl')