import cadquery as cq

# Main rectangle parameters
main_length = 1.05
main_width = 0.375
main_height = 0.9

# Groove rectangle parameters
groove_length = 0.6
groove_width = 0.15
groove_height = 0.9  # same as main_height

# Create main body
result = cq.Workplane("XY").box(main_length, main_width, main_height)

# Position for grooves: centered in Y and Z, attached to left (-X) and right (+X) faces
# Both grooves should be attached to the side faces, protruding outwards (i.e., away from the box)
# For left face, extrude in -X direction; for right face, extrude in +X direction

# Left groove (attach at -X face, extrude in -X direction)
result = result.faces("<X").workplane(centerOption="CenterOfBoundBox").center(0, 0).rect(groove_width, groove_length).extrude(-groove_height)

# Right groove (attach at +X face, extrude in +X direction)
result = result.faces(">X").workplane(centerOption="CenterOfBoundBox").center(0, 0).rect(groove_width, groove_length).extrude(groove_height)

# Export STL
result.val().exportStl("MCTS_with_Const.stl")
