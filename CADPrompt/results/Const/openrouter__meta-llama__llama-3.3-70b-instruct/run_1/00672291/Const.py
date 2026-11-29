from cadquery import cq


def create_l_shaped_bracket():
    # Step 1: Create a sketch of an L shape for the main body of the bracket
    main_body = (cq.Sketch()
                  .segment((0, 0), (0.75, 0))
                  .segment((0.75, 0), (0.75, 0.015))
                  .segment((0.75, 0.015), (0, 0.015))
                  .segment((0, 0.015), (0, 0))
                  .close()
                  )
    # Step 2: Extrude the L-shaped sketch to form the 3D main body of the bracket
    main_body = (cq.Workplane("XY")
                  .placeSketch(main_body)
                  .extrude(0.3)
                  )
    # Step 3: Create a sketch of a rectangular shape for the top extension of the bracket
    top_extension = (cq.Sketch()
                     .segment((0, 0), (0.15, 0))
                     .segment((0.15, 0), (0.15, 0.015))
                     .segment((0.15, 0.015), (0, 0.015))
                     .segment((0, 0.015), (0, 0))
                     .close()
                     )
    # Step 4: Position the top extension sketch at the top of the main body sketch
    top_extension = (cq.Workplane("XY")
                     .placeSketch(top_extension)
                     .translate((0.75 - 0.15, 0.015, 0))
                     .extrude(0.3)
                     )
    # Step 5: Combine the main body and top extension to form the complete L-shaped bracket
    bracket = main_body.union(top_extension)
    return bracket

bracket = create_l_shaped_bracket()
print(bracket.val().exportStl("Const.stl"))