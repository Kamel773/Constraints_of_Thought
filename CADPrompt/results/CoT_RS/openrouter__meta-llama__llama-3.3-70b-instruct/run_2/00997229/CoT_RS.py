from cadquery import cq

# Create a new CadQuery assembly
assembly = cq.Assembly()

# Create a sketch of a long rectangle
rect = cq.Sketch()
rect = rect.rect(0.848067, 0.197368)

# Replace the ends of the rectangle with two circles
circle1 = rect.circle(78891/1000000, (-0.424033, -0.098684))  # radius = diameter / 2
_circle1 = rect.circle(78891/1000000, (-0.424033, -0.098684))

_circle2 = rect.circle(0.098313, (0.424033, -0.098684))  # radius = diameter / 2
circle2 = rect.circle(0.098313, (0.424033, -0.098684))

# Create the sketch with the circles at the ends
sketch = rect.faces().edges().fillet(1).wires().add(_circle1).add(circle2)

# Extrude the sketch to form the basic shape of the wrench
result = cq.Workplane('XY').placeSketch(sketch).extrude(0.1)

# Create two circular holes within the two circular ends of this object
hole1 = result.faces('>Z').workplane().hole(0.0473685)
hole2 = result.faces('<Z').workplane().hole(0.0473685)

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")