import cadquery as cq
# Step 1: Create main rectangle body
main_length = 1.05
main_width = 0.375
main_height = 0.9
result = cq.Workplane('XY').rect(main_length, main_width).extrude(main_height)
# Step 2: Add left protruding rectangle
side_length = 0.6
side_width = 0.15
side_height = main_height
# Position center of left face
left_face_x = -main_length/2
# On left face, Y and Z center
result = result.faces("<X").workplane(centerOption="CenterOfMass")\
    .center(0, 0)\
    .rect(side_length, side_width).extrude(-side_height)
# Step 3: Add right protruding rectangle
right_face_x = main_length/2
result = result.faces(">X").workplane(centerOption="CenterOfMass")\
    .center(0, 0)\
    .rect(side_length, side_width).extrude(side_height)
result.val().exportStl("MCTS_with_Const.stl")