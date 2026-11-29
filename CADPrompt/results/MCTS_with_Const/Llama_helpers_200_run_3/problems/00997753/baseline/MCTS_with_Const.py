import cadquery as cq
# Create a sketch of a square with rounded corners
outer_square = (cq.Workplane("XY")
                .rect(1.5, 1.5)
                .fillet(0.157235)
                .extrude(0.655147))
# Create a sketch of an inner square with rounded corners
inner_square = (outer_square
              .faces("<Z")
              .workplane()`              .rect(1.44759, 1.44759)
              .fillet(0.13103)
              .cutBlind(-0.655147))
# Assign the final model to result
result = inner_square
result.val().exportStl("MCTS_with_Const.stl")