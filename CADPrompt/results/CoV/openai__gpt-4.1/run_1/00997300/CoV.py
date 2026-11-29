import cadquery as cq
import math

# Create base cylinder
result = (
    cq.Workplane('XY')
    .cylinder(0.375, 1.5/2) # height, radius
    .faces('>Z')
    .workplane()
    .hole(0.1875)
    .faces('>Z')
    .workplane()
)

# Add 3 holes at 120 degree intervals
for i in range(3):
    angle = i * 120
    x = 0.24375 * math.cos(math.radians(angle))
    y = 0.24375 * math.sin(math.radians(angle))
    result = result.pushPoints([(x, y)]).hole(0.1125)

# Export to STL
result.val().exportStl('CoV.stl')