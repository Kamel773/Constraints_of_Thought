import cadquery as cq; 
# Create the first trapezoidal prism
first_trapezoid = (cq.Workplane("XY")
                   .rect(1.11043, 1.0011)
                   .extrude(-0.625913))
# Create the second trapezoidal prism
second_trapezoid = (cq.Workplane("XY")
                   .rect(1.27908, 0.201835)
                   .extrude(-0.75))
# Translate and rotate the second trapezoid to align properly with the first trapezoid
second_trapezoid = second_trapezoid.translate((0, -0.5 * (1.0011 - 0.201835), 0.625913 - 0.75))
# Attach the second trapezoid to one side of the first trapezoid
result = first_trapezoid.union(second_trapezoid)
result.val().exportStl("MCTS_with_Const.stl")