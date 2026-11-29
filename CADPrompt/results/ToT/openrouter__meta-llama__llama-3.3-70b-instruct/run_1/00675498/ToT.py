from cadquery import cq

tiered_object = (cq.Workplane("XY").rect(0.75, 0.664347).extrude(0.1)  # Create a rectangle
           .faces(">Z").workplane().moveTo(0, 0.664347/2).lineTo(0.75, 0.664347/2).lineTo(0.75, 0.664347/2 + 0.374227).lineTo(0, 0.664347/2 + 0.374227).close().extrude(0.1)  # Create a right trapezoid attached to the rectangle
           .faces(">Z").workplane().moveTo(0, 0).rect(0.75, 0.664347).extrude(0.664347 - 0.2))  # Extrude to form the tiered object
tiered_object.val().exportStl("ToT.stl")