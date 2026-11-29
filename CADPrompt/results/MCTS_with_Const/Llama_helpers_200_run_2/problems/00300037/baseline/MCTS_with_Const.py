import cadquery as cq

def create_model():
    # Create a U-shaped sketch, rectangular in form
    u_shape = (cq.Workplane('XY')
                .rect(0.75, 0.199115)
                .extrude(0.165929)
                )

    # Create two square sketches positioned at the bottom left and bottom right corners
    square_left = (cq.Workplane('XY')
                   .moveTo(-0.375, -0.0995575)
                   .rect(0.126106, 0.225664)
                   .extrude(0.165929)
                   )

    square_right = (cq.Workplane('XY')
                    .moveTo(0.375 - 0.126106, -0.0995575)
                    .rect(0.126106, 0.225664)
                    .extrude(0.165929)
                    )

    # Combine all shapes into one solid
    result = u_shape.union(square_left).union(square_right)
    return result

result = create_model()
result.val().exportStl("MCTS_with_Const.stl")