import cadquery as cq
# Create a cylinder with a diameter of 1.5 units and an extrusion height of 0.1 units.
main_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.1)
# Create four smaller cylindrical holes, each with a diameter of 0.1124 units
hole = cq.Workplane("XY").circle(0.0562).extrude(0.1)
# Position the four smaller cylindrical holes in a square layout around the center of the main cylinder
offset = 0.75 - 0.0562 - 0.041187
holes = (
    hole.translate((offset, offset, 0)) 
    + hole.translate((-offset, offset, 0))
    + hole.translate((offset, -offset, 0))
    + hole.translate((-offset, -offset, 0))
)
# Cut the holes from the main cylinder and rotate the configuration
result = main_cylinder.cut(holes).rotate((0, 0, 0), (0, 0, 1), 45).rotate((0, 1, 0), (1, 0, 0), 90).translate((0, 0, -0.05))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")