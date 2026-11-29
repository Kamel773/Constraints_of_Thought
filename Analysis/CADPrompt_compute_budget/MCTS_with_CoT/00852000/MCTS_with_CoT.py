import cadquery as cq
# Base square
length = 0.830095
width = 0.830095
height = 0.1703531
base = cq.Workplane('XY').box(length, width, height, centered=(True, True, False))

# Hollow inside by cutting a smaller square from the top
inner_length = 0.676879
inner_width = 0.676879
cut_depth = 0.105467
base = base.faces('>Z').workplane(centerOption='CenterOfMass').rect(inner_length, inner_width, centered=True).cutBlind(-cut_depth)

# Centered bottom circle (cylinder)
bottom_cyl_dia = 0.327945
bottom_cyl_height = 0.105467
base = base.faces('<Z').workplane(centerOption='CenterOfMass').center(0, 0).circle(bottom_cyl_dia/2).extrude(bottom_cyl_height)

# Four corner top cylinders
corner_cyl_dia = 0.25606
corner_cyl_height = 0.094448
# Calculate offset for circles: position near corners, but so that circles remain on top face
corner_offset = (length/2 - corner_cyl_dia/2 - 0.03)  # 0.03 units as a small margin from edge
top_face = base.faces('>Z').workplane(centerOption='CenterOfMass')
positions = [
    ( corner_offset,  corner_offset),
    (-corner_offset,  corner_offset),
    (-corner_offset, -corner_offset),
    ( corner_offset, -corner_offset)
]
for x, y in positions:
    base = top_face.center(x, y).circle(corner_cyl_dia/2).extrude(corner_cyl_height, combine=True)
    top_face = base.faces('>Z').workplane(centerOption='CenterOfMass')

base.val().exportStl("MCTS_with_CoT.stl")