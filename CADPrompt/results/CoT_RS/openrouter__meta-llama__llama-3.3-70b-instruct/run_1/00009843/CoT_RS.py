# Import necessary libraries
from cadquery import cq
import numpy as np

# Create the first rectangle
result = (cq.Workplane("XY")
            .rect(1.40217, 0.062517)
            .extrude(0.75)
            )

# Create the second rectangle on top of the first one
result = (result
            .workplane(offset=0.75)
            .rect(1.27174, 0.103421)
            .extrude(0.75)
            .union(result)
            )

# Create the isosceles trapezoid on top of the second rectangle
trapezoid = (cq.Workplane("XY")
              .workplane(offset=1.5)
              .moveTo(0.5 * (1.33696 - 0.103421) / 2, 0)
              .lineTo(0.5 * (1.33696 - 0.103421) / 2 + 0.5 * (1.33696 + 0.103421) / 2, 0.75 * np.tan(np.radians(72)))
              .lineTo(-0.5 * (1.33696 - 0.103421) / 2 + 0.5 * (1.33696 + 0.103421) / 2, 0.75 * np.tan(np.radians(72)))
              .close()
              .extrude(0.75)
              )

# Union the three parts together
result = result.union(trapezoid)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")