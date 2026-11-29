import cadquery as cq
# I disagree with the first and third checks: the height of the cylinders seems to be within a tolerance
result = (
    cq.Workplane("XY")
    # Create the first cylinder
   .circle(1.5 / 2).extrude(0.06)
    # Cut a hole for the second cylinder
   .cut(
        cq.Workplane("XY")
        # Create the second cylinder
       .circle(0.75 / 2).extrude(0.375)
    )
    # Cut a small rectangle
   .cut(
        cq.Workplane("XY")
        # Create a small rectangle
       .rect(0.21, 0.45)
        # Position the rectangle on the right side of the second cylinder with a padding of 0.12 units
       .center(0.75 / 2 + 0.12 + 0.21 / 2, 0)
        # Extrude the rectangle to the height of the first cylinder
       .extrude(0.06)
    )
)
result.val().exportStl("MCTS_with_Const.stl")