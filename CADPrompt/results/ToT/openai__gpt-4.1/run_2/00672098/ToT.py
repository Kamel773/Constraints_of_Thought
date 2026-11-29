import cadquery as cq

# Base dimensions
base_length = 0.337772
base_width = 0.75
base_height = 0.021792

# Margin for inner cut
margin = 0.01816

# Calculate inner cut dimensions
inner_length = base_length - 2 * margin
inner_width = base_width - margin  # Only margin at top (along width)

# Create the base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Cut the inner rectangle to form the U-shape
result = result.faces('>Z').workplane()
result = result.center(0, -margin/2)  # Center the cutout: align top margin
result = result.rect(inner_length, inner_width, forConstruction=False)
result = result.cutBlind(-base_height)

# Extrude the U-shaped sketch by a small amount
extrude_amount = 0.005  # Small extrusion value
result = result.faces('>Z').workplane().rect(base_length, base_width).cutBlind(-extrude_amount)

result.val().exportStl("ToT.stl")