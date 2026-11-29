import cadquery as cq

# Dimensions
base_length = 1.5
base_height = 0.023438
margin = 0.05625

top_length = base_length - 2 * margin

doc = (
    cq.Workplane("XY")
    # Create bottom square
    .box(base_length, base_length, base_height, centered=(True, True, False))
    # Move to top face
    .faces("+Z").workplane()
    # Create top, smaller square
    .box(top_length, top_length, base_height, centered=(True, True, False))
)

# Export to STL
result = doc.val()
result.exportStl("CoT.stl")
