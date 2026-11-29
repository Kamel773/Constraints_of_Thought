from cadquery import cq

# Create a new CadQuery assembly
assembly = None  # Removed this line as it's not being used

# Create a sketch of a long rectangle
rect = cq.Workplane('XY').rect(0.848067, 0.197368)

# Replace the ends of the rectangle with two circles
_circle1 = cq.Workplane('XY').circle(0.157782/2).extrude(0.197368)
_circle1 = _circle1.translate((0.848067/2 - 0.157782/2, 0, 0))
_circle2 = cq.Workplane('XY').circle(0.196626/2).extrude(0.197368)
_circle2 = _circle2.translate((-0.848067/2 + 0.196626/2, 0, 0))

# Combine the circles and rectangle to form the basic shape of the wrench
wrench = _circle1.union(_circle2).union(rect.extrude(0.197368))

# Create two circular holes within the two circular ends of this object
hole1 = cq.Workplane('XY').circle(0.094737/2).extrude(0.197368)
hole1 = hole1.translate((0.848067/2 - 0.157782/2, 0, 0))
hole2 = cq.Workplane('XY').circle(0.094737/2).extrude(0.197368)
hole2 = hole2.translate((-0.848067/2 + 0.196626/2, 0, 0))

# Subtract the holes from the wrench
wrench = wrench.cut(hole1).cut(hole2)

# Save the output as an STL file
result = wrench.val().exportStl("CoT.stl")