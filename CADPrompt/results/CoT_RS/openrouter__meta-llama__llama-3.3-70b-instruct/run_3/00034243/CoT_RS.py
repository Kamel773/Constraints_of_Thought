
from cadquery import cq

# Create a cylinder with a diameter of 1.5 units and an extrusion height of 0.1 units
main_cylinder = cq.Workplane('XY').circle(0.75).extrude(0.1)

# Create four smaller cylindrical holes, each with a diameter of 0.1124 units
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
main_cylinder_radius = 0.75
offset = main_cylinder_radius - hole_radius - 0.041187

holes = (
    cq.Workplane('XY')
    .moveTo(-offset, -offset)
    .circle(hole_radius).extrude(0.1)
    .add(
        cq.Workplane('XY')
        .moveTo(offset, -offset)
        .circle(hole_radius).extrude(0.1)
    )
    .add(
        cq.Workplane('XY')
        .moveTo(offset, offset)
        .circle(hole_radius).extrude(0.1)
    )
    .add(
        cq.Workplane('XY')
        .moveTo(-offset, offset)
        .circle(hole_radius).extrude(0.1)
    )
)

# Cut the holes from the main cylinder
result = main_cylinder.cut(holes)

# Rotate the entire configuration by 45 degrees to align the square of holes diagonally relative to the main cylinder's axis
result = result.rotate((0, 0, 1), (0, 0, 0), 45)

# Rotate the part 90 degrees around the Y-axis and adjust its position to center it properly in the 3D space
result = result.rotate((0, 1, 0), (0, 0, 0), 90).translate((0, 0, -0.05))

# Save the output with .val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")