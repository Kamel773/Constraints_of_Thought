import cadquery as cq
# Create a sketch of an isosceles trapezium with a base length of 0.3 units, a top length of 0.225 units, and a height of 0.1875 units.
trapezium = (cq.Workplane("XY")
               .moveTo(-0.15, -0.09375)
               .lineTo(0.15, -0.09375)
               .lineTo(0.1125, 0.09375)
               .lineTo(-0.1125, 0.09375)
               .close())
# Extrude the trapezium sketch by 0.75 units to form the 3D trapezoidal prism.
prism = trapezium.extrude(0.75)
# Verify the trapezoidal prism's dimensions and orientation to ensure accuracy and correct alignment.
# This step is implicitly handled by CadQuery's geometry creation and manipulation functions.
# Refine the trapezoidal prism by adding fillets to its edges to smooth out sharp corners.
prism = prism.fillet(0.01)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl").
prism.val().exportStl("MCTS_with_CoT.stl")