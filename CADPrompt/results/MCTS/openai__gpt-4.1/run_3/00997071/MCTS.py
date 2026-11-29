import cadquery as cq

# Main rectangle dimensions
main_length = 0.636792
main_width = 0.56638
main_height = 0.099057

# Side tab rectangle dimensions
side_tab_length = main_length + 0.113207*2  # 0.863206
side_tab_width = 0.141509

# Hole dimensions
hole_diameter = 0.318396

# Create the main profile by combining three rectangles as a single 2D sketch (using multiple rectangles in a single workplane)
profile = (
    cq.Workplane("XY")
    # Main body
    .rect(main_length, main_width)
    # Left tab
    .rect(side_tab_length, side_tab_width).translate((0, -(main_width/2 + side_tab_width/2), 0))
    # Right tab
    .rect(side_tab_length, side_tab_width).translate((0, (main_width/2 + side_tab_width/2), 0))
)

# All .rect() calls after the first add wires to the workplane stack, so we need to use .union() only on solids, or in 2D use .add() and .combine() after multiple .rect() calls
# So to combine these 2D wires into a single face:
profile = profile.combine()

# Extrude the combined face
solid = profile.extrude(main_height)

# Cut the central circular hole
solid = solid.faces('>Z').workplane(centerOption="CenterOfMass").hole(hole_diameter)

# Export as STL
solid.val().exportStl("MCTS.stl")