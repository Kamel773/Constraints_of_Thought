from cadquery import cq

# Create a new CadQuery assembly
# Removed assembly = cq.Assembly() as it is not needed in this context

# Create a sketch of a long rectangle
rect = cq.Workplane("XY").rect(0.848067, 0.197368)

# Replace the ends of the rectangle with two circles
circle1 = cq.Workplane("XY").circle(0.157782/2).extrude(0.197368)
circle1 = circle1.translate((0.848067/2 - 0.157782/2, 0, 0))
circle2 = cq.Workplane("XY").circle(0.196626/2).extrude(0.197368)
circle2 = circle2.translate((-0.848067/2 + 0.196626/2, 0, 0))

# Combine the rectangle and the circles to form the basic shape of the wrench
wrench = rect.extrude(0.1) - circle1 - circle2 + circle1 + circle2

# Create two circular holes within the two circular ends of the wrench
hole1 = cq.Workplane("XY").circle(0.094737/2).extrude(0.1)
hole1 = hole1.translate((0.848067/2 - 0.157782/2, 0, 0))
hole2 = cq.Workplane("XY").circle(0.094737/2).extrude(0.1)
hole2 = hole2.translate((-0.848067/2 + 0.196626/2, 0, 0))

# Subtract the holes from the wrench
wrench = wrench - hole1 - hole2

# Save the output as an STL file
result = wrench.val().exportStl("CoT_RS.stl")