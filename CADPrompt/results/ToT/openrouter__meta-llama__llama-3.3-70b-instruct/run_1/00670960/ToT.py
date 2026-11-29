from cadquery import Assembly, Color, Location
from cadquery.occ_impl import geom
import cadquery as cq

# Create a new assembly
ass = Assembly()

# Create a thin rectangular plate
plate = cq.Workplane("XY").rect(0.75, 0.605769).extrude(0.018035)

# Sketch a slim, isosceles trapezium
trapezium = (
    cq.Workplane("XY")
    .moveTo(0.028846, 0.187846)
    .lineTo(0, 0.187846)
    .lineTo(-0.028846, 0)
    .lineTo(0.028846, 0)
    .close()
    .extrude(0.018035)
)

# Attach the base of the trapezium to the shorter edge of the rectangle
combined = plate.union(trapezium.translate((0.375/2 - 0.028846, -0.605769/2 + 0.018035, 0)))

# Export the combined shape as an STL file
combined.val().exportStl("ToT.stl")