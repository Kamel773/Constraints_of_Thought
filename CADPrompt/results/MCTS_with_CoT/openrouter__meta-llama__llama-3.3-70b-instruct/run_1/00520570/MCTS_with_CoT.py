import cadquery as cq
# Create a 2D sketch of the trapezoid's base shape with the given dimensions
trapezoid = (cq.Workplane("XY")
            .rect(0.767871, 0.012814)  # base width and length
            .translate((0, 0.0385, 0))  # move to start of top width
            .rect(1.04978, 0.012814)  # top width and length
            .translate((0, -0.0385, 0))  # move back to base
            .wires()
            .add(cq.Workplane("XY").moveTo(-0.38289, 0.006407).lineTo(0.38289, 0.006407).lineTo(0.52489, 0).lineTo(-0.52489, 0).close())
             )
# Extrude the 2D sketch to a 3D shape with the given height of 0.576632 meters
trapezoid_3d = trapezoid.extrude(0.576632)
# Translate and rotate the 3D trapezoid to achieve the specified orientation and position
trapezoid_3d = trapezoid_3d.rotate((0, 0, 0), (0, 0, 1), 0).translate((0, 0, 0))
# Add a translation adjustment to center the trapezoid along its length of 0.012814 meters
trapezoid_3d = trapezoid_3d.translate((0, 0, -0.288316))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
trapezoid_3d.val().exportStl("MCTS_with_CoT.stl")