import cadquery as cq
# Step 1: Create base rectangle
base_length = 0.75
base_width = 0.5
base_height = 0.75
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)
# Step 3: Sketch and cut the central rectangle
cut_length = 0.25
cut_height = 0.5
cut_depth = 0.25
# The top face is at Z = base_height
# Position the rectangle: center along length (X), full width (Y), aligned with front (Y = -base_width/2)
cut_center_x = 0  # center on X
cut_center_y = 0  # center on Y, but the rectangle should span the full width
# On the top face ("top"), place the rectangle so its lower edge is aligned with the front edge (Y = -base_width/2)
# In CadQuery, to position a rectangle on a face, use center option and moveTo if needed
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, - (base_width/2) + (cut_height/2))
    .rect(cut_length, cut_height)
    .cutBlind(-cut_depth)
)
result.val().exportStl("MCTS_with_CoT.stl")