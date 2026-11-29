from cadquery import Assembly, Color, cq

# Create a cylinder with a diameter of 1.5 units and an extrusion height of 0.1 units
main_cylinder = cq.Workplane('XY').circle(0.75).extrude(0.1)

# Create four smaller cylindrical holes, each with a diameter of 0.1124 units
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
main_radius = 0.75
padding = 0.041187
offset = main_radius - hole_radius - padding
holes = (
    cq.Workplane('XY').center(offset, offset).circle(hole_radius).extrude(0.1) +
    cq.Workplane('XY').center(-offset, offset).circle(hole_radius).extrude(0.1) +
    cq.Workplane('XY').center(offset, -offset).circle(hole_radius).extrude(0.1) +
    cq.Workplane('XY').center(-offset, -offset).circle(hole_radius).extrude(0.1)
)

# Cut the holes from the main cylinder
result = main_cylinder.cut(holes)

# Rotate the entire configuration by 45 degrees to align the square of holes diagonally relative to the main cylinder's axis
result = result.rotate((0, 0, 1), (0, 0, 0), 45)

# Rotate the part 90 degrees around the Y-axis and adjust its position to center it properly in the 3D space
result = result.rotate((0, 1, 0), (0, 0, 0), 90).translate((0, 0, -0.05))

# Save the result as an STL file
result.val().exportStl('MCTS.stl')