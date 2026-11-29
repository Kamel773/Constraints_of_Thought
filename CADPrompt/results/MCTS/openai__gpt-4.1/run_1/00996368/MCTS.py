import cadquery as cq
import math

# Parameters
total_length = 0.399631         # Rectangle width (X direction)
rect_height = 0.091591         # Rectangle height (Y direction)
semihex_length = (2/3) * total_length  # Length of the semi-hex attached section
semihex_width = 0.188808       # Max width of semi-hex section (Y direction)
extrude_height = 0.133054      # Extrusion height (Z direction)

# Calculate semi-hex points
h = semihex_width  # for clarity
l = semihex_length
p1 = (0, 0)                              # Start of semi-hex (bottom left of rectangle)
p2 = (l, 0)                              # End of semi-hex along the rectangle's long edge
p3 = (l - (h/2)*math.sqrt(3), -h/2)      # 60 deg corner from p2
p4 = (l/2, -h)                           # Bottom middle of semi-hex
p5 = ((h/2)*math.sqrt(3), -h/2)          # 60 deg corner from p1

# Start a 2D sketch on XY plane
# Build the main shape using workplane, as Sketch.rectangle does not exist.
# Use Workplane.rect() and Workplane.polyline()
sketch = (
    cq.Workplane("XY")
    .moveTo(total_length/2, rect_height/2)
    .rect(total_length, rect_height, centered=True)
    .moveTo(0, 0)  # move to origin
    .polyline([p1, p2, p3, p4, p5, p1])  # draw the semi-hex profile
    .close()
)

# Extrude
result = sketch.extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS.stl")