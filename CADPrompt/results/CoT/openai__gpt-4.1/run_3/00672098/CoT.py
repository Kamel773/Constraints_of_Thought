import cadquery as cq

# Base rectangle dimensions
total_length = 0.337772  # X
width = 0.75             # Y
height = 0.021792        # Z
margin = 0.01816         # Margin on sides and top

# Calculate cutout (inner rectangle) dimensions
cutout_length = total_length - 2 * margin  # Remove margin from both sides (X)
cutout_width = width - margin              # Remove margin from top only (Y)

# Start with the base
result = (
    cq.Workplane('XY')
      .box(total_length, width, height)
)

# Extrude the base by a small amount to add thickness (NOT by using workplane/extrude, as .faces('>Z').workplane().extrude() expects a sketch)
extrude_amount = 0.005  # Small extrusion

# Simply make the box base thicker by adding extrude_amount to height
# So full_height is what you want
full_height = height + extrude_amount
result = (
    cq.Workplane('XY')
      .box(total_length, width, full_height)
)

# Position the cutout so that it leaves margin at both sides and at the top (along Y+), flush on the bottom (Y-)
cutout_center_x = 0  # Centered in X
# For the cutout, center in Y so the lower edge is flush with Y- face (bottom),
# i.e., the center is at (cutout_width/2 + margin/2) above Y=0
cutout_center_y = (-(width / 2)) + (cutout_width / 2)

# Cut the slot after the thicker base is created
result = (
    result.cut(
        cq.Workplane('XY')
          .center(cutout_center_x, cutout_center_y)
          .box(cutout_length, cutout_width, full_height + 0.001, centered=(True, True, True))
    )
)

# Export to STL
result.val().exportStl("CoT.stl")
