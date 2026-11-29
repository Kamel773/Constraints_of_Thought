import cadquery as cq

# Base dimensions
base_length = 0.337772
base_width = 0.75
base_height = 0.021792

# Margin
margin = 0.01816

# Inner cutout dimensions
cutout_length = base_length - 2 * margin
cutout_width = base_width - margin  # Only margin on top, not bottom (for 'U' shape)

# Create the base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Cut the central rectangle to form the U-shape
result = result.faces('>Z').workplane().center(0, (margin - base_width / 2)).rect(cutout_length, cutout_width).cutBlind(-base_height)

# Extrude the U-shaped face by a small amount (example: 0.005 units)
extrude_amt = 0.005
result = result.faces('>Z').workplane().add(result.faces('>Z').val()).extrude(extrude_amt)

# Export to STL
result.val().exportStl("ToT.stl")