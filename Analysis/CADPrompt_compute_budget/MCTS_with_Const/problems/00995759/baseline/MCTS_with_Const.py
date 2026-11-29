import cadquery as cq

# Parameters
length = 0.75
width = 0.5
height = 0.375
semi_diameter = 0.5357
semi_radius = semi_diameter / 2

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Create the semi-circular cutout on one of the longer sides (along +Y face)
# The center of the semi-circle is placed at the midpoint of the chosen side, with its flat edge flush with the face
result = (
    result.faces("+Y")
    .workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)
    .transformed(offset=(0, 0, height/2))
    .center(0, 0)
    .moveTo(0, -semi_radius)
    .threePointArc((semi_radius, 0), (0, semi_radius))
    .lineTo(-semi_radius, 0)
    .close()
    .cutBlind(-width/2 - semi_radius)  # Ensure the cut passes fully through the block
)

result.val().exportStl("MCTS_with_Const.stl")