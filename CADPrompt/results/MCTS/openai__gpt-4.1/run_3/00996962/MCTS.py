import cadquery as cq

# Plate dimensions
plate_length = 1.5
plate_width = 1.37143
plate_height = 0.078171

# Groove dimensions
slot_length = 0.085714
slot_height = plate_height  # The groove spans the full height (thickness) of the plate
slot_width = slot_length    # 'length' here refers to slot width along X

# The groove is on the front face (YZ plane at X=0), and its left edge is 0.685714 from the left edge
slot_left_edge_from_left = 0.685714
slot_center_x = slot_left_edge_from_left + slot_length / 2 - plate_length / 2  # Centered rel. to plate origin (which is center)

# Build the plate
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
)

# On the front face (YZ plane at X=+plate_length/2), cut the slotted groove
result = (
    result.faces("+X")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(slot_center_x, 0, 0))
    .rect(slot_length, slot_height)
    .cutBlind(-plate_width)
)

# Export as STL
result.val().exportStl("MCTS.stl")