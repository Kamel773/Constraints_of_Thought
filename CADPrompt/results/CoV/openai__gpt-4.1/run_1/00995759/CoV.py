import cadquery as cq

# Create a box
result = cq.Workplane('XY').rect(0.75, 0.5).extrude(0.375)

# Arc details
semi_dia = 0.5357
semi_rad = semi_dia / 2

# Cut a semi-circular slot, ensuring threePointArc points are not colinear and properly placed
result = (
    result
    .faces('>X')
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)
    .moveTo(0, -semi_rad)
    .threePointArc((semi_rad, 0), (0, semi_rad))
    .lineTo(0, -semi_rad)
    .close()
    .cutBlind(-0.75)
)

# Export as STL
result.val().exportStl('CoV.stl')