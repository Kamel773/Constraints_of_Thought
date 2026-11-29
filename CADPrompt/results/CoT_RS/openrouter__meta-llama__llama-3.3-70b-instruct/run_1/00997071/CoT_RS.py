from cadquery import cq


def create_puzzle_piece():
    # Create the main rectangle
    main_rect = cq.Workplane('XY').rect(0.636792, 0.56638).extrude(0.099057)
    
    # Create the two smaller rectangles
    small_rect = cq.Workplane('XY').rect(0.636792 + 0.113207*2, 0.141509).extrude(0.099057)
    
    # Position the smaller rectangles symmetrically on either side of the main rectangle
    assembled_shape = (main_rect
                      .union(small_rect.translate((-0.636792/2 - 0.113207, 0)))
                      .union(small_rect.translate((0.636792/2 + 0.113207, 0)))
                      )
    
    # Cut a circular hole with a diameter of 0.318396 units through the center of the extruded object
    puzzle_piece = assembled_shape.cut(cq.Workplane('XY').circle(0.318396/2).extrude(0.099057))
    
    return puzzle_piece

# Create and export the puzzle piece
result = create_puzzle_piece().val().exportStl("CoT_RS.stl")