import cadquery as cq

# Dimensions (in meters)
vertical_length = 0.036      # X direction (front view: 'length')
vertical_width = 0.0135      # Y direction (front view: 'width')
vertical_height = 0.9        # Z direction (extrude height)

crossbar_length = 0.24       # X direction (horizontal 'T' crossbar)
crossbar_width = 0.0135      # Y direction (thickness matches main body)
crossbar_extrude = 0.036     # Z direction (thickness, matches main body X)
crossbar_offset_from_top = 0.15   # Z offset from top of vertical stem

# 1. Vertical Rectangle (main 'stem')
stem = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height)
)

# 2. Horizontal Rectangle (crossbar)
# The crossbar's center Z is:
#   top of stem - crossbar_offset_from_top - (crossbar_extrude/2)
#   = vertical_height - 0.15 - (crossbar_extrude/2)
# But since we'll extrude symmetrically below/above the sketch, we'll build the crossbar sketch at the correct Z, then extrude symmetrically.

# Crossbar will be extruded along the X axis (0.036) or along Z? Spec:
#   - crossbar is 0.24m long (X), 0.0135m wide (Y), extruded 0.036m (Z)
#   - The crossbar is 'horizontal', so it extends across X, has same width as stem (Y), and is extruded in Z (just like the stem)
# So: crossbar is a flat rectangle (0.24 x 0.0135) at the correct Z, extrude 0.036m in Z, centered or offset? We'll align it so the front faces are flush.

crossbar_center_z = vertical_height - crossbar_offset_from_top - (crossbar_extrude/2)

crossbar = (
    cq.Workplane("XY")
    .workplane(offset=crossbar_center_z)
    .rect(crossbar_length, crossbar_width)
    .extrude(crossbar_extrude)
)

# 3. Combine (union)
result = stem.union(crossbar)

# 4. Export
result.val().exportStl("MCTS_with_Const.stl")
