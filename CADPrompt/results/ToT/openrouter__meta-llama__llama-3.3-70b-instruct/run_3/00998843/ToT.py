from cadquery import cq

cq = cq
# Create a sketch of a rectangle with dimensions 0.5 units in length and 0.75 units in width
result = (cq.Workplane("XY")
           .rect(0.5, 0.75)
           .extrude(0.15)
           # Sketch another rectangle on top of the first, positioned at one end, with the same length of 0.5 units but a reduced width of 0.35 units
           .workplane(offset=0.15)
           .rect(0.5, 0.35)
           .extrude(0.15)
           # Create a circular hole with a diameter of 0.2 units through the center of the upper rectangular block
           .workplane(offset=-0.15, centerOption="CenterOfMass")
           .circle(0.1).extrude(0.3)
           # Adjust the position of the entire model so that its geometric center aligns with the origin of the coordinate system
           .translate((0, 0, -0.15))
           )
result = result.val().exportStl("ToT.stl")