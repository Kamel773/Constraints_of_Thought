from cadquery import cq
import numpy as np

# Create the first rectangular base plate with specified dimensions
first_rectangle = cq.Workplane("XY").rect(1.40217, 0.062517).extrude(0.75)

# Create the second rectangle on top of the first one with specified dimensions
second_rectangle = (cq.Workplane("XY")
                   .rect(1.27174, 0.103421)
                   .extrude(0.75)
                   .translate((0, 0, 0.75)))

# Position the second rectangle to ensure its widths are slightly smaller than the first rectangle
second_rectangle = second_rectangle.translate((0, (0.062517 - 0.103421) / 2, 0))

# Create an isosceles trapezoid with specified base width, top width, height, and angle
trapezoid = (cq.Workplane("XY").moveTo(0.5 * 1.33696, 0).lineTo(0.5 * 1.33696 + 0.05, 0.75 * np.tan(np.radians(72))).lineTo(-0.5 * 1.33696 + 0.05, 0.75 * np.tan(np.radians(72))).lineTo(-0.5 * 1.33696, 0).close().extrude(0.1))

# Position the trapezoid on top of the second rectangle, ensuring its width is slightly longer than the second rectangle's width
trapezoid = trapezoid.translate((0, 0, 1.5))

# Combine all parts to form the final 3D object
result = first_rectangle.union(second_rectangle).union(trapezoid)
result.val().exportStl("Const.stl")