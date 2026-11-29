from cadquery import cq

cq = cq
# Create a new CADQuery assembly
result = (cq.Workplane("XY")
           # Create a cylinder with a width of 0.75 units and a diameter of 0.249945 units
           .circle(0.1249725).extrude(0.75)
           # Create a second cylinder with the same dimensions but translated by 0.125404 units along the Z-axis
           - cq.Workplane("XY")
             .circle(0.1249725).extrude(0.75)
             .translate((0, 0, 0.125404))
           # Translate the resulting shape by half the width in the negative Y direction to center it
           .translate((0, -0.75/2, 0))
           )
# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")