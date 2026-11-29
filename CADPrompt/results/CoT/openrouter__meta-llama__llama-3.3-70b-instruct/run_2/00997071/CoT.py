from cadquery import cq


def create_puzzle_piece():
    # Sketch the main rectangle
    main_rect = cq.Workplane("XY").rect(0.636792, 0.56638).extrude(0.099057)
    
    # Add two smaller rectangles, each with dimensions 0.636792 + 0.113207*2 units in length and 0.141509 units in width
    smaller_rect1 = cq.Workplane("XY").rect(0.636792 + 0.113207*2, 0.141509).translate((0, 0.56638/2 + 0.141509/2)).extrude(0.099057)
    smaller_rect2 = cq.Workplane("XY").rect(0.636792 + 0.113207*2, 0.141509).translate((0, -0.56638/2 - 0.141509/2)).extrude(0.099057)
    
    # Combine the main rectangle and smaller rectangles
    combined_shape = main_rect.union(smaller_rect1).union(smaller_rect2)
    
    # Cut a circular hole with a diameter of 0.318396 units through the center of the extruded object
    puzzle_piece = combined_shape.cut(cq.Workplane("XY").circle(0.318396/2).extrude(0.099057))
    
    return puzzle_piece

# Create the puzzle piece and export it as an STL file
result = create_puzzle_piece().val().exportStl("CoT.stl")