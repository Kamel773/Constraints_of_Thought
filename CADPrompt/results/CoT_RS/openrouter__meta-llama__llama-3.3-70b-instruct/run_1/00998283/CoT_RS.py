from cadquery import cq

# Create a new workplane
wp = cq.Workplane("XY")

# Create a sketch of an isosceles trapezium
trapezium = (
    wp
    .moveTo(-0.15, 0.09375)
    .lineTo(0.15, 0.09375)
    .lineTo(0.1125, -0.09375)
    .lineTo(-0.1125, -0.09375)
    .close()
)

# Extrude the trapezium to form the prism
prism = (
    trapezium
    .extrude(0.75)
)

# Save the output as an STL file
prism.val().exportStl("CoT_RS.stl")