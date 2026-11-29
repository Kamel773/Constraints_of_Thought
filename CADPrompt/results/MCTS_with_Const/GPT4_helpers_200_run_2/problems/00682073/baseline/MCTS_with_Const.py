import cadquery as cq
# Create the base block
result = cq.Workplane("XY").box(0.75, 0.5, 0.75)
# Cut the center slot to form the U-shape
# The slot: 0.25 (length, X), 0.5 (height, Z), cut down 0.25 (Y)
# Top face center is at (0, 0.25, 0)
slot_center_x = 0  # Centered horizontally
slot_center_y = 0.25  # At the top edge (Y = +0.25 from center)
slot_center_z = 0     # Centered in Z
result = result.faces(">Y").workplane(centerOption="CenterOfMass") \
    .center(slot_center_x, slot_center_z) \
    .rect(0.25, 0.5).cutBlind(-0.25)
result.val().exportStl("MCTS_with_Const.stl")