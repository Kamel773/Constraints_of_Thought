import cadquery as cq
# Base rectangle dimensions
length = 0.345
width = 0.0024
base_thickness = 0.001  # minimal thickness for a solid
# Rod dimensions
rod_x = 0.00375  # width (X direction)
rod_y = 0.0075   # depth (Y direction)
rod_height = 0.345 * 3  # 3x the length of the rectangle
# Create base rectangle and extrude
base = cq.Workplane('XY').rect(length, width).extrude(base_thickness)
# Place rod at one corner (let's use the corner at (length/2, width/2))
rod_x_pos = length / 2 - rod_x / 2
rod_y_pos = width / 2 - rod_y / 2
rod = (
    base
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(rod_x_pos, rod_y_pos, 0))
    .rect(rod_x, rod_y)
    .extrude(rod_height)
)
rod.val().exportStl("MCTS_with_CoT.stl")