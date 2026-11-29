from cadquery import cq

# Create a sketch of a minor sector of a circle with a radius of 0.18 units on the XZ plane
sector1 = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .arc(0.18, 0, 90)
    .close()
)

# Extrude it along a path defined by a rectangle with dimensions 0.0075 by 0.750037 units, centered at (-0.00375, 0) on the XY plane
obj1 = (
    cq.Workplane('XY', origin=(-0.00375, 0))
    .rect(0.0075, 0.750037)
    .extrude(sector1)
)

# Create a sketch of another sector, centered at the same point, but with a marginally smaller radius of 0.1795 units
sector2 = (
    cq.Workplane('XZ')
    .moveTo(0, 0)
    .arc(0.1795, 0, 90)
    .close()
)

# Use this second sketch to negatively extrude through the original object to cut out the inside
obj2 = (
    obj1
    .faces('>Z')
    .workplane()
    .rect(0.0075, 0.750037)
    .cut(sector2.toPending()) # modified line, use toPending() for the cutting object
)

# Adjust the final object's position by translating it to (0.180047, -0.375015, 0) and rotating it 180 degrees around the Z-axis
final_obj = (
    obj2
    .translate((0.180047, -0.375015, 0))
    .rotate((0, 0, 1), 180)
)

# Save the output with .val().exportStl('CoT_RS.stl')
final_obj.val().exportStl('CoT_RS.stl')