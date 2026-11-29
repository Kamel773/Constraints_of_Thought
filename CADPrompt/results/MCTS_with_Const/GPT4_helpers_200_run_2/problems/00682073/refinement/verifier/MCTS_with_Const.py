import cadquery as cq
# Create the base block
result = cq.Workplane("XY").box(0.75, 0.5, 0.75)
# Cut the center slot to form the U-shape
# The slot: 0.25 (length, X), 0.5 (height, Z), cut down 0.25 (Y)
# Place the cutout in the middle of the top face, aligned with the top edge
top_face_y = 0.25  # The top face is at Y = +0.25 (since the box is 0.5 wide)
# The cutout origin should be centered in X (0), start at the top edge (Y = +0.25), and centered in Z (0)
# The workplane is on the top face (">Y"); move the cutout so its lower edge aligns with the top edge of the block
slot_length = 0.25
slot_height = 0.5
slot_depth = 0.25
# On the top face, center in X and Z, but move in Y so the slot aligns with the top edge:
# Because the slot is 0.25 long, its center must be at Y = (0.5/2) - (0.25/2) = 0.125
slot_center_y = (0.5/2) - (slot_length/2)
result = result.faces(">Y").workplane(centerOption="CenterOfMass") \
    .center(0, 0) \
    .transformed(offset=(slot_center_y, 0, 0), rotate=(0,0,0)) \
    .rect(slot_length, slot_height) \
    .cutBlind(-slot_depth)
result.val().exportStl("MCTS_with_Const.stl")
