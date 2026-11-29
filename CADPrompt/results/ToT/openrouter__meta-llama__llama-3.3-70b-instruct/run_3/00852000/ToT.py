from cadquery import cq

# Create a square with a length and width of 0.830095 units and extrude it to a height of 0.1703531 units
result = (cq.Workplane("XY")
           .rect(0.830095, 0.830095)
           .extrude(0.1703531)
           # Hollow out the inside of the shape by cutting a smaller square from it
           .faces("<Z")
           .rect(0.676879, 0.676879)
           .cutThruAll()
           # Centered at the bottom of the square, create a small circle with a diameter of 0.327945 units
           .workplane(offset=-0.1703531 + 0.105467)
           .circle(0.327945 / 2).extrude(0.105467)
           # Create four smaller circles each with a diameter of 0.25606 units
           .workplane(offset=0.1703531 - 0.094448)
           .circle(0.25606 / 2).extrude(0.094448)
           .workplane(offset=0.1703531 - 0.094448)
           .move(0.830095 / 2 - 0.25606 / 2, 0.830095 / 2 - 0.25606 / 2)
           .circle(0.25606 / 2).extrude(0.094448)
           .workplane(offset=0.1703531 - 0.094448)
           .move(-0.830095 / 2 + 0.25606 / 2, 0.830095 / 2 - 0.25606 / 2)
           .circle(0.25606 / 2).extrude(0.094448)
           .workplane(offset=0.1703531 - 0.094448)
           .move(-0.830095 / 2 + 0.25606 / 2, -0.830095 / 2 + 0.25606 / 2)
           .circle(0.25606 / 2).extrude(0.094448)
           .workplane(offset=0.1703531 - 0.094448)
           .move(0.830095 / 2 - 0.25606 / 2, -0.830095 / 2 + 0.25606 / 2)
           .circle(0.25606 / 2).extrude(0.094448)
           )

# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")