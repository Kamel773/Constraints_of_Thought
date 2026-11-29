from cadquery import cq

cq = cq

# Create a new workplane
plate = (cq.Workplane("XY")
     # Sketch the isosceles trapezium
     .moveTo(0.314051 + 0.009237, 0)
     .lineTo(0.314051 + 0.009237 + 0.120078, 0)
     .lineTo(0.120078 + 0.009237 + 0, 0.722001)
     .lineTo(-0.120078 + 0.009237 + 0, 0.722001)
     .close()
     # Extrude the sketch by 0.011084 units
     .extrude(0.011084)
     # Translate the extruded shape to the left by 0.018474 units
     .translate((-(0.018474), 0, 0))
    )

# Save the output as an STL file
plate.val().exportStl("ToT.stl")