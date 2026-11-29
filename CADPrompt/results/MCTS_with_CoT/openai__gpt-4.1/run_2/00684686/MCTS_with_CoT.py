import cadquery as cq
# Base rectangle dimensions
base_length = 0.231564
base_width = 0.028954
base_height = 0.926255

# Hole rectangle dimensions
hole_length = 0.12897
hole_height = 0.479215
hole_offset = 0.005463  # Distance from bottom of base to bottom of hole

# Step 1 and 2: Create base plate
plate = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Step 3: Position and draw the rectangle for the hole
# The hole is on one of the side faces (width face), but the description asks for the rectangle to be positioned at the bottom of the original object.
# Assume the hole is on the main face (largest area), i.e., the 'front' face at z=0 (bottom) or z=base_height (top). We'll place it on the front (z=0) face.

# Calculate the center of the hole rectangle
hole_center_x = 0  # Centered along X (length)
hole_center_y = 0  # Centered along Y (width)
hole_center_z = hole_offset + hole_height/2 - base_height/2

# Step 4: Cut the rectangular hole
result = plate.faces("<Z").workplane(centerOption="CenterOfMass").center(hole_center_x, hole_center_y).transformed(offset=(0, 0, hole_offset)).rect(hole_length, hole_height).cutBlind(-base_height)

# Final translation
result = result.translate((-0.050509, -0.014477, 0.286873))

result.val().exportStl("MCTS_with_CoT.stl")