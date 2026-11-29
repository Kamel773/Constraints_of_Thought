import cadquery as cq

base_width = 0.75
base_height = 0.5
extrude_depth = 0.25
cutout_size = 0.25

# The rectangle is centered at (0,0), so its top edge is at y = base_height/2
# The square cutout's top edge aligns with the rectangle's top edge (y = base_height/2)
# Its center is thus at y = base_height/2 - cutout_size/2
cutout_center_x = 0.0
cutout_center_y = (base_height / 2) - (cutout_size / 2)

# Start with the base rectangle, extrude, then cut the square from the top face
result = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
    .extrude(extrude_depth)
    .faces(">Z")
    .workplane()
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .cutBlind(-extrude_depth)
)

result.val().exportStl("MCTS_with_Const.stl")
