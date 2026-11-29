import cadquery as cq
length = 0.75
width = 0.5
height = 0.375
diameter = 0.5357
radius = diameter / 2
# Create the rectangular block
result = cq.Workplane('XY').rect(length, width).extrude(height)
# Position the semi-circle sketch on one of the long (length) faces, here the +Y face
semi_circle_center_x = 0  # Centered along X
semi_circle_center_y = width / 2  # On +Y face
semi_circle_center_z = radius  # So the flat edge aligns with the rectangle's surface (starts at z=0)
# Make a sketch on the +Y face, at z=0, from x= -length/2 to +length/2
semi_circle = (
    cq.Workplane('YZ')
    .workplane(offset=semi_circle_center_y)
    .center(0, semi_circle_center_z)
    .moveTo(-radius, 0)
    .threePointArc((0, radius), (radius, 0))
    .lineTo(-radius, 0)
    .close()
)
# Cut the semi-circle through the block (negative extrude)
result = result.cut(
    semi_circle.extrude(width + 0.1, both=True)
)
result.val().exportStl("MCTS_with_Const.stl")